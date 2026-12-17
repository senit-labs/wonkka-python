# Wonkka Python SDK

The official client for the [Wonkka API](https://wonkka.app/developers). It
uses only the standard library and runs on Python 3.9 and later.

```bash
pip install wonkka
```

```python
import os
from wonkka import Wonkka

wonkka = Wonkka(os.environ["WONKKA_API_KEY"])

orders = wonkka.orders.list(status="confirmed")["data"]
```

A key that starts with `wk_test_` talks to the sandbox: no money moves and no
real customer is written to.

## Every page of a list

```python
from wonkka import paginate

for product in paginate(wonkka.products.list, limit=100):
    print(product["name"])
```

## Errors

A request the API refuses raises a `WonkkaError`. Branch on its `code`, which
never changes; the `message` is for people.

```python
from wonkka import WonkkaError

try:
    wonkka.orders.progress(order_id, {"status": "ready"})
except WonkkaError as error:
    if error.code != "order.cannot_move":
        raise
```

A request that got no answer at all, because the connection failed or the
wait ran out, raises a `WonkkaConnectionError` instead.

```python
from wonkka import WonkkaConnectionError

try:
    wonkka.account.retrieve()
except WonkkaConnectionError:
    print("Wonkka could not be reached.")
```

## Timeouts and retries

The client waits 30 seconds for each answer, and sends a request again, up
to twice, when it got no answer or failed on Wonkka's side (statuses 408,
429, 500, 502, 503 and 504). It waits a little longer before each retry, or
as long as the API asks in `Retry-After`. Both are options:

```python
wonkka = Wonkka(os.environ["WONKKA_API_KEY"], timeout=10, max_retries=5)
```

`max_retries=0` never retries.

Every write carries an `Idempotency-Key` the client makes for it, the same
on each retry: a write whose answer was lost is answered again, never
applied twice.

## Webhooks

`verify_webhook` checks the signature against the raw body and returns the
event. It raises `ValueError` when the request does not come from Wonkka.

```python
from wonkka import verify_webhook

event = verify_webhook(request.body, request.headers, os.environ["WONKKA_WEBHOOK_SECRET"])
if event["type"] == "order.created":
    order = event["data"]
```

The client is generated from the API's contract, so its methods and types
are always the ones the API answers with.
