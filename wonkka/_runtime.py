"""What the generated client (`__init__.py`) is built on: one request, sent
again when it failed on the way, with the API's errors as an exception; a
walk over every page of a list; and the check of a webhook's signature. Only
the standard library is used, so the SDK has no dependencies.
"""
from __future__ import annotations

import base64
import hashlib
import hmac
import http.client
import json
import random
import time
import urllib.error
import urllib.request
import uuid
from typing import Any, Callable, Dict, Iterator, List, Mapping, Optional, Union
from urllib.parse import quote, urlencode, urlsplit

# The SDK's version, equal to the one in pyproject.toml.
VERSION = "1.3.0"

# The statuses that say "send it again": nothing was wrong with the request.
_RETRYABLE = frozenset({408, 429, 500, 502, 503, 504})
# The longest the client waits because the API asked it to, in seconds.
_LONGEST_WAIT = 60.0
# The hosts http is allowed towards: the machine itself.
_LOCAL_HOSTS = frozenset({"localhost", "127.0.0.1", "::1", "host.docker.internal"})


class _NoRedirects(urllib.request.HTTPRedirectHandler):
    """A redirect is never followed: urllib would send the key along to
    wherever it points. Its answer is read as the refusal it is."""

    def redirect_request(self, *args: Any, **kwargs: Any) -> None:
        return None


_OPENER = urllib.request.build_opener(_NoRedirects)


def path_id(value: str) -> str:
    """An id as one segment of a path. `.` and `..` are refused: a URL reads
    them as "this folder" and "the one above", however they are encoded, so
    the request would reach another endpoint."""
    if value in (".", ".."):
        raise ValueError('"%s" is not an id.' % value)
    return quote(value, safe="")


class WonkkaError(Exception):
    """A request the API refused. Branch on `code`, never on the message."""

    def __init__(
        self,
        code: str,
        message: str,
        status: int,
        request_id: Optional[str],
        issues: List[Dict[str, str]],
    ) -> None:
        super().__init__(message)
        self.code = code
        self.message = message
        self.status = status
        self.request_id = request_id
        self.issues = issues


class WonkkaConnectionError(Exception):
    """The request never got an answer: the network failed, or it took too
    long."""


def _wait_before(attempt: int, retry_after: Optional[str]) -> float:
    """Seconds before retry number `attempt`: what the API asked, or a
    growing wait."""
    if retry_after is not None:
        try:
            asked = float(retry_after)
        except ValueError:
            asked = -1.0
        # A comparison a NaN fails, so only a real number of seconds passes.
        if 0 <= asked < float("inf"):
            return min(asked, _LONGEST_WAIT)
    ceiling = min(0.5 * 2 ** (attempt - 1), 8.0)
    return ceiling * random.uniform(0.5, 1.0)


class Client:
    def __init__(
        self,
        api_key: str,
        base_url: str,
        timeout: float = 30.0,
        max_retries: int = 2,
    ) -> None:
        address = urlsplit(base_url)
        local = address.scheme == "http" and address.hostname in _LOCAL_HOSTS
        # Anything else would carry the key in the clear.
        if address.scheme != "https" and not local:
            raise ValueError(
                "The base URL must use https (http is only for a local address)."
            )
        self._api_key = api_key
        self._base_url = base_url.rstrip("/")
        self._timeout = timeout
        self._max_retries = max_retries

    def request(
        self,
        method: str,
        path: str,
        *,
        query: Optional[Mapping[str, Any]] = None,
        body: Any = None,
    ) -> Any:
        url = self._base_url + path
        sent = {
            # The API reads booleans as JSON writes them.
            name: json.dumps(value) if isinstance(value, bool) else value
            for name, value in (query or {}).items()
            if value is not None
        }
        if sent:
            url += "?" + urlencode(sent)
        headers = {
            "Authorization": "Bearer " + self._api_key,
            "User-Agent": "wonkka-python/" + VERSION,
        }
        data = None
        if body is not None:
            data = json.dumps(body).encode("utf-8")
            headers["Content-Type"] = "application/json"
        # One key for every attempt of this call: a write that was applied but
        # whose answer was lost is answered again, never applied twice.
        if method != "GET":
            headers["Idempotency-Key"] = str(uuid.uuid4())

        attempt = 0
        while True:
            request = urllib.request.Request(
                url, data=data, headers=headers, method=method
            )
            try:
                with _OPENER.open(request, timeout=self._timeout) as response:
                    text = response.read().decode("utf-8")
                    return json.loads(text) if text else None
            except urllib.error.HTTPError as refused:
                status = refused.code
                retry_after = refused.headers.get("Retry-After")
                request_id = refused.headers.get("x-request-id")
                try:
                    text = refused.read().decode("utf-8", "replace")
                except (OSError, http.client.HTTPException):
                    text = ""
            except (OSError, http.client.HTTPException) as failed:
                # No answer: the connection failed or the wait ran out.
                if attempt < self._max_retries:
                    attempt += 1
                    time.sleep(_wait_before(attempt, None))
                    continue
                raise WonkkaConnectionError(
                    "The request to Wonkka got no answer."
                ) from failed
            try:
                answer = json.loads(text)
            except ValueError:
                answer = None
            if not isinstance(answer, dict):
                answer = {}
            again = (
                status in _RETRYABLE
                or answer.get("code") == "idempotency.in_progress"
            )
            if again and attempt < self._max_retries:
                attempt += 1
                time.sleep(_wait_before(attempt, retry_after))
                continue
            raise WonkkaError(
                answer.get("code", "server.error"),
                answer.get(
                    "message", "The request failed with status %d." % status
                ),
                status,
                answer.get("request_id") or request_id,
                answer.get("issues", []),
            )


def paginate(list_method: Callable[..., Any], **query: Any) -> Iterator[Any]:
    """Every item of a list, page after page:
    `for product in paginate(wonkka.products.list, limit=100)`."""
    cursor = query.pop("cursor", None)
    while True:
        page = list_method(cursor=cursor, **query)
        yield from page["data"]
        # The events feed keeps its cursor on an empty page: nothing is left.
        if not page["next_cursor"] or not page["data"]:
            return
        cursor = page["next_cursor"]


def verify_webhook(
    body: Union[str, bytes],
    headers: Mapping[str, str],
    secret: str,
    tolerance_seconds: int = 300,
) -> Any:
    """The event of a webhook, once its signature is checked. Raises
    `ValueError` when the request does not come from Wonkka, was altered, or
    is older than `tolerance_seconds`. `body` is the raw request body, before
    any parsing."""
    raw = body.encode("utf-8") if isinstance(body, str) else body
    found = {name.lower(): value for name, value in headers.items()}
    webhook_id = found.get("webhook-id")
    timestamp = found.get("webhook-timestamp")
    signatures = found.get("webhook-signature")
    if not webhook_id or not timestamp or not signatures:
        raise ValueError("The webhook is missing its signature headers.")
    try:
        sent_at = int(timestamp)
    except ValueError:
        raise ValueError("The webhook is too old.") from None
    if abs(time.time() - sent_at) > tolerance_seconds:
        raise ValueError("The webhook is too old.")
    key = base64.b64decode(secret[len("whsec_") :] if secret.startswith("whsec_") else secret)
    # An empty key would accept a signature anyone can compute.
    if not key:
        raise ValueError("The webhook secret is empty.")
    signed = ("%s.%s." % (webhook_id, timestamp)).encode("utf-8") + raw
    expected = base64.b64encode(hmac.new(key, signed, hashlib.sha256).digest()).decode()
    for signature in signatures.split(" "):
        version, _, value = signature.partition(",")
        if version == "v1" and hmac.compare_digest(value, expected):
            return json.loads(raw)
    raise ValueError("The webhook's signature does not match.")
