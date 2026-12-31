# Generated from the API contract by sdks/generators/python.ts. Do not
# edit: change the contract and run the SDK test with -u.
from __future__ import annotations

from typing import Any, Dict, List, Literal, Optional, TypedDict

from ._runtime import (
    VERSION,
    Client,
    WonkkaConnectionError,
    WonkkaError,
    paginate,
    path_id,
    verify_webhook,
)

__all__ = [
    "VERSION",
    "Wonkka",
    "WonkkaConnectionError",
    "WonkkaError",
    "paginate",
    "verify_webhook",
]


class AccessCheck(TypedDict):
    """The door's answer for one person, at one moment."""

    # Send it as `access_check_id` to register the check-in.
    id: str
    object: Literal["access_check"]
    location_id: str
    # Whether the door opens for them now.
    allowed: bool
    # Why. `membership_current` lets them in. `no_subscription`: not a member. `access_not_included`: their plan does not cover visits. `membership_not_started`: it starts later. `expired_membership`: the paid period ended, even while the plan's days to pay still run. `benefit_exhausted`: no visits left. `record_required`: the business asks for a record (a medical clearance, for example) they have not given or that expired. `inactive_subscription`: `past_due`, paused, cancelled, or held by a payment dispute. `customer_not_found`: nobody with that document or code. `ambiguous_document`: several customers share the document, so nobody is named.
    reason_code: Literal["membership_current", "no_subscription", "access_not_included", "membership_not_started", "expired_membership", "benefit_exhausted", "record_required", "inactive_subscription", "customer_not_found", "ambiguous_document"]
    # Who it is. Null when nobody was found.
    customer: AccessCheckCustomer | None
    # The membership that decided it. Null when the customer has none.
    membership: Membership | None
    # A moment in UTC, in ISO 8601.
    checked_at: str


class AccessCheckCustomer(TypedDict):
    id: str
    external_id: str | None
    name: str | None
    phone: str | None


class AccessCheckCreate(TypedDict, total=False):
    # The document number the person shows.
    document: str
    # The member's access code, as Wonkka gave it to them.
    access_code: str
    # The customer's `id`, or `ext:` followed by your `external_id`, when your system already knows who it is.
    customer_id: str


class Account(TypedDict):
    """The workspace and the API key behind a request."""

    object: Literal["account"]
    # `test` for a `wk_test_` key: the sandbox, where no money moves and no real customer is written to. `live` for a `wk_live_` key.
    environment: Literal["live", "test"]
    workspace: AccountWorkspace
    # What the workspace has switched on in the locations the key reaches. An endpoint of a module that is off answers with its `*.not_enabled` error.
    modules: List[Literal["reservations", "rentals", "classes", "memberships", "access", "commerce", "counter", "dining", "work_orders", "records", "payments", "staff", "resources", "analytics", "advanced_catalog", "satisfaction_surveys", "automatic_printing", "electronic_invoicing"]]
    api_key: AccountApiKey


class AccountWorkspace(TypedDict):
    id: str
    name: str
    # ISO 3166-1 alpha-2 country the business sells in.
    country: str
    # ISO 4217 currency of every price in the workspace.
    currency: str
    timezone: str
    # The business's logo. Null when it has none.
    logo_url: str | None
    # The business's public site, where its customers see what it sells: on its own domain when it has one, else on Wonkka's. Null until the business publishes it.
    site_url: str | None


class AccountApiKey(TypedDict):
    id: str
    name: str
    scopes: List[Literal["locations:read", "products:read", "products:write", "customers:read", "customers:write", "customers.notes:read", "customers.notes:write", "records:read", "records:write", "conversations:read", "conversations:write", "messages:read", "surveys:read", "assistant.knowledge:read", "assistant.knowledge:write", "orders:read", "orders:write", "bookings:read", "bookings:write", "services:write", "classes:read", "classes:write", "memberships:read", "memberships:write", "work_orders:read", "work_orders:write", "dining:read", "dining:write", "access:read", "access:write", "payments:read", "payments:write", "refunds:write", "invoices:read", "events:read", "webhooks:read", "webhooks:write"]]
    # The only location the key reaches, or null when it reaches all.
    location_id: str | None


class Asset(TypedDict):
    """Something a customer brings to the business, with its history of work orders."""

    id: str
    object: Literal["asset"]
    location_id: str
    customer: AssetCustomer
    kind: AssetKind
    # How it reads, built from its kind's title fields.
    title: str
    # Its values, by the `id` of each field of its kind.
    values: Dict[str, Any]
    notes: str | None
    maintenance: AssetMaintenance | AssetMaintenance | None
    # The reading at its last visit.
    last_reading: int | None
    # When its last work order was delivered.
    last_service_at: str | None
    # When its next maintenance is due. Null when no rule applies.
    next_maintenance_at: str | None
    # A moment in UTC, in ISO 8601.
    created_at: str
    # A moment in UTC, in ISO 8601.
    updated_at: str


class AssetCustomer(TypedDict):
    id: str
    external_id: str | None
    name: str | None
    phone: str | None


class AssetKind(TypedDict):
    """A kind of thing customers bring to the business (a vehicle, an air conditioner), with the fields it keeps."""

    id: str
    object: Literal["asset_kind"]
    location_id: str
    name: str
    # What the business keeps about each asset of this kind. An asset's `values` are keyed by these `id`s.
    fields: List[AssetKindFieldsItem]
    # How often an asset of this kind is due for maintenance, whichever comes first. Null when it has no rule.
    maintenance: AssetKindMaintenance | None


class AssetMaintenance(TypedDict, total=False):
    every_months: int
    # Needs `every_months` too.
    every_reading: int


class _AssetCreateRequired(TypedDict):
    # Whose it is: the customer's `id`, or `ext:` followed by your `external_id`.
    customer_id: str
    kind_id: str
    # Its values, by the `id` of each field of its kind. Fields the kind does not have are left out.
    values: Dict[str, Any]


class AssetCreate(_AssetCreateRequired, total=False):
    # The location it is for. Required only when the workspace has several locations and the API key is not limited to one.
    location_id: str
    notes: str | None
    maintenance: AssetCreateMaintenance | AssetCreateMaintenance | None


class AssetCreateMaintenance(TypedDict, total=False):
    every_months: int
    # Needs `every_months` too.
    every_reading: int


class AssetKindFieldsItem(TypedDict):
    id: str
    label: str
    # `reading` is the counter maintenance follows (kilometres, hours): a kind has one at most.
    type: Literal["text", "number", "reading"]
    # The reading's unit. Null for other fields.
    unit: str | None
    # Whether the field's value is part of the asset's `title`.
    in_title: bool


class AssetKindMaintenance(TypedDict):
    every_months: int | None
    # Every so much of the reading, when it keeps one.
    every_reading: int | None
    # The service the maintenance reminder offers.
    service_id: str | None


class AssetKindList(TypedDict):
    object: Literal["list"]
    data: List[AssetKind]
    # Send it as `cursor` to read the next page. Null on the last page.
    next_cursor: str | None


class AssetList(TypedDict):
    object: Literal["list"]
    data: List[Asset]
    # Send it as `cursor` to read the next page. Null on the last page.
    next_cursor: str | None


class _AssetUpdateRequired(TypedDict):
    # Its values, by the `id` of each field of its kind. Fields the kind does not have are left out.
    values: Dict[str, Any]


class AssetUpdate(_AssetUpdateRequired, total=False):
    # Another kind for it. Left out: the one it has.
    kind_id: str
    # Left out: as it is. Null clears it.
    notes: str | None
    maintenance: AssetUpdateMaintenance | AssetUpdateMaintenance | None


class AssetUpdateMaintenance(TypedDict, total=False):
    every_months: int
    # Needs `every_months` too.
    every_reading: int


class AssistantKnowledge(TypedDict):
    """What a location's assistant knows about the business beyond its catalog and agenda: its policies and frequent questions. An answer left empty is one the business did not write."""

    object: Literal["assistant_knowledge"]
    location_id: str
    # What the business is and does, in its own words.
    business_description: str
    # What happens when a customer cancels or does not come.
    cancellation_policy: str
    # How returns and exchanges of products work.
    returns_policy: str
    # How to get there and what to bring.
    arrival_instructions: str
    # Where else the business can be reached.
    alternate_contact: str
    # The opening hours as the business tells them, beside the ones it set in Wonkka.
    business_hours: str
    # When the assistant should leave the conversation to a person.
    escalation_rules: str
    # How the business picks a product the customer did not name exactly.
    product_choice: str
    # The questions customers ask most, each answered.
    faqs: List[AssistantKnowledgeFaqsItem]
    # Topics the assistant always passes to a person instead of answering, from a closed list. `discount_request`: the customer asks for a discount or a better price. `refund_or_return`: a refund, a return or an exchange. `payment_problem`: a payment that failed, was charged twice or did not arrive. `large_order`: buying wholesale or a large quantity. `custom_quote`: a quote for an event, a group or something not in the catalog. `health_question`: a health or medical question, or whether a treatment suits them. `job_or_supplier`: working at the business, selling to it or offering a partnership.
    handoff_topics: List[Literal["discount_request", "refund_or_return", "payment_problem", "large_order", "custom_quote", "health_question", "job_or_supplier"]]


class AssistantKnowledgeFaqsItem(TypedDict):
    id: str
    question: str
    answer: str


class AssistantKnowledgeWrite(TypedDict, total=False):
    # What the business is and does, in its own words.
    business_description: str
    # What happens when a customer cancels or does not come.
    cancellation_policy: str
    # How returns and exchanges of products work.
    returns_policy: str
    # How to get there and what to bring.
    arrival_instructions: str
    # Where else the business can be reached.
    alternate_contact: str
    # The opening hours as the business tells them, beside the ones it set in Wonkka.
    business_hours: str
    # When the assistant should leave the conversation to a person.
    escalation_rules: str
    # How the business picks a product the customer did not name exactly.
    product_choice: str
    # The whole list of frequent questions: it replaces the one there was.
    faqs: List[AssistantKnowledgeWriteFaqsItem]
    # Topics the assistant always passes to a person instead of answering, from a closed list. `discount_request`: the customer asks for a discount or a better price. `refund_or_return`: a refund, a return or an exchange. `payment_problem`: a payment that failed, was charged twice or did not arrive. `large_order`: buying wholesale or a large quantity. `custom_quote`: a quote for an event, a group or something not in the catalog. `health_question`: a health or medical question, or whether a treatment suits them. `job_or_supplier`: working at the business, selling to it or offering a partnership. The list replaces the one there was; send it empty to pass none.
    handoff_topics: List[Literal["discount_request", "refund_or_return", "payment_problem", "large_order", "custom_quote", "health_question", "job_or_supplier"]]


class AssistantKnowledgeWriteFaqsItem(TypedDict):
    question: str
    answer: str


class Availability(TypedDict):
    """The times a service can still be booked, on one day or over a few."""

    object: Literal["availability"]
    service_id: str
    # The day read, or the first one of a range.
    date: str
    # The last day read: the same as `date` when one day was asked for.
    date_to: str
    # The location's time zone, which `date` is read in.
    timezone: str
    slots: List[AvailabilitySlotsItem]
    # For a rental by dates, the period `rental_starts` counts and prices: the one asked for, or the rental's own. What `POST /bookings` takes as `stay_unit`. Null for a service booked by the hour.
    stay_unit: Literal["day", "night", "week", "half_month", "month"] | None
    # For a rental by dates (the service's `rental_terms`), the dates it can start on; its `slots` are empty. Lengths go up to 30 unless its minimum or the `stay_units` asked for is longer. Null for a service booked by the hour.
    rental_starts: List[AvailabilityRentalStartsItem] | None


class AvailabilitySlotsItem(TypedDict):
    # A moment in UTC, in ISO 8601.
    starts_at: str
    # A moment in UTC, in ISO 8601.
    ends_at: str
    # Who is free at that time, for a service that needs a professional; empty otherwise.
    professional_ids: List[str]
    # The units free at that time, for a service booked by unit; empty otherwise.
    resource_ids: List[str]


class AvailabilityRentalStartsItem(TypedDict):
    # The date it can start on, in the location's time zone.
    date: str
    # When it is handed over that day: what `POST /bookings` takes as `starts_at`.
    starts_at: str
    # Each length it can be rented for from that date, with its list price for all of it. It may skip one: one night can be taken or end on a closed day while two are fine.
    lengths: List[AvailabilityRentalStartsItemLengthsItem]


class AvailabilityRentalStartsItemLengthsItem(TypedDict):
    # How many periods: what `POST /bookings` takes as `stay_units`.
    stay_units: int
    # A moment in UTC, in ISO 8601.
    ends_at: str
    price: Money


class Block(TypedDict):
    """A stretch of time the agenda takes no bookings in: a closure of the location, or time off of a professional or a unit."""

    id: str
    object: Literal["block"]
    location_id: str
    # What it closes: the whole location, one professional's agenda or one unit.
    scope: Literal["location", "professional", "resource"]
    professional: BlockProfessional | None
    resource: BlockResource | None
    # A moment in UTC, in ISO 8601.
    starts_at: str
    # A moment in UTC, in ISO 8601.
    ends_at: str
    # Why, as the customers who ask for that time are told.
    reason: str | None
    # A moment in UTC, in ISO 8601.
    created_at: str
    # A moment in UTC, in ISO 8601.
    updated_at: str


class BlockProfessional(TypedDict):
    id: str
    name: str


class BlockResource(TypedDict):
    id: str
    name: str


class _BlockCreateRequired(TypedDict):
    # When it starts, in ISO 8601.
    starts_at: str
    # When it ends, in ISO 8601: after `starts_at`, in the future and at most a year later.
    ends_at: str


class BlockCreate(_BlockCreateRequired, total=False):
    # Only this professional's agenda. Left out with `resource_id`, the whole location closes.
    professional_id: str
    # Only this unit. Not together with `professional_id`.
    resource_id: str
    # Why, as the customers who ask for that time are told.
    reason: str
    # Whether the classes it takes off the agenda are left for their members with a fixed slot to make up another day. `false` for the business's own holidays, when nobody gets a class back.
    makeups: bool


class BlockDeleted(TypedDict):
    id: str
    object: Literal["block"]
    deleted: Literal[True]


class BlockList(TypedDict):
    object: Literal["list"]
    data: List[Block]
    # Send it as `cursor` to read the next page. Null on the last page.
    next_cursor: str | None


class Booking(TypedDict):
    """A time a customer reserved."""

    id: str
    object: Literal["booking"]
    # The booking's number, as the business and the customer read it.
    reference: str
    # Your own id for it, when your system created it through the API.
    external_id: str | None
    location_id: str
    # `pending_payment` holds the time while the customer pays; `confirmed` is booked; `completed` already happened; `canceled` and `expired` freed the time.
    status: Literal["pending_payment", "confirmed", "completed", "canceled", "expired"]
    # An appointment with the business, or something it rents out.
    kind: Literal["appointment", "rental"]
    service: BookingService
    # Who attends it, when the service has someone.
    professional: BookingProfessional | None
    # The unit it takes (a court, a room), when the service is booked by unit.
    resource: BookingResource | None
    # A moment in UTC, in ISO 8601.
    starts_at: str
    # A moment in UTC, in ISO 8601.
    ends_at: str
    # What a rental by dates was booked in; null for any other booking.
    stay_unit: Literal["day", "night", "week", "half_month", "month"] | None
    # How many periods it was booked for; null for any other booking.
    stay_units: int | None
    customer: BookingCustomer | None
    # Who comes, when it is not the customer who booked.
    attendee_name: str | None
    # Where the business goes, for a service it gives at the customer's address. Null when the customer comes to the business.
    visit: BookingVisit | None
    # Whether the customer came, as the team marked it once the time started. Null while nobody said: it is not a no-show by default.
    attendance: Literal["attended", "no_show"] | None
    # When the customer confirmed they are coming, from a reminder. Null until they do, and again when the booking moves to another time.
    customer_confirmed_at: str | None
    # What the business asks ahead to hold the time, when it asks for a deposit; null when it asks for nothing or for the full price.
    deposit: Money | None
    # A public page of the booking, with the links that add it to the customer's calendar.
    calendar_url: str | None
    total: Money
    # What the business collected and still keeps, online or by hand: everything collected less `refunded`.
    paid: Money
    # What was given back to the customer, of what they had paid.
    refunded: Money
    # What is still owed: `total` less everything collected, which is `paid` plus `refunded`, and never below 0. A refund does not reopen the debt: paid in full and then refunded in full, it reads `paid` 0, `refunded` the total and `balance` 0.
    balance: Money
    source: Literal["whatsapp", "dashboard", "import", "api", "system"]
    # A moment in UTC, in ISO 8601.
    created_at: str
    # A moment in UTC, in ISO 8601.
    updated_at: str
    canceled_at: str | None


class BookingService(TypedDict):
    id: str
    name: str


class BookingProfessional(TypedDict):
    id: str
    name: str


class BookingResource(TypedDict):
    id: str
    name: str


class BookingCustomer(TypedDict):
    id: str
    external_id: str | None
    name: str | None
    phone: str | None


class BookingVisit(TypedDict):
    address: str
    # How to find or enter it: the floor, the doorbell.
    details: str | None
    latitude: float | None
    longitude: float | None


class BookingAttendance(TypedDict):
    # `attended`: the customer came. `no_show`: they did not. `clear`: takes the mark back, and the booking's `attendance` reads null again.
    attendance: Literal["attended", "no_show", "clear"]


class _BookingCancelRequired(TypedDict):
    # Why it is cancelled. The customer reads it.
    reason: str


class BookingCancel(_BookingCancelRequired, total=False):
    # Whether the customer is told on WhatsApp. Left out, they are.
    notify_customer: bool


class _BookingCreateRequired(TypedDict):
    # Who books: the customer's `id`, or `ext:` followed by your `external_id`. Create the customer first with `PUT /customers/{id}`.
    customer_id: str
    service_id: str
    # When it starts, in ISO 8601. For a rental by dates, any time of the date it starts on, in the location's time zone: its hours are the rental's own.
    starts_at: str


class BookingCreate(_BookingCreateRequired, total=False):
    # Your own id for the booking. Sending the same one again creates nothing new and answers with the booking already made, so a retry is safe. An id another kind of record holds, or a record outside the key's location, is refused with `request.invalid` on `external_id`; so is the same id sent for a different customer by a key without `bookings:read`.
    external_id: str
    # Who comes, when it is not the customer who books, such as their son. The team sees the name on the booking, and the records the business asks for are that person's. The confirmation and the payment stay the customer's.
    attendee_name: str
    # Where the business goes. Required when the service's `place` is `customer`, and not read for any other. The zones the business serves bind only what customers book on their own, so check them before booking.
    visit: BookingCreateVisit
    # When it ends. Left out, the service's own duration decides. Not read when `stay_units` is sent. For a rental by dates, any time of the date it ends on: without `stay_unit`, the booking takes the cheapest of the periods it is sold by that goes exactly from one date to the other.
    ends_at: str
    # How many periods of `stay_unit`, for a rental by dates (the service's `rental_terms`). Left out, they are counted from `starts_at` to `ends_at` and, without an end, it is the fewest the rental takes. Sent for anything else, the booking is refused.
    stay_units: int
    # Which of the periods the rental is sold by: the `unit` of its `rental_terms` or of one in `other_rates`, at that one's price. Left out, it is the rental's own `unit`, or the cheapest that fits when only `ends_at` is sent. Any other, or one sent for a service not rented by dates, is refused.
    stay_unit: Literal["day", "night", "week", "half_month", "month"]
    # Who attends it. Required when the service needs a professional.
    professional_id: str
    # The unit it takes, for a service booked by unit. Left out, the first free one is given.
    resource_id: str
    # A discount code of the business. One that does not exist or no longer applies refuses the booking.
    discount_code: str
    # How the customer pays ahead, one of the service's `payment_methods`. A booking with something to pay ahead (the service's `prepayment`, or the deposit the business asks of a customer who missed or moved bookings) then waits as `pending_payment`, and the customer gets the payment request on WhatsApp; one with nothing to pay ahead is confirmed, at that way's price. Left out, the customer pays at the place and the booking is confirmed, but only when nothing has to be paid ahead: a booking that has to be is refused with `booking.rejected`, so leaving this out never skips a prepayment. Where the location takes no payment ahead (the service's `payment_methods` is empty), such a booking is made as `pending_payment` and waits for its payment, which `GET /payments` lists, to be confirmed with `POST /payments/{id}/confirm`.
    payment_method: Literal["online", "online_transfer", "bank_transfer"]
    # For a system the team operates, such as the front desk's: `true` books as the team would in the panel. The minimum notice, the booking window and the records the business requires before booking, which bind only what customers book on their own, are not applied; the deposit asked of a customer who missed or moved bookings is not asked; and `payment_method` can be left out of a booking whose service has a `prepayment`: the customer pays at the place, and the booking waits as `pending_payment` until its payment, which `GET /payments` lists, is confirmed with `POST /payments/{id}/confirm`, as when the team picks paying at the place. The panel has no way to confirm such a booking unpaid, so neither does this. Left out, `false`.
    override_rules: bool


class _BookingCreateVisitRequired(TypedDict):
    address: str


class BookingCreateVisit(_BookingCreateVisitRequired, total=False):
    """Where the business goes. Required when the service's `place` is `customer`, and not read for any other. The zones the business serves bind only what customers book on their own, so check them before booking."""

    # How to find or enter it: the floor, the doorbell.
    details: str
    latitude: float
    longitude: float


class BookingGroup(TypedDict):
    """Several bookings made in one request."""

    object: Literal["booking_group"]
    # The bookings made, in the order they were sent.
    bookings: List[Booking]
    # The bookings that were not made while others of the group were: one that lost its time to someone else just then, or that a rule checked only when it is made refused (its discount code, its payment ahead). The answer is still a 200. Empty almost always.
    rejected: List[BookingGroupRejectedItem]


class BookingGroupRejectedItem(TypedDict):
    # The position of the booking in `items`, from 0.
    index: int
    # Why it was not made, in the workspace's language.
    detail: str


class BookingGroupCreate(TypedDict):
    # The bookings to make, each as `POST /bookings` takes it, for one customer or several.
    items: List[BookingCreate]


class BookingList(TypedDict):
    object: Literal["list"]
    data: List[Booking]
    # Send it as `cursor` to read the next page. Null on the last page.
    next_cursor: str | None


class _BookingPaymentRequired(TypedDict):
    # How the customer paid.
    method: Literal["cash", "bank_transfer", "card", "other"]


class BookingPayment(_BookingPaymentRequired, total=False):
    # What was collected. Left out, it is everything the booking still owes.
    amount: BookingPaymentAmount
    # Your id for the payment. Sending the same one again records nothing new, so a retry is safe.
    external_id: str
    note: str
    # Whether the customer gets the receipt on WhatsApp. Left out, the business's own rule decides.
    notify_customer: bool


class BookingPaymentAmount(TypedDict):
    """What was collected. Left out, it is everything the booking still owes."""

    amount: int
    currency: str


class BookingRepeat(TypedDict):
    """A booking repeated on other dates, date by date."""

    object: Literal["booking_repeat"]
    # The booking repeated.
    booking_id: str
    # Each date asked for, in order.
    dates: List[BookingRepeatDatesItem]


class BookingRepeatDatesItem(TypedDict):
    # A moment in UTC, in ISO 8601.
    starts_at: str
    # `booked` carries its `booking`; `unavailable` was not booked, and `detail` says why.
    status: Literal["booked", "unavailable"]
    booking: Booking | None
    detail: str | None


class BookingRepeatCreate(TypedDict, total=False):
    # For a series: how often it comes back after the booking, always at the same local time. `week` and `two_weeks` keep its weekday; `month` its day of the month, or the last one of a shorter month. Send it with `count`, or send `starts_at` instead.
    every: Literal["week", "two_weeks", "month"]
    # With `every`: how many bookings to add, the one that is repeated aside. Dates that already passed are skipped, so an old booking repeats from the next date on.
    count: int
    # To book it again at times of your choice, in ISO 8601: one to duplicate the booking, several for dates with no fixed interval. Send it instead of `every` and `count`.
    starts_at: List[str]
    # Who attends the copies. Left out, the same person.
    professional_id: str
    # The unit the copies take. Left out, the same one when the customer chooses the unit of that service, or the first free one when they do not.
    resource_id: str
    # For a system the team operates: `true` books as the team would in the panel, as in `POST /bookings`. The minimum notice, the booking window and the records the business requires are not applied. Left out, `false`.
    override_rules: bool
    # What to do with a date that cannot be booked. Left out or `false`, none is booked and the error's `issues` say which dates and why; `true` books the others and marks that one `unavailable`.
    skip_unavailable: bool
    # How the customer pays each copy ahead, as in `POST /bookings`: each one with something to pay ahead waits as `pending_payment` with a payment request of its own.
    payment_method: Literal["online", "online_transfer", "bank_transfer"]
    # Your own id for the repetition. Each booking gets it as its `external_id`, followed by `:` and its local start (`SERIE-12:2026-12-08T12:00`), so sending the same dates again answers with the bookings already made.
    external_id: str


class BookingRepeatPreview(TypedDict):
    """The dates a booking can be repeated on. Nothing is booked."""

    object: Literal["booking_repeat_preview"]
    # The booking repeated.
    booking_id: str
    # Each date asked for, in order.
    dates: List[BookingRepeatPreviewDatesItem]


class BookingRepeatPreviewDatesItem(TypedDict):
    # A moment in UTC, in ISO 8601.
    starts_at: str
    # A moment in UTC, in ISO 8601.
    ends_at: str
    # Whether the booking can be repeated then.
    available: bool
    # Why it cannot: the time is taken, outside the hours or beyond what customers may book. Null when it can.
    detail: str | None


class BookingRepeatPreviewCreate(TypedDict, total=False):
    # For a series: how often it comes back after the booking, always at the same local time. `week` and `two_weeks` keep its weekday; `month` its day of the month, or the last one of a shorter month. Send it with `count`, or send `starts_at` instead.
    every: Literal["week", "two_weeks", "month"]
    # With `every`: how many bookings to add, the one that is repeated aside. Dates that already passed are skipped, so an old booking repeats from the next date on.
    count: int
    # To book it again at times of your choice, in ISO 8601: one to duplicate the booking, several for dates with no fixed interval. Send it instead of `every` and `count`.
    starts_at: List[str]
    # Who attends the copies. Left out, the same person.
    professional_id: str
    # The unit the copies take. Left out, the same one when the customer chooses the unit of that service, or the first free one when they do not.
    resource_id: str
    # For a system the team operates: `true` books as the team would in the panel, as in `POST /bookings`. The minimum notice, the booking window and the records the business requires are not applied. Left out, `false`.
    override_rules: bool


class _BookingRescheduleRequired(TypedDict):
    # When it starts now, in ISO 8601. The booking keeps its length. A rental by dates moves to that date, in the location's time zone, and keeps its hours too.
    starts_at: str


class BookingReschedule(_BookingRescheduleRequired, total=False):
    # Who attends it now. Left out, the same person.
    professional_id: str
    # The unit it takes now. Left out, the same one.
    resource_id: str
    # Whether the customer is told on WhatsApp. Left out, they are.
    notify_customer: bool


class BookingSettings(TypedDict):
    """The rules a location takes bookings by. Free times and new bookings already follow them."""

    object: Literal["booking_settings"]
    location_id: str
    # The location's time zone, which its hours are read in.
    timezone: str
    # When the location is usually open each week. An hours change (`GET /hours-changes`) replaces it on its dates. A professional or a unit with hours of their own follows those instead, kept inside an hours change of the location on its dates.
    opening_hours: List[BookingSettingsOpeningHoursItem]
    # How many days ahead a booking can be made: today and this many days after it. Null: no limit.
    booking_window_days: int | None
    # How long before it starts a time can still be booked. 0: any time that has not passed.
    min_notice_minutes: int
    # Whether a time the customer picks in the chat waits for their confirmation before it is booked. A booking made through the API is booked at once.
    confirmation_required: bool
    # How many bookings of services without a professional or a unit may overlap at the location.
    concurrent_limit: int


class BookingSettingsOpeningHoursItem(TypedDict):
    # The day of the week, from 0 (Sunday) to 6 (Saturday).
    day_of_week: int
    # When it opens, as `HH:MM` in the location's time zone.
    start_time: str
    # When it closes, as `HH:MM` in the location's time zone.
    end_time: str


class CashShift(TypedDict):
    """A shift of the counter's till, from the cash it opened with to the cash counted at its close."""

    id: str
    object: Literal["cash_shift"]
    location_id: str
    # `open` while the till is taking money, `closed` once its cash was counted.
    status: Literal["open", "closed"]
    # A moment in UTC, in ISO 8601.
    opened_at: str
    # Who opened the till, by their name in the workspace.
    opened_by: str | None
    closed_at: str | None
    closed_by: str | None
    # The cash the till started with.
    opening_cash: Money
    # What the location was paid during the shift, one per thing paid: the counter's sales and charges, and the fees, bookings or classes recorded in cash, by card or otherwise, from the panel or through this API. A transfer recorded outside the counter is not in it: it is in the bank, not the drawer.
    sales_count: int
    # What those payments took, every way of paying together.
    sales_total: Money
    # The cash there should be: opening cash, cash taken and cash added, less cash taken out. While open, as it is now.
    expected_cash: Money
    # The cash counted when the till was closed.
    counted_cash: Money | None
    # Counted less expected: above zero there was more cash than there should be, below zero less.
    difference: Money | None
    # What the team wrote when closing, such as why cash was missing.
    notes: str | None


class CashShiftDetail(TypedDict):
    """A till shift with what it took by each way of paying and by what it paid, and the cash moved by hand."""

    id: str
    object: Literal["cash_shift"]
    location_id: str
    # `open` while the till is taking money, `closed` once its cash was counted.
    status: Literal["open", "closed"]
    # A moment in UTC, in ISO 8601.
    opened_at: str
    # Who opened the till, by their name in the workspace.
    opened_by: str | None
    closed_at: str | None
    closed_by: str | None
    # The cash the till started with.
    opening_cash: Money
    # What the location was paid during the shift, one per thing paid: the counter's sales and charges, and the fees, bookings or classes recorded in cash, by card or otherwise, from the panel or through this API. A transfer recorded outside the counter is not in it: it is in the bank, not the drawer.
    sales_count: int
    # What those payments took, every way of paying together.
    sales_total: Money
    # The cash there should be: opening cash, cash taken and cash added, less cash taken out. While open, as it is now.
    expected_cash: Money
    # The cash counted when the till was closed.
    counted_cash: Money | None
    # Counted less expected: above zero there was more cash than there should be, below zero less.
    difference: Money | None
    # What the team wrote when closing, such as why cash was missing.
    notes: str | None
    # What the shift took by each way of paying: as it was counted once closed, as it is now while open. `mercado_pago`, `cresium` and `stripe` are payments the buyer made live on screen through the business's Mercado Pago, Cresium or Stripe account (QR, checkout link, CVU transfer); they never count as cash in the drawer.
    by_method: List[CashShiftDetailByMethodItem]
    # What the shift took by what it paid: as it was counted once closed, as it is now while open.
    by_origin: List[CashShiftDetailByOriginItem]
    # Cash the team added by hand.
    cash_in: Money
    # Cash the team took out by hand.
    cash_out: Money
    # Cash added or taken out by hand, newest first.
    movements: List[CashShiftDetailMovementsItem]


class CashShiftDetailByMethodItem(TypedDict):
    method: Literal["cash", "bank_transfer", "card", "other", "mercado_pago", "cresium", "stripe"]
    amount: Money


class CashShiftDetailByOriginItem(TypedDict):
    # What was paid: `sale` a counter sale, `order` an order placed elsewhere, `appointment` a booking, `rental` a rented resource, `class` a class, `membership` a membership fee, `other` a payment asked for on its own.
    origin: Literal["sale", "order", "appointment", "rental", "class", "membership", "other"]
    amount: Money
    # How many things were paid.
    count: int


class CashShiftDetailMovementsItem(TypedDict):
    id: str
    kind: Literal["in", "out"]
    amount: Money
    reason: str
    # A moment in UTC, in ISO 8601.
    created_at: str


class CashShiftList(TypedDict):
    object: Literal["list"]
    data: List[CashShift]
    # Send it as `cursor` to read the next page. Null on the last page.
    next_cursor: str | None


class Category(TypedDict):
    """A group of products in a location's catalog."""

    id: str
    object: Literal["category"]
    location_id: str
    name: str
    description: str | None
    # Whether the catalog still lists it.
    active: bool
    # Where the business put it in the catalog, lowest first.
    position: int
    # A moment in UTC, in ISO 8601.
    created_at: str
    # A moment in UTC, in ISO 8601.
    updated_at: str


class CategoryList(TypedDict):
    object: Literal["list"]
    data: List[Category]
    # Send it as `cursor` to read the next page. Null on the last page.
    next_cursor: str | None


class CheckIn(TypedDict):
    """One entry of a customer to a location."""

    id: str
    object: Literal["check_in"]
    location_id: str
    # `valid` came in with their membership; `override` was let in by the team though the door refused; `voided` was set aside and never counted.
    status: Literal["valid", "override", "voided"]
    customer: CheckInCustomer
    # The membership the visit counts on, when there is one.
    membership_id: str | None
    access_check_id: str | None
    override_reason: str | None
    # A moment in UTC, in ISO 8601.
    checked_in_at: str


class CheckInCustomer(TypedDict):
    id: str
    external_id: str | None
    name: str | None
    phone: str | None


class _CheckInCreateRequired(TypedDict):
    # The `id` of the access check that let them in.
    access_check_id: str


class CheckInCreate(_CheckInCreateRequired, total=False):
    # Why someone the door refused is let in anyway. Required for a check that was not `allowed`; such a check-in spends no visit.
    override_reason: str


class CheckInList(TypedDict):
    object: Literal["list"]
    data: List[CheckIn]
    # Send it as `cursor` to read the next page. Null on the last page.
    next_cursor: str | None


class _ClassCancelRequired(TypedDict):
    # Why it is cancelled. Everyone enrolled reads it.
    reason: str


class ClassCancel(_ClassCancelRequired, total=False):
    # Whether everyone enrolled is told on WhatsApp. Left out, they are.
    notify_customers: bool
    # Whether every member with a fixed slot in it keeps the class to make up another day. Left out, they do.
    makeups: bool


class ClassList(TypedDict):
    object: Literal["list"]
    data: List[ClassSession]
    # Send it as `cursor` to read the next page. Null on the last page.
    next_cursor: str | None


class ClassSchedule(TypedDict):
    """A class's weekly schedule: the days and time it runs. Its classes are written ahead from it, and members keep their fixed days on it."""

    id: str
    object: Literal["class_schedule"]
    location_id: str
    service: ClassScheduleService
    professional: ClassScheduleProfessional | None
    # The days it runs, from 0 (Sunday) to 6 (Saturday).
    weekdays: List[int]
    # When it starts, as `HH:MM` in `timezone`.
    start_time: str
    duration_minutes: int
    capacity: int
    timezone: str
    starts_on: str
    # The last day it runs. Null while it has no end.
    ends_on: str | None
    status: Literal["active", "ended"]
    # When its next class starts. Null when none is ahead.
    next_class_at: str | None
    # A moment in UTC, in ISO 8601.
    updated_at: str


class ClassScheduleService(TypedDict):
    id: str
    name: str


class ClassScheduleProfessional(TypedDict):
    id: str
    name: str


class ClassScheduleList(TypedDict):
    object: Literal["list"]
    data: List[ClassSchedule]
    # Send it as `cursor` to read the next page. Null on the last page.
    next_cursor: str | None


class ClassService(TypedDict):
    """A group class of the catalog, with what a seat costs."""

    id: str
    object: Literal["class_service"]
    location_id: str
    name: str
    # Other names customers use for it; the WhatsApp assistant understands them and its search finds it by them. Up to 8, 40 characters each.
    alternate_names: List[str]
    description: str | None
    duration_minutes: int | None
    # How many people a session takes, unless one says otherwise.
    capacity: int | None
    # What a single class costs today.
    price: Money
    # What a trial class costs. Null when the class offers none.
    trial_price: Money | None
    # The next list price the business scheduled, which a class for that day or later already costs. Null when none is scheduled.
    scheduled_price: ClassServiceScheduledPrice | None
    # Whether a session must have someone assigned to give it.
    requires_professional: bool
    # Who can give the class.
    professionals: List[ClassServiceProfessionalsItem]
    # Whether the business still offers it.
    active: bool


class ClassServiceScheduledPrice(TypedDict):
    price: Money
    # The day it holds from, as `YYYY-MM-DD` in the location's time zone.
    effective_on: str


class ClassServiceProfessionalsItem(TypedDict):
    id: str
    name: str


class ClassServiceList(TypedDict):
    object: Literal["list"]
    data: List[ClassService]
    # Send it as `cursor` to read the next page. Null on the last page.
    next_cursor: str | None


class ClassSession(TypedDict):
    """One session of a group class, on a date, with its seats."""

    id: str
    object: Literal["class_session"]
    location_id: str
    # `scheduled` is on; `canceled` will not happen.
    status: Literal["scheduled", "canceled"]
    # The class that is given, as the catalog names it.
    service: ClassSessionService
    # Who gives it, when someone is assigned.
    professional: ClassSessionProfessional | None
    # A moment in UTC, in ISO 8601.
    starts_at: str
    # A moment in UTC, in ISO 8601.
    ends_at: str
    # The weekly schedule the class comes from (`GET /class-schedules`). Null for a class added on its own.
    schedule_id: str | None
    # What one seat costs that day, taken as a single class (`kind: single`).
    price: Money
    # What a trial class costs, when the class offers one. Null when it does not.
    trial_price: Money | None
    # How full the class is right now.
    seats: ClassSessionSeats
    # A moment in UTC, in ISO 8601.
    created_at: str
    # A moment in UTC, in ISO 8601.
    updated_at: str
    canceled_at: str | None


class ClassSessionService(TypedDict):
    """The class that is given, as the catalog names it."""

    id: str
    name: str


class ClassSessionProfessional(TypedDict):
    id: str
    name: str


class ClassSessionSeats(TypedDict):
    """How full the class is right now."""

    capacity: int
    # Seats nobody else can take: people enrolled, and seats members keep with their fixed schedule.
    taken: int
    # People in line for a seat that frees up.
    waitlisted: int
    # Seats one more person can still take.
    available: int


class Conversation(TypedDict):
    """A contact's WhatsApp chat with the business as the panel's inbox lists it: who has it and whether it waits for a person. What was said is under its messages."""

    id: str
    object: Literal["conversation"]
    location_id: str
    # The customer the contact is. Null while they are not one yet.
    customer: ConversationCustomer | None
    # Who the business is talking to.
    contact: ConversationContact
    # `automated` while the assistant answers, `handoff` once it is the team's (the assistant asked for a person, or someone took it), and `resolved` after the team closed it. A resolved conversation the customer writes to again is `automated` again.
    status: Literal["automated", "handoff", "resolved"]
    # Who answers the customer right now. `team` while a person holds the conversation, and always where the assistant is switched off.
    handled_by: Literal["assistant", "team"]
    # The person of the team who took the conversation in the panel. Null when nobody did.
    held_by: ConversationHeldBy | None
    # Until when the assistant stays out of the conversation; it moves on with each reply of the team. Null when there is no hold.
    hold_until: str | None
    # Why the conversation waits for a person nobody has taken yet: the customer `requested` one, a `failure` on our side, they tapped to `reschedule` or `cancel` while a person had the chat, or what they asked went `unanswered`. Null otherwise.
    handoff_reason: Literal["requested", "failure", "reschedule", "cancel", "unanswered"] | None
    # Who follows the case until it is resolved. Unlike `held_by`, it does not end with the hold.
    responsible: ConversationResponsible | None
    # The labels the team put on the contact.
    labels: List[ConversationLabelsItem]
    # How many of the customer's messages the person who created the API key has not read in the panel yet, up to 100. Null inside an event, which nobody in particular reads.
    unread: int | None
    # Whether the customer wrote in the last 24 hours. Only then does WhatsApp take a free-text message, so only then can one be sent here.
    service_window_open: bool
    # When that window closes. Null when it is closed.
    service_window_closes_at: str | None
    # When the conversation last moved.
    last_message_at: str
    # Who sent the last message, when it is known.
    last_message_from: Literal["customer", "assistant", "team"] | None


class ConversationCustomer(TypedDict):
    id: str
    external_id: str | None
    name: str | None
    phone: str | None


class ConversationContact(TypedDict):
    """Who the business is talking to."""

    # How the panel names the chat: the name the business saved the contact under, else the customer's name, their WhatsApp profile name or their number.
    name: str
    # In E.164 format. Null when WhatsApp hides it.
    phone: str | None


class ConversationHeldBy(TypedDict):
    id: str
    name: str


class ConversationResponsible(TypedDict):
    id: str
    name: str


class ConversationLabelsItem(TypedDict):
    id: str
    name: str
    color: str


class ConversationList(TypedDict):
    object: Literal["list"]
    data: List[Conversation]
    # Send it as `cursor` to read the next page. Null on the last page.
    next_cursor: str | None


class Customer(TypedDict):
    """Someone the business serves."""

    id: str
    object: Literal["customer"]
    # Your own id for the customer. Unique in the workspace. Use it to address the customer as `ext:<external_id>`.
    external_id: str | None
    name: str | None
    # In E.164 format.
    phone: str | None
    email: str | None
    # The customer's identity document, when known.
    document: CustomerDocument | None
    default_address: str | None
    # Whether the customer asked to stop receiving automated WhatsApp messages.
    whatsapp_opted_out: bool
    # Where the customer came from: they wrote on WhatsApp, the team added them in the panel (`dashboard`) or at the counter for a delivery, a spreadsheet import, this API, or Wonkka itself.
    source: Literal["whatsapp", "dashboard", "counter", "import", "api", "system"]
    # Whether the customer can still take a trial class (`kind: trial`), where a class offers one: they have not taken theirs and were never a member.
    trial_class_available: bool
    # A moment in UTC, in ISO 8601.
    created_at: str
    # A moment in UTC, in ISO 8601.
    updated_at: str


class CustomerDocument(TypedDict):
    type: str
    number: str


class CustomerInsights(TypedDict):
    """What a location knows about a customer from their history, as the panel's customer sheet shows it."""

    object: Literal["customer_insights"]
    customer_id: str
    # The location these figures were counted at.
    location_id: str
    # Where the customer stands: `first_visit` has not come yet, `new` came a few times, `regular` keeps coming, and `lapsed` has been away for longer than they usually are.
    segment: Literal["first_visit", "new", "regular", "lapsed"]
    # Whether Wonkka's automatic WhatsApp messages reach the customer at this location: `reachable`; `no_phone`; `opted_out`, they asked not to be written to; `not_allowed`, the business limited who the assistant talks to and they are left out; `automations_off`, the assistant is switched off.
    whatsapp_status: Literal["reachable", "no_phone", "opted_out", "not_allowed", "automations_off"]
    # Bookings, rentals and classes that already started and the customer kept.
    visits: int
    # Visits the customer was marked absent from.
    no_shows: int
    # Bookings and classes that were cancelled, by anyone.
    canceled: int
    # The share of started visits the customer came to, from 0 to 1. Null before any.
    attendance_rate: float | None
    # What the customer paid the location so far.
    spent: Money
    # Past operations with a price and no payment recorded. Null when nothing is owed, or the location does not record payments.
    unpaid: CustomerInsightsUnpaid | None
    first_visit_at: str | None
    last_visit_at: str | None
    # When their next booking, rental or class starts. Null when none is ahead.
    next_visit_at: str | None
    # Null until the customer came at least twice.
    average_days_between_visits: float | None


class CustomerInsightsUnpaid(TypedDict):
    # How many past operations are still owed.
    count: int
    total: Money


class CustomerList(TypedDict):
    object: Literal["list"]
    data: List[Customer]
    # Send it as `cursor` to read the next page. Null on the last page.
    next_cursor: str | None


class CustomerLoyalty(TypedDict):
    object: Literal["customer_loyalty"]
    customer_id: str
    cards: List[CustomerLoyaltyCardsItem]


class CustomerLoyaltyCardsItem(TypedDict):
    program_id: str
    program_name: str
    stamps: int
    stamps_required: int
    # Its rewards: each is a personal discount code, good at any checkout that takes a code (`discount_code` when quoting or creating an order).
    rewards: List[CustomerLoyaltyCardsItemRewardsItem]


class CustomerLoyaltyCardsItemRewardsItem(TypedDict):
    code: str
    # `reserved` is held by a purchase waiting for its payment; `voided` was taken back by the business.
    status: Literal["available", "reserved", "redeemed", "expired", "voided"]
    expires_at: str | None


class CustomerNotes(TypedDict):
    """What the team keeps written about a customer. Private to the team: never shown to the customer or to the assistant."""

    object: Literal["customer_notes"]
    customer_id: str
    # Null when the team keeps none.
    notes: str | None


class CustomerNotesWrite(TypedDict):
    # The notes as they should read from now on: they replace what was there. `null` or an empty text clears them.
    notes: str | None


class CustomerRecord(TypedDict):
    """That a customer has a record: which, from when and until when. What it says, its files and its signature are never part of the API."""

    id: str
    object: Literal["customer_record"]
    location_id: str
    # Whose it is. Their name and phone are read from `GET /customers/{id}`, with its own scope.
    customer: CustomerRecordCustomer
    # Who it is about, when it is someone the customer books for, such as their son. Null: the customer themselves.
    attendee_name: str | None
    # The record type.
    type: CustomerRecordType
    # The visit it was written for, when there is one.
    booking_id: str | None
    standing: Literal["valid", "expiring", "expired"]
    # Whether it was signed. A signed record never changes.
    signed: bool
    # Whether the customer filled it in from a link.
    filled_by_customer: bool
    # The date on the record.
    recorded_at: str
    # When it stops being valid. Null: never.
    expires_at: str | None
    # A moment in UTC, in ISO 8601.
    created_at: str


class CustomerRecordCustomer(TypedDict):
    """Whose it is. Their name and phone are read from `GET /customers/{id}`, with its own scope."""

    id: str
    external_id: str | None


class CustomerRecordType(TypedDict):
    """The record type."""

    id: str
    # What the business calls it. Null when the type is `restricted`.
    name: str | None
    # Whether only some of the team may read its records. Its name then stays out of the API.
    restricted: bool


class CustomerRecordList(TypedDict):
    object: Literal["list"]
    data: List[CustomerRecord]
    # Send it as `cursor` to read the next page. Null on the last page.
    next_cursor: str | None


class CustomerRecordStanding(TypedDict):
    """How a customer stands with each record the business keeps."""

    object: Literal["customer_record_standing"]
    customer_id: str
    # Who it is about, when it is someone the customer books for, such as their son. Null: the customer themselves.
    attendee_name: str | None
    location_id: str
    types: List[CustomerRecordStandingTypesItem]


class CustomerRecordStandingTypesItem(TypedDict):
    # The record type.
    type: CustomerRecordStandingTypesItemType
    # Whether a booking or the door asks for it.
    required: bool
    # `missing`: never given. `valid`. `expiring`: valid, with 15 days or less left. `expired`. Null for a type written on each visit, which nobody owes.
    standing: Literal["missing", "valid", "expiring", "expired"] | None
    # When the one that lasts longest stops being valid, or stopped. Null when there is none or it never expires.
    expires_at: str | None
    # The link the customer has and did not answer yet, if any. `POST /record-requests` gives its `url` again.
    open_request: CustomerRecordStandingTypesItemOpenRequest | None


class CustomerRecordStandingTypesItemType(TypedDict):
    """The record type."""

    id: str
    # What the business calls it. Null when the type is `restricted`.
    name: str | None
    # Whether only some of the team may read its records. Its name then stays out of the API.
    restricted: bool


class CustomerRecordStandingTypesItemOpenRequest(TypedDict):
    id: str
    # A moment in UTC, in ISO 8601.
    created_at: str
    # A moment in UTC, in ISO 8601.
    expires_at: str


class CustomerWrite(TypedDict, total=False):
    name: str | None
    # In E.164 format.
    phone: str | None
    email: str | None
    document: CustomerWriteDocument | None
    default_address: str | None
    # Send `true` to record that the customer asked not to be written to: Wonkka stops its automatic WhatsApp messages to them. It cannot be cleared here: writing again is the customer's own decision.
    whatsapp_opted_out: Literal[True]


class _CustomerWriteDocumentRequired(TypedDict):
    number: str


class CustomerWriteDocument(_CustomerWriteDocumentRequired, total=False):
    type: str


class DeliveryOptions(TypedDict):
    """Where and when a location delivers."""

    object: Literal["delivery_options"]
    location_id: str
    # The day the slots are read for. Null when the business has no delivery slots.
    date: str | None
    # The location's time zone, which `date` is read in.
    timezone: str
    # The zones the business delivers to. Empty when it drew none.
    zones: List[DeliveryOptionsZonesItem]
    # The delivery slots that run that day, earliest first. Empty when the business delivers at any time.
    slots: List[DeliveryOptionsSlotsItem]


class DeliveryOptionsZonesItem(TypedDict):
    # Send it as `fulfillment.delivery_zone_id`.
    id: str
    name: str
    # The zone's own delivery fee. Null when it has none and the general fee applies.
    fee: Money | None


class DeliveryOptionsSlotsItem(TypedDict):
    # Send it as `fulfillment.delivery_slot_id`.
    id: str
    name: str
    # A moment in UTC, in ISO 8601.
    starts_at: str
    # A moment in UTC, in ISO 8601.
    ends_at: str
    # What a delivery in it costs, for the zone asked about. Null when the slot does not go to that zone.
    fee: Money | None
    # Deliveries it takes that day. Null is no limit.
    capacity: int | None
    # Deliveries already in it.
    booked: int
    # `open` takes the order. `full` reached its limit. `over` already ended. `closed`: the business is closed then. `not_here`: it does not go to that zone. `closed_for_orders`: too close to its start.
    status: Literal["open", "full", "over", "closed", "not_here", "closed_for_orders"]


class DiningSettings(TypedDict):
    """How a location's dining room works."""

    object: Literal["dining_settings"]
    location_id: str
    # The location's time zone, which its hours are read in.
    timezone: str
    # What each person who pays it is charged with a table's first order. Null when none is charged. Wonkka adds it by itself: never send it as an item.
    cover: DiningSettingsCover | None
    # Whether an order a diner sends from the table's QR is paid before it goes to the kitchen.
    pay_ahead: bool
    tips: DiningSettingsTips
    # Whether the kitchen takes orders now. Null when it keeps no hours of its own.
    kitchen: DiningSettingsKitchen | None
    # Who serves tables, for a bill and its tips.
    waiters: List[DiningSettingsWaitersItem]
    # The parts of the room with tables.
    areas: List[DiningSettingsAreasItem]
    reservations: DiningSettingsReservations


class DiningSettingsCover(TypedDict):
    name: str
    price: Money
    note: str | None


class DiningSettingsTips(TypedDict):
    # Whether a tip is suggested when a table is charged.
    suggested: bool
    # The percentages suggested, none of them chosen.
    percents: List[int]
    # The least a tip must be, where the country's law sets one: a payment with less is refused. Null elsewhere.
    minimum_percent: int | None


class DiningSettingsKitchen(TypedDict):
    open: bool
    # When it stops taking orders, or takes them again. Null when that is not known.
    changes_at: str | None


class DiningSettingsWaitersItem(TypedDict):
    id: str
    name: str


class DiningSettingsAreasItem(TypedDict):
    id: str
    name: str
    outdoors: bool
    covered: bool
    heated: bool
    # Whether a customer may ask to sit there.
    bookable: bool


class DiningSettingsReservations(TypedDict):
    # Whether customers can reserve a table.
    enabled: bool
    # How long a table is kept for whoever reserved it.
    duration_minutes: int
    # The largest group that reserves on its own; the team arranges a bigger one.
    max_guests: int
    # How long before it a time can still be reserved.
    notice_minutes: int
    # How many days ahead a table can be reserved.
    days_ahead: int
    # What the business asks per person to keep a table, taken off the bill. Null when it asks nothing.
    deposit_per_guest: Money | None
    # A customer who cancels this many hours before gets the deposit back. Null: it is not returned.
    refund_hours: int | None


class DiningTable(TypedDict):
    """A table of the dining room."""

    id: str
    object: Literal["table"]
    location_id: str
    # Its name or number, as the team and its QR say it.
    name: str
    # How many people it sits.
    seats: int
    floor: DiningTableFloor
    # The part of the room it is in: a zone, the bar, or its floor when it is in none. Null when nothing says.
    area: DiningTableArea | None
    # What it needs now, the most urgent first: `new_order` has an order nobody accepted, `calling` asked for someone, `bill_requested` asked for the bill, `ready` has dishes to bring, `taken` is in use and needs nothing, and `free` has no open bill.
    status: Literal["free", "taken", "new_order", "calling", "bill_requested", "ready"]
    # Its open bill. Null while it is free.
    bill_id: str | None
    # The next reservation the team gave this table, when it is within three hours.
    next_reservation_id: str | None
    # The digital menu for this table, which its QR opens: an order sent from it goes on the table's bill. Null when the business has no site.
    menu_url: str | None


class DiningTableFloor(TypedDict):
    id: str
    name: str


class DiningTableArea(TypedDict):
    id: str
    name: str


class DiningTableList(TypedDict):
    object: Literal["list"]
    data: List[DiningTable]
    # Send it as `cursor` to read the next page. Null on the last page.
    next_cursor: str | None


class DiscountCode(TypedDict):
    """A code a customer types to get a discount."""

    id: str
    object: Literal["discount_code"]
    # What the customer types, in upper case.
    code: str
    description: str | None
    # Only an `active` code can be used.
    status: Literal["draft", "active", "inactive", "archived"]
    discount: DiscountCodeDiscount
    # The most it takes off one order; null is no cap.
    max_discount: Money | None
    # What the order must add up to; null is any amount.
    min_subtotal: Money | None
    starts_at: str | None
    ends_at: str | None
    # How many times it can be used in all; null is no limit.
    max_uses: int | None
    max_uses_per_customer: int | None
    # Purchases that were confirmed with it.
    uses: int
    # `all` is anyone, `first_purchase` only who never bought, and `selected` the customers the business picked.
    eligibility: Literal["all", "first_purchase", "selected"]
    # Whether the assistant may offer it; otherwise the customer has to know it.
    public: bool


class DiscountCodeDiscount(TypedDict):
    type: Literal["percentage", "fixed"]
    # The share taken off, for `percentage`: 10 is 10%.
    percent: float | None
    # The amount taken off the order, for `fixed`.
    amount: Money | None


class _DiscountCodeCreateRequired(TypedDict):
    # Letters, digits, `-` and `_`. Stored in upper case; unique in the workspace.
    code: str


class DiscountCodeCreate(_DiscountCodeCreateRequired, total=False):
    description: str
    # The share it takes off, from 0.01 to 100. Send this or `amount`.
    percent: float
    # The amount it takes off the order. Send this or `percent`.
    amount: DiscountCodeCreateAmount
    # The most it takes off one order.
    max_discount: DiscountCodeCreateMaxDiscount
    # What the order must add up to.
    min_subtotal: DiscountCodeCreateMinSubtotal
    starts_at: str
    ends_at: str
    max_uses: int
    max_uses_per_customer: int
    # Only for customers who never bought. Left out, anyone.
    first_purchase_only: bool
    # Whether the assistant may offer it. Left out, it may; send `false` for a code only whoever has it knows.
    public: bool
    # The ways of paying it is good for. Left out, any.
    payment_methods: List[Literal["online", "online_transfer", "bank_transfer", "cash"]]
    # The products it discounts: each one's `id`, or `ext:` followed by your `external_id`. Left out with `category_ids`, everything.
    product_ids: List[str]
    category_ids: List[str]


class DiscountCodeCreateAmount(TypedDict):
    """The amount it takes off the order. Send this or `percent`."""

    amount: int
    # Must be the workspace's currency.
    currency: str


class DiscountCodeCreateMaxDiscount(TypedDict):
    """The most it takes off one order."""

    amount: int
    # Must be the workspace's currency.
    currency: str


class DiscountCodeCreateMinSubtotal(TypedDict):
    """What the order must add up to."""

    amount: int
    # Must be the workspace's currency.
    currency: str


class DiscountCodeList(TypedDict):
    object: Literal["list"]
    data: List[DiscountCode]
    # Send it as `cursor` to read the next page. Null on the last page.
    next_cursor: str | None


class _DiscountCodeValidateRequired(TypedDict):
    code: str
    # Who would use it: the customer's `id`, or `ext:` followed by your `external_id`.
    customer_id: str
    items: List[DiscountCodeValidateItemsItem]


class DiscountCodeValidate(_DiscountCodeValidateRequired, total=False):
    # How the customer would pay; some codes are good for some ways only.
    payment_method: Literal["online", "online_transfer", "bank_transfer", "cash"]


class DiscountCodeValidateItemsItem(TypedDict):
    # The product's `id`, or `ext:` followed by your `external_id`.
    product_id: str
    quantity: int


class DiscountCodeValidation(TypedDict):
    """Whether a customer can use a discount code on some products."""

    object: Literal["discount_code_validation"]
    code: str
    valid: bool
    # Why it cannot be used, when `valid` is false. `not_found`: no such code. `inactive`: switched off. `not_started` and `expired`: outside its dates. `minimum_not_reached`: the products add up to too little. `payment_method`: not for that way of paying. `not_eligible`: not for this customer. `limit_reached`: used up. `not_applicable`: none of the products take it.
    reason: Literal["not_found", "inactive", "not_started", "expired", "minimum_not_reached", "payment_method", "not_eligible", "limit_reached", "not_applicable", "gift_card_used"] | None
    # The reason as the customer is told, in the business's language.
    message: str | None
    # What the products add up to at their list prices.
    subtotal: Money
    # What the code would take off these products; 0 when it is not valid. An order's promotions may save more, and then the code is set aside: `POST /orders/quote` says what an order really pays.
    discount: Money


class Dispute(TypedDict):
    """A chargeback: a customer contested a card payment with their bank. It is answered in the provider's own dashboard; the payment keeps its history."""

    id: str
    object: Literal["dispute"]
    payment_id: str
    location_id: str
    # `open` waits for the bank's decision; `won` gave the money back to the business; `lost` kept it with the customer.
    status: Literal["open", "won", "lost"]
    # What the customer contested.
    amount: Money
    # Why, as the provider reports it.
    reason: str | None
    # Until when the business can send its evidence, in the provider's own dashboard. Null when the provider set no deadline.
    evidence_due_at: str | None
    # When the provider reported the chargeback.
    opened_at: str
    resolved_at: str | None
    # A moment in UTC, in ISO 8601.
    updated_at: str


class DisputeList(TypedDict):
    object: Literal["list"]
    data: List[Dispute]
    # Send it as `cursor` to read the next page. Null on the last page.
    next_cursor: str | None


class Enrollment(TypedDict):
    """A customer's seat in a class."""

    id: str
    object: Literal["enrollment"]
    # The enrollment's number, as the business and the customer read it. Null while the person only waits in line.
    reference: str | None
    location_id: str
    # `enrolled` has a seat; `waitlisted` is in line for one; `canceled` gave it up.
    status: Literal["enrolled", "waitlisted", "canceled"]
    # The class the seat is in.
    class_session: EnrollmentClassSession
    customer: EnrollmentCustomer
    # How many seats the customer took.
    seats: int
    # Whether it is the customer's trial class.
    trial: bool
    # Whether the team marked that the customer did not come. The same as `attendance: no_show`.
    no_show: bool
    # Whether the customer came. `no_show`: the team marked them absent. `attended`: the class started and nobody marked them absent. Wonkka keeps only who was absent from a class, so `attended` is what every started class reads until someone is marked `no_show`: it does not mean anyone checked them in. Null while the class has not started, and for a place that is waiting or cancelled.
    attendance: Literal["attended", "no_show"] | None
    # Since when they wait in line, which is their place in it. Null for a seat taken right away.
    waitlisted_at: str | None
    # Until when the seat that freed up is kept for them, while they are `waitlisted` and were offered it. Null when no offer is open.
    offer_expires_at: str | None
    # Why the team cancelled it, in their words. Null when it is not cancelled, and when the customer gave it up or it ended by itself.
    cancellation_reason: str | None
    # The membership that pays for the seat, when the customer's plan covers it.
    membership_id: str | None
    total: Money
    # What the business collected and still keeps, online or by hand: everything collected less `refunded`.
    paid: Money
    # What was given back to the customer, of what they had paid.
    refunded: Money
    # What is still owed: `total` less everything collected, which is `paid` plus `refunded`, and never below 0. A refund does not reopen the debt: paid in full and then refunded in full, it reads `paid` 0, `refunded` the total and `balance` 0.
    balance: Money
    # A moment in UTC, in ISO 8601.
    created_at: str
    # A moment in UTC, in ISO 8601.
    updated_at: str
    canceled_at: str | None


class EnrollmentClassSession(TypedDict):
    """The class the seat is in."""

    id: str
    service: EnrollmentClassSessionService
    # A moment in UTC, in ISO 8601.
    starts_at: str
    # A moment in UTC, in ISO 8601.
    ends_at: str


class EnrollmentClassSessionService(TypedDict):
    id: str
    name: str


class EnrollmentCustomer(TypedDict):
    id: str
    external_id: str | None
    name: str | None
    phone: str | None


class EnrollmentAttendance(TypedDict):
    # `no_show`: they did not come, which gives the seat back. `attended` and `clear` do the same thing: both take that mark off. Wonkka keeps only who was absent from a class, so there is no separate "came" mark to set or to clear, and the enrollment's `attendance` reads `attended` afterwards.
    attendance: Literal["attended", "no_show", "clear"]


class _EnrollmentCancelRequired(TypedDict):
    # Why it is cancelled. The customer reads it.
    reason: str


class EnrollmentCancel(_EnrollmentCancelRequired, total=False):
    # Whether the customer is told on WhatsApp. Left out, they are.
    notify_customer: bool
    # For a member's class from their fixed days: `true` leaves it to make up another day, `false` does not. Left out, the plan's rules decide.
    makeup: bool


class _EnrollmentCreateRequired(TypedDict):
    # Who takes the seat: the customer's `id`, or `ext:` followed by your `external_id`. Create the customer first with `PUT /customers/{id}`.
    customer_id: str
    # The class, from `GET /classes`.
    class_session_id: str


class EnrollmentCreate(_EnrollmentCreateRequired, total=False):
    # `single` is one class at the class's price that day. `trial` is the customer's trial class, at the trial price, where the class offers one and they have not taken theirs. `makeup` seats a member in place of a class of their fixed schedule they skipped (`makeup_of_class_session_id`), covered by their plan. `membership` seats a member with their plan in a class outside their fixed schedule: it takes one use of the benefit that covers the class, of that class's week or of the period, and charges nothing. Left out, `single`.
    kind: Literal["single", "trial", "makeup", "membership"]
    # With `kind: makeup`, the class the member skipped and makes up here: a `class_session_id` of their membership's `makeups`.
    makeup_of_class_session_id: str
    # With `kind: membership`, the membership whose plan pays for the seat. Left out, the customer's membership that covers the class.
    membership_id: str
    # What to do when the class is full: `true` puts the customer in line (`status: waitlisted`), and Wonkka offers them the seat on WhatsApp when one frees up. Left out, a full class answers `enrollment.rejected`. With `kind: membership` the plan has to cover the class now, and its use is taken, checked again, when they take the seat they are offered. A trial class and a make-up never wait in line.
    waitlist: bool


class EnrollmentList(TypedDict):
    object: Literal["list"]
    data: List[Enrollment]
    # Send it as `cursor` to read the next page. Null on the last page.
    next_cursor: str | None


class EnrollmentMove(TypedDict):
    # The class they come to instead: another session of the same class, from `GET /classes`.
    class_session_id: str


class _EnrollmentPaymentRequired(TypedDict):
    # How the customer paid.
    method: Literal["cash", "bank_transfer", "card", "other"]


class EnrollmentPayment(_EnrollmentPaymentRequired, total=False):
    # What was collected. Left out, it is everything the enrollment still owes.
    amount: EnrollmentPaymentAmount
    # Your id for the payment. Sending the same one again records nothing new, so a retry is safe.
    external_id: str
    note: str
    # Whether the customer gets the receipt on WhatsApp. Left out, the business's own rule decides.
    notify_customer: bool


class EnrollmentPaymentAmount(TypedDict):
    """What was collected. Left out, it is everything the enrollment still owes."""

    amount: int
    currency: str


class _ErrorRequired(TypedDict):
    # A stable identifier for the error. Branch on this, never on `message`.
    code: Literal["auth.missing_key", "auth.invalid_key", "auth.revoked_key", "auth.expired_key", "auth.invalid_token", "auth.insufficient_scope", "location.required", "location.not_found", "location.forbidden", "product.not_found", "product.cannot_delete", "product.stock_not_counted", "product.stock_out_of_range", "product_option.rejected", "advanced_catalog.required", "discount_code.rejected", "order.undo_expired", "order.cannot_reschedule", "order.cannot_delay", "order.not_found", "booking.rejected", "booking.cannot_cancel", "booking.cannot_reschedule", "booking.cannot_extend", "booking.attendance_rejected", "professional.not_found", "block.not_found", "block.rejected", "assistant_knowledge.rejected", "hours_change.not_found", "dining.not_enabled", "table_bill.not_found", "table_bill.closed", "table_bill.rejected", "table_bill.order_rejected", "table_bill.payment_rejected", "table_bill.cannot_close", "table_reservation.not_found", "table_reservation.rejected", "table_reservation.cannot_cancel", "hours_change.rejected", "bookings.not_enabled", "service.not_found", "class.not_found", "enrollment.not_found", "gift_card.not_found", "gift_card.rejected", "membership.not_found", "enrollment.rejected", "enrollment.cannot_cancel", "classes.not_enabled", "membership.rejected", "membership.cannot_cancel", "work_orders.not_enabled", "work_order.not_found", "work_order.rejected", "work_order.stale", "work_order.payment_rejected", "work_order_item.not_found", "work_order_stage.not_found", "asset.not_found", "asset.rejected", "memberships.not_enabled", "membership.cannot_pause", "membership.cannot_resume", "membership.cannot_renew", "membership.schedule_rejected", "membership.benefit_rejected", "class.cannot_cancel", "enrollment.cannot_move", "enrollment.attendance_rejected", "records.not_enabled", "record_type.not_found", "record_request.not_found", "record_request.rejected", "access.not_enabled", "access_check.not_found", "check_in.rejected", "booking.not_found", "order.cannot_move", "order.changed", "order.rejected", "order.cannot_change", "order.payment_rejected", "payments.not_enabled", "api_key.owner_missing", "webhook.invalid_url", "webhook_endpoint.not_found", "webhook_endpoint.limit_reached", "webhook_endpoint.disabled", "webhook_delivery.not_found", "webhook_delivery.already_delivered", "webhook_delivery.in_progress", "quote.not_found", "payment.not_found", "payment.rejected", "booking.payment_rejected", "enrollment.payment_rejected", "live_charge.not_found", "live_charge.rejected", "refund.not_found", "refund.rejected", "dispute.not_found", "membership.coupon_rejected", "invoice.not_found", "customer.not_found", "customer.phone_taken", "customer.document_taken", "customer.identity_conflict", "conversation.not_found", "conversations.not_available", "conversation.window_closed", "conversation.held_by_other", "conversation.send_failed", "conversation.rejected", "commerce.not_enabled", "counter.not_enabled", "cash_shift.not_found", "option_answer.not_found", "request.invalid", "request.invalid_json", "request.unsupported_media_type", "request.too_large", "request.invalid_cursor", "request.not_found", "request.method_not_allowed", "idempotency.invalid_key", "idempotency.key_reused", "idempotency.in_progress", "rate_limit.exceeded", "server.error"]
    # What went wrong and how to fix it, for a developer.
    message: str
    # Send this to support to have the request traced.
    request_id: str


class Error(_ErrorRequired, total=False):
    """Why a request failed."""

    # Each problem with the request, for `request.invalid`.
    issues: List[ErrorIssuesItem]


class ErrorIssuesItem(TypedDict):
    # The parameter or field that is wrong.
    path: str
    message: str


class Event(TypedDict):
    """Something that changed in the workspace."""

    id: str
    object: Literal["event"]
    type: Literal["order.created", "order.updated", "order.overdue", "order_intake.updated", "product.created", "product.updated", "product.deleted", "product.stock_changed", "table_bill.opened", "table_bill.updated", "table_bill.closed", "table_reservation.created", "table_reservation.updated", "booking.created", "booking.updated", "class_session.created", "class_session.updated", "enrollment.created", "enrollment.updated", "enrollment.waitlist_offered", "membership.created", "membership.updated", "membership.payment_due", "membership.payment_paid", "membership.expired", "membership.plan_change_requested", "membership.renewal_requested", "check_in.created", "work_order.created", "work_order.updated", "asset.created", "asset.updated", "service.created", "service.updated", "professional.created", "professional.updated", "block.created", "block.deleted", "customer.created", "customer.updated", "record.completed", "conversation.handoff_requested", "conversation.resolved", "message.received", "survey.responded", "payment.created", "payment.paid", "payment.failed", "payment.expired", "payment.canceled", "payment.refunded", "payment.review_required", "payment.disputed", "invoice.issued", "credit_note.issued"]
    # A moment in UTC, in ISO 8601.
    created_at: str
    # What the event is about as it is now, told apart by its `object`: an order, a location's order settings, a product, a booking, a service, a professional, a block, a class session, an enrollment, a membership, a check-in, a customer, a customer record, a conversation, a message, a survey response, a payment, an invoice, a work order, an asset, a table bill or a table reservation (a credit note is an invoice with `kind: credit_note`). Null when it no longer exists, except a removed block, which is sent as it was, and a deleted product, which is sent as its `id` with `deleted: true`.
    data: Order | OrderSettings | Product | ProductDeleted | Booking | Service | Professional | Block | ClassSession | Enrollment | Membership | CheckIn | Customer | CustomerRecord | Conversation | Message | SurveyResponse | Payment | Invoice | WorkOrder | Asset | TableBill | TableReservation | None


class EventList(TypedDict):
    object: Literal["list"]
    data: List[Event]
    # Send it as `cursor` to read the next page. Null on the last page.
    next_cursor: str | None


class GiftCard(TypedDict):
    id: str
    object: Literal["gift_card"]
    location_id: str
    # What the holder types or shows when paying: send it as `discount_code` when quoting or creating an order, a booking or an enrollment. It pays up to its balance on top of the promotions, and what it does not use stays on it.
    code: str
    # `pending` waits for its payment and works once it is paid; `used` has no balance left; `expired` passed `expires_at`; `canceled` was taken back by the business.
    state: Literal["pending", "active", "used", "expired", "canceled"]
    # What it was sold for.
    value: Money
    # What is left to spend.
    balance: Money
    recipient_name: str | None
    message: str | None
    # Who bought it. Null when that customer was deleted.
    buyer: GiftCardBuyer | None
    # The sale, as payments name it.
    operation_reference: str | None
    # The card's page: its value, balance, code and QR, for whoever holds it.
    url: str
    expires_at: str | None
    activated_at: str | None
    # A moment in UTC, in ISO 8601.
    created_at: str


class GiftCardBuyer(TypedDict):
    id: str
    external_id: str | None
    name: str | None
    phone: str | None


class _GiftCardCreateRequired(TypedDict):
    # Who buys it, who pays and who gets it on WhatsApp once paid: the customer's `id`, or `ext:` followed by your `external_id`.
    customer_id: str
    # What it is worth, in the currency's minor unit.
    amount: int
    # How it is paid. A way your system already collected (`cash`, `bank_transfer`, `card`, `other`) is written down as paid and the card works at once; with `online` or `online_transfer` Wonkka sends the customer the link and the card works once it is paid.
    payment_method: Literal["cash", "bank_transfer", "card", "other", "online", "online_transfer"]


class GiftCardCreate(_GiftCardCreateRequired, total=False):
    recipient_name: str
    # Shown on the card's page.
    message: str
    # Months it lasts, counted from its payment. Left out, it never expires.
    validity_months: int


class GiftCardList(TypedDict):
    object: Literal["list"]
    data: List[GiftCard]
    # Send it as `cursor` to read the next page. Null on the last page.
    next_cursor: str | None


class HoursChange(TypedDict):
    """A week of hours the location, or one professional, keeps from one date until another, or for good, in place of the usual week (summer hours). On a date two of the same owner cover, the one that starts last holds. On the dates of one of the location's, professionals and units work only what it leaves open of their own hours."""

    id: str
    object: Literal["hours_change"]
    location_id: str
    # Whose hours it changes: the location's or one professional's.
    scope: Literal["location", "professional"]
    professional: HoursChangeProfessional | None
    # The first day it holds, as `YYYY-MM-DD` in the location's time zone.
    starts_on: str
    ends_on: str | None
    name: str | None
    # The week it keeps on those days, in place of the usual one. A day of the week with no stretch is closed.
    hours: List[HoursChangeHoursItem]
    # A moment in UTC, in ISO 8601.
    created_at: str
    # A moment in UTC, in ISO 8601.
    updated_at: str


class HoursChangeProfessional(TypedDict):
    id: str
    name: str


class HoursChangeHoursItem(TypedDict):
    # The day of the week, from 0 (Sunday) to 6 (Saturday).
    day_of_week: int
    # When it opens, as `HH:MM` in the location's time zone.
    start_time: str
    # When it closes, as `HH:MM` in the location's time zone.
    end_time: str


class _HoursChangeCreateRequired(TypedDict):
    # The first day it holds, as `YYYY-MM-DD`: today or later, in the location's time zone.
    starts_on: str
    # The week it keeps on those days: at least one stretch, none overlapping another of its day. A day left out is closed.
    hours: List[HoursChangeCreateHoursItem]


class HoursChangeCreate(_HoursChangeCreateRequired, total=False):
    # This professional's hours, kept inside the location's usual week. Left out, the location's.
    professional_id: str
    ends_on: str | None
    # A name for the team.
    name: str


class HoursChangeCreateHoursItem(TypedDict):
    # The day of the week, from 0 (Sunday) to 6 (Saturday).
    day_of_week: int
    # When it opens, as `HH:MM` in the location's time zone.
    start_time: str
    # When it closes, as `HH:MM` in the location's time zone.
    end_time: str


class HoursChangeDeleted(TypedDict):
    id: str
    object: Literal["hours_change"]
    deleted: Literal[True]


class HoursChangeList(TypedDict):
    object: Literal["list"]
    data: List[HoursChange]
    # Send it as `cursor` to read the next page. Null on the last page.
    next_cursor: str | None


class Invoice(TypedDict):
    """An electronic invoice or credit note the business issued for a payment."""

    id: str
    object: Literal["invoice"]
    location_id: str
    # An `invoice` for a payment, or a `credit_note` that takes back an invoice or part of it.
    kind: Literal["invoice", "credit_note"]
    # The voucher's letter, as the tax agency classes it.
    letter: str | None
    # The sales point and the number, as the voucher prints.
    number: str | None
    # The authorization code the tax agency gave it.
    cae: str | None
    # The day the authorization code expires.
    cae_expires_on: str | None
    # The day the voucher is dated.
    issued_on: str | None
    amount: Money
    # The payment it invoices.
    payment_id: str | None
    customer_id: str | None
    # For a credit note, the invoice it takes back.
    credits_invoice_id: str | None
    # Whether it was issued in the tax agency's test environment, with no fiscal value.
    test: bool
    # The voucher's public page, as the customer opens it.
    url: str
    # The voucher as a PDF. Anyone with the link can open it.
    pdf_url: str
    # When the tax agency authorized it.
    issued_at: str


class InvoiceList(TypedDict):
    object: Literal["list"]
    data: List[Invoice]
    # Send it as `cursor` to read the next page. Null on the last page.
    next_cursor: str | None


class LiveCharge(TypedDict):
    """Money the team asks for in front of the buyer, which a provider collects while they wait: a QR, a CVU or a card link."""

    # The charge's payment: the same `id` reads it in `GET /payments/{id}`.
    id: str
    object: Literal["live_charge"]
    location_id: str
    # `waiting` for the buyer to pay; `confirming`: the provider took the money and is confirming it; `paid`; `failed`, `expired` and `canceled` collected nothing; `review` waits for the team (a second payment, an answer that was lost).
    status: Literal["waiting", "confirming", "paid", "failed", "expired", "canceled", "review"]
    way: Literal["qr", "cvu", "card"]
    amount: Money
    # What it charges for.
    pays: LiveChargePays | None
    # When the provider stops offering it. Null where it has no window.
    expires_at: str | None
    # What the buyer pays with. Only the answer that starts the charge carries it (and its replay with the same `Idempotency-Key`): keep it to show it. Null when reading the charge again.
    instrument: LiveChargeInstrument | None


class LiveChargePays(TypedDict):
    type: Literal["order", "booking", "enrollment", "membership", "work_order", "table_reservation"]
    id: str


class LiveChargeInstrument(TypedDict):
    # `qr`: show `qr_payload` as a QR; `link`: a page to open, or to show as a QR; `cvu`: the business's CVU at Cresium.
    kind: Literal["qr", "link", "cvu"]
    # What the QR encodes, for `qr`.
    qr_payload: str | None
    # The page, for `link`.
    url: str | None
    # The CVU, for `cvu`.
    account: str | None
    # The CVU's alias.
    alias: str | None
    # Who the account belongs to: the business.
    holder: str | None


class _LiveChargeCreateRequired(TypedDict):
    # How the buyer pays: `qr`, a Mercado Pago QR for the exact amount, which any wallet scans; `cvu`, a transfer to the business's CVU at Cresium; `card`, a Mercado Pago checkout the buyer opens. Only the ways the location has connected are taken.
    way: Literal["qr", "cvu", "card"]


class LiveChargeCreate(_LiveChargeCreateRequired, total=False):
    # The order: its `id`, or `ext:` followed by your `external_id` to ask payment for.
    order_id: str
    # The booking: its `id`, or `ext:` followed by your `external_id` to ask payment for.
    booking_id: str
    # The enrollment, by its `id` to ask payment for.
    enrollment_id: str
    # The work order, by its `id` to ask payment for.
    work_order_id: str
    # The membership whose waiting fee to charge, by its `id`.
    membership_id: str
    # What to charge now, when it is a part of what is owed. Left out, everything it still owes.
    amount: LiveChargeCreateAmount


class LiveChargeCreateAmount(TypedDict):
    """What to charge now, when it is a part of what is owed. Left out, everything it still owes."""

    amount: int
    currency: str


class Location(TypedDict):
    """A place the business sells or works from."""

    id: str
    object: Literal["location"]
    name: str
    address: str | None
    # IANA time zone of the location.
    timezone: str
    # Where the location is on the map. Null when the business did not pick its address from the map.
    coordinates: LocationCoordinates | None
    # The ways a customer can pay ahead here, as a write takes them in `payment_method`. `online` is a Mercado Pago checkout, `online_transfer` a bank transfer Wonkka confirms by itself, `bank_transfer` a transfer the team confirms, and `cash` an order paid when it is picked up or delivered. Empty when nothing is paid ahead.
    payment_methods: List[Literal["online", "online_transfer", "bank_transfer", "cash"]]
    # How long a customer has to pay ahead for a booking, a class or an order before what was held for them is freed. Null when the location does not collect payments.
    payment_window_minutes: int | None
    # What the location has switched on that the owner's plan includes. An endpoint of a module that is off here answers with its `*.not_enabled` error.
    modules: List[Literal["reservations", "rentals", "classes", "memberships", "access", "commerce", "counter", "dining", "work_orders", "records", "payments", "staff", "resources", "analytics", "advanced_catalog", "satisfaction_surveys", "automatic_printing", "electronic_invoicing"]]
    # A moment in UTC, in ISO 8601.
    created_at: str


class LocationCoordinates(TypedDict):
    latitude: float
    longitude: float


class LocationList(TypedDict):
    object: Literal["list"]
    data: List[Location]
    # Send it as `cursor` to read the next page. Null on the last page.
    next_cursor: str | None


class LoyaltyProgram(TypedDict):
    id: str
    object: Literal["loyalty_program"]
    location_id: str
    name: str
    # `paused` keeps the rewards already earned but counts no new visits. Archived cards are not listed.
    status: Literal["active", "paused"]
    # Visits that fill the card and earn its reward.
    stamps_required: int
    # What a full card gives, as a personal code.
    reward: LoyaltyProgramReward
    customers_with_stamps: int
    # Rewards earned and not used yet.
    rewards_available: int
    rewards_redeemed: int


class LoyaltyProgramReward(TypedDict):
    """What a full card gives, as a personal code."""

    # `free_item` gives `units` of what it covers free; `percentage` and `fixed` take a share or an amount off.
    type: Literal["free_item", "percentage", "fixed"]
    units: int | None
    percent: float | None
    amount: Money | None


class LoyaltyProgramList(TypedDict):
    object: Literal["list"]
    data: List[LoyaltyProgram]
    # Send it as `cursor` to read the next page. Null on the last page.
    next_cursor: str | None


class Membership(TypedDict):
    """A customer's membership: the plan they pay and how it stands."""

    id: str
    object: Literal["membership"]
    location_id: str
    # `active` has its fee paid or, once `current_period_end` passed, is still inside the plan's days to pay (`standing` reads `owing`); `past_due` owes a fee: its days to pay ran out, or the member joined with a first fee still to pay online; `paused` is on hold; `canceled` and `expired` ended. Only an `active` membership whose paid period has not ended opens the door: the days to pay are for paying, and let nobody in.
    status: Literal["active", "past_due", "paused", "canceled", "expired"]
    customer: MembershipCustomer
    # The plan the member is on. Null when it was deleted.
    plan: MembershipPlan | None
    # `pack` is a pack bought once: it never renews, is not paused and ends when it expires or its benefits run out. A customer may hold several.
    type: Literal["recurring", "pack"]
    # What the member pays each period.
    price: Money
    # How often the plan is paid: every `count` `unit`s.
    interval: MembershipInterval
    # A moment in UTC, in ISO 8601.
    current_period_start: str
    # Until when what was paid lasts.
    current_period_end: str
    # Where the member stands with their fee, as the panel shows it. `current`: paid, more than a week left. `expiring`: paid, ends within a week. `owing`: the period ended and its fee can still be paid on time. `expired`: past the days to pay. `pending`: joined with a first fee still to pay online. `inactive`: paused or ended.
    standing: Literal["current", "expiring", "owing", "expired", "pending", "inactive"]
    # The end of the last day the next fee can be paid on time: `current_period_end` plus the plan's days to pay.
    pay_until: str
    # The fee the member owes right now, without the late fee: a fee waiting to be paid, or the period after the one that ended. Zero when nothing is owed.
    amount_due: Money
    # What paying `amount_due` today adds for being late, by the plan's `late_fees`. Zero when it is on time.
    late_fee: Money
    # Where the customer pays the fee online, while a payment link is open. Null otherwise.
    payment_url: str | None
    # The day of the month the plan is paid on. Null when the member pays on the day they joined.
    billing_day: int | None
    # The member's latest check-in at the location. Null when they never came in.
    last_visit_at: str | None
    # The member's automatic debit, when the business's Mercado Pago charges them every period. Null when they pay each fee from a reminder or by hand. A fee registered another way (`POST /memberships/{id}/renew`, or the team at the desk) ends the automatic debit too.
    automatic_debit: MembershipAutomaticDebit | None
    # The class days and times the member keeps every week. Each paid period seats them in those classes, covered by the plan.
    fixed_slots: List[MembershipFixedSlotsItem]
    # Classes of their fixed schedule the member missed and can still make up: the ones they skipped, and the ones the business closed or cancelled.
    makeups: List[MembershipMakeupsItem]
    # What the plan gives the member right now and how much of it was used: one entry per benefit, for the period or the week that is running.
    benefits: List[MembershipBenefitsItem]
    # Since when it is on hold. While the status is still `active`, a pause booked for that moment: the end of the paid period, on a plan that pauses that way. Null when there is no pause.
    paused_at: str | None
    # Why it was paused, in the words of whoever paused it. Null when none was given, and when there is no pause.
    pause_reason: str | None
    # The day the member plans to be back, as `YYYY-MM-DD` in the location's time zone: Wonkka resumes the membership that day. When that day finds no paid time left to come back to, the membership stays paused and this goes back to null: renew it instead. Null when the pause has no end set.
    resumes_on: str | None
    canceled_at: str | None
    # A moment in UTC, in ISO 8601.
    created_at: str
    # A moment in UTC, in ISO 8601.
    updated_at: str


class MembershipCustomer(TypedDict):
    id: str
    external_id: str | None
    name: str | None
    phone: str | None


class MembershipPlan(TypedDict):
    """A plan the business sells, and what it includes."""

    id: str
    object: Literal["membership_plan"]
    location_id: str
    name: str
    # Other names customers use for it; the WhatsApp assistant understands them and its search finds it by them. Up to 8, 40 characters each.
    alternate_names: List[str]
    description: str | None
    price: Money
    # How often the plan is paid: every `count` `unit`s.
    interval: MembershipPlanInterval
    # `recurring` renews every `interval`; `pack` is bought once, never renews and ends when `validity_days` pass or its benefits are used up. A customer may hold several packs.
    type: Literal["recurring", "pack"]
    # Days a pack lasts from the day it is bought. Null for a pack with no expiry and for a recurring plan.
    validity_days: int | None
    # Whether the business still offers it to new members.
    active: bool
    # Days a member has to pay after their period ends, before the membership turns `past_due`. They do not extend access: the door refuses from the moment the period ends.
    payment_grace_days: int
    # The day of the month every member pays on. Null when each one pays on the day they joined.
    billing_day: int | None
    # What a fee paid late adds, by days late. A later step replaces the one before it. Empty when the plan charges nothing for it.
    late_fees: List[MembershipPlanLateFeesItem]
    # Whether joining needs the customer's document: send `document` when creating the membership if their profile has none.
    requires_document: bool
    # The plan's rules for making up a class of a member's fixed schedule. Null when it leaves none.
    makeups: MembershipPlanMakeups | None
    # Prices the business already scheduled for the plan, soonest first. Empty when none is.
    scheduled_prices: List[MembershipPlanScheduledPricesItem]
    benefits: List[MembershipPlanBenefitsItem]


class MembershipInterval(TypedDict):
    """How often the plan is paid: every `count` `unit`s."""

    unit: Literal["day", "week", "month", "year"]
    count: int


class MembershipAutomaticDebit(TypedDict):
    # `active`: Mercado Pago charges every period by itself. `retrying`: the period's charge was refused and Mercado Pago tries again. `failed`: it ran out of tries, so that period went out as a payment link; the next one is charged as usual.
    status: Literal["active", "retrying", "failed"]
    # When Mercado Pago charges next.
    next_charge_at: str | None


class MembershipFixedSlotsItem(TypedDict):
    # The weekly schedule, from `GET /class-schedules`.
    schedule_id: str
    # From 0 (Sunday) to 6 (Saturday).
    weekday: int
    start_time: str
    service: MembershipFixedSlotsItemService


class MembershipFixedSlotsItemService(TypedDict):
    id: str
    name: str


class MembershipMakeupsItem(TypedDict):
    # The class they missed: one they skipped, or one the business closed or cancelled. Send it as `makeup_of_class_session_id` when enrolling them in another.
    class_session_id: str
    service: MembershipMakeupsItemService
    # A moment in UTC, in ISO 8601.
    starts_at: str
    # They have to take another class before then.
    makeup_until: str


class MembershipMakeupsItemService(TypedDict):
    name: str


class MembershipBenefitsItem(TypedDict):
    name: str
    kind: Literal["service", "access"]
    service_id: str | None
    # Uses given for the stretch. Null is unlimited.
    granted: int | None
    used: int
    # A moment in UTC, in ISO 8601.
    starts_at: str
    # A moment in UTC, in ISO 8601.
    ends_at: str


class _MembershipBenefitAdjustRequired(TypedDict):
    # Which benefit of the plan: one that covers a `service`, or its visits (`access`).
    kind: Literal["service", "access"]
    # How many uses the member had in the week or period that is running, what Wonkka booked included. It cannot go under what Wonkka booked nor over what the plan gives.
    used: int


class MembershipBenefitAdjust(_MembershipBenefitAdjustRequired, total=False):
    # With `service`, the service the benefit covers.
    service_id: str


class MembershipCancel(TypedDict, total=False):
    # Why it ends. Kept with the cancellation; the team reads it.
    reason: str


class MembershipCoupon(TypedDict):
    """A coupon the business created for its members' renewal fees. Not an order's discount code."""

    id: str
    object: Literal["membership_coupon"]
    code: str
    name: str
    description: str | None
    discount: MembershipCouponDiscount
    # How many charges it discounts. Null for every one.
    cycles: int | None
    # The last day it can be used, as `YYYY-MM-DD`.
    expires_on: str | None
    max_uses: int | None
    uses: int
    status: Literal["active", "expired", "used_up", "archived"]
    created_at: str | None


class MembershipCouponDiscount(TypedDict):
    kind: Literal["percentage", "fixed_amount"]
    # For `percentage`.
    percentage: float | None
    # For `fixed_amount`, in the business's currency. Null when it has no amount in it.
    amount_off: Money | None


class MembershipCouponList(TypedDict):
    object: Literal["list"]
    data: List[MembershipCoupon]
    # Send it as `cursor` to read the next page. Null on the last page.
    next_cursor: str | None


class MembershipCouponPreview(TypedDict):
    """What a coupon would do to a member's coming charges."""

    object: Literal["membership_coupon_preview"]
    code: str
    name: str
    discount: MembershipCouponPreviewDiscount
    cycles: int | None
    # Each charge before the coupon.
    fee: Money
    # Each charge with it.
    discounted_fee: Money
    # The first charge it would discount.
    starts_at: str | None
    # The last one. Null when it lasts forever.
    ends_at: str | None


class MembershipCouponPreviewDiscount(TypedDict):
    kind: Literal["percentage", "fixed_amount"]
    # For `percentage`.
    percentage: float | None
    # For `fixed_amount`, in the business's currency. Null when it has no amount in it.
    amount_off: Money | None


class MembershipCouponPreviewRequest(TypedDict):
    # The coupon's code, as the business created it in Cobros. Case and spaces do not matter.
    code: str


class MembershipCouponSet(TypedDict):
    # The coupon's code, as the business created it in Cobros. Null takes the coupon off.
    code: str | None


class MembershipCouponState(TypedDict):
    """The coupon on a membership."""

    object: Literal["membership_coupon_state"]
    membership_id: str
    # Whether the membership can take a coupon: one that ended cannot.
    available: bool
    # The fee before the coupon.
    fee: Money | None
    # When the next fee is due: the first a new coupon discounts.
    next_charge_at: str | None
    # The last fee the coupon discounts. Null while it lasts forever, and without a coupon.
    ends_at: str | None
    # The coupon on it. Null when it has none.
    coupon: MembershipCouponStateCoupon | None


class MembershipCouponStateCoupon(TypedDict):
    code: str
    kind: Literal["percentage", "fixed_amount"]
    # For `percentage`.
    percentage: float | None
    # For `fixed_amount`, in the business's currency. Null when it has no amount in it.
    amount_off: Money | None
    cycles_total: int | None
    cycles_remaining: int | None


class _MembershipCreateRequired(TypedDict):
    # Who becomes a member: the customer's `id`, or `ext:` followed by your `external_id`. Create the customer first with `PUT /customers/{id}`.
    customer_id: str
    # The plan, from `GET /membership-plans`.
    plan_id: str
    # How the first period is paid. `cash`, `bank_transfer`, `card` and `other`: your system already collected it, and Wonkka writes the payment down and starts the membership as `active`. `online`: Wonkka sends the customer a payment link on WhatsApp, and the membership is `past_due` until they pay. `online_transfer` does the same with a transfer to the business's account at Cresium, which Wonkka confirms by itself. Where the location collects online with Mercado Pago and the plan renews by months or years, paying that first fee also starts the automatic debit: Mercado Pago charges each following period by itself.
    payment_method: Literal["cash", "bank_transfer", "card", "other", "online", "online_transfer"]


class MembershipCreate(_MembershipCreateRequired, total=False):
    # The first day of the period paid, as `YYYY-MM-DD` in the location's time zone. Left out, today. The period lasts one interval of the plan, or runs to the plan's billing day when it has one.
    starts_on: str
    # The customer's document number, for a plan that asks for one (`requires_document`). Saved to the customer only when their profile has none.
    document: str
    # For a member who already pays the business, brought over from another system: the last day they paid for, as `YYYY-MM-DD` in the location's time zone. The membership starts `active` through that day, no payment is written down and the customer gets no message; renewals run from there. Not with `payment_method: online` or `online_transfer`, and `starts_on` is not read.
    current_period_end: str
    # The class days and times the member keeps, saved with the fee so they are seated at once. A time that filled up meanwhile leaves the schedule unsaved and the membership in: read `fixed_slots` and set it again with `PUT /memberships/{id}/schedule`.
    schedule: List[MembershipCreateScheduleItem]


class MembershipCreateScheduleItem(TypedDict):
    # The weekly schedule, from `GET /class-schedules`.
    schedule_id: str
    # One of the schedule's days, from 0 (Sunday) to 6 (Saturday).
    weekday: int


class MembershipList(TypedDict):
    object: Literal["list"]
    data: List[Membership]
    # Send it as `cursor` to read the next page. Null on the last page.
    next_cursor: str | None


class MembershipPause(TypedDict, total=False):
    # Why it is paused. Kept with the pause; the team reads it.
    reason: str
    # The day the member plans to be back, as `YYYY-MM-DD` in the location's time zone, after today. Wonkka resumes the membership that day. Left out, it stays paused until it is resumed.
    resumes_on: str


class MembershipPlanInterval(TypedDict):
    """How often the plan is paid: every `count` `unit`s."""

    unit: Literal["day", "week", "month", "year"]
    count: int


class MembershipPlanLateFeesItem(TypedDict):
    # From this many days after the last day to pay.
    from_days_late: int
    kind: Literal["percent", "amount"]
    # With `percent`, the share of the fee added.
    percent: int | None
    # With `amount`, what is added.
    amount: Money | None


class MembershipPlanMakeups(TypedDict):
    # How long before a class the member has to say so.
    notice_hours: int
    # Days from the class they have to take another.
    valid_days: int
    # How many a period leaves. Null is no limit.
    per_period: int | None


class MembershipPlanScheduledPricesItem(TypedDict):
    effective_on: str
    price: Money


class MembershipPlanBenefitsItem(TypedDict):
    name: str
    # `service` covers a class, an appointment, a rental or a product; `access` covers visits to the place.
    kind: Literal["service", "access"]
    service_id: str | None
    # Other services whose uses draw on the same quantity: the quantity is for all of them together. Empty when it is `service_id`'s alone.
    shared_service_ids: List[str]
    # How many uses it gives. Null is unlimited.
    quantity: int | None
    # Whether the quantity is for each period paid or for each calendar week.
    per: Literal["period", "week"]


class MembershipPlanList(TypedDict):
    object: Literal["list"]
    data: List[MembershipPlan]
    # Send it as `cursor` to read the next page. Null on the last page.
    next_cursor: str | None


class _MembershipRenewRequired(TypedDict):
    # How the fee is paid. `cash`, `bank_transfer`, `card` and `other`: your system already collected it, and Wonkka writes the payment down and extends the membership. `online`: Wonkka sends the customer a payment link on WhatsApp, and the period is extended when they pay. `online_transfer` does the same with a transfer to the business's account at Cresium, which Wonkka confirms by itself. A membership on automatic debit is charged by Mercado Pago each period: renewing it here ends that debit, and an `online` fee paid on Mercado Pago starts a new one.
    payment_method: Literal["cash", "bank_transfer", "card", "other", "online", "online_transfer"]


class MembershipRenew(_MembershipRenewRequired, total=False):
    # Whether this fee is let off the plan's late fee. Left out, a fee paid late adds it.
    waive_late_fee: bool


class MembershipSchedule(TypedDict):
    # Every day and time the member keeps after this request. Empty drops them all.
    slots: List[MembershipScheduleSlotsItem]


class MembershipScheduleSlotsItem(TypedDict):
    # The weekly schedule, from `GET /class-schedules`.
    schedule_id: str
    # One of the schedule's days, from 0 (Sunday) to 6 (Saturday).
    weekday: int


class Message(TypedDict):
    """One WhatsApp message of a conversation."""

    id: str
    object: Literal["message"]
    conversation_id: str
    # `inbound` came from the customer, `outbound` went to them.
    direction: Literal["inbound", "outbound"]
    # Who wrote it.
    sender: Literal["customer", "assistant", "team"]
    # The person of the team who wrote it, when one did from the panel.
    author: str | None
    # WhatsApp's kind of message: `text`, `image`, `audio`, `video`, `document`, `interactive`, `template`, `reaction` and others.
    type: str
    # What it says, as the panel shows it: the text, a media file's caption, a reaction's emoji. Empty for media sent alone.
    text: str
    # The file it carries. Null for a text.
    media: MessageMedia | None
    # How far it got, as WhatsApp reports it: `received` for an inbound one; `accepted`, `sent`, `delivered`, `read` or `failed` for an outbound one.
    status: str | None
    # A moment in UTC, in ISO 8601.
    created_at: str


class MessageMedia(TypedDict):
    kind: Literal["audio", "document", "image", "video"]
    mime_type: str | None
    filename: str | None
    # The link the panel opens the file with. It answers a member of the team signed in to Wonkka, not an API key.
    url: str


class MessageList(TypedDict):
    object: Literal["list"]
    data: List[Message]
    # Send it as `cursor` to read the next page. Null on the last page.
    next_cursor: str | None


class MessageSend(TypedDict):
    # What to tell the customer, as plain text.
    text: str


class Money(TypedDict):
    """An amount of money."""

    # The amount in the currency's minor unit, as an integer: 140000 is 1,400.00.
    amount: int
    # ISO 4217 currency code.
    currency: str


class OptionAnswerAvailability(TypedDict):
    """Whether an answer of a product option can be ordered now."""

    id: str
    object: Literal["option_answer"]
    # The option the answer belongs to.
    option_id: str
    label: str
    available: bool


class OptionAnswerAvailabilityList(TypedDict):
    object: Literal["list"]
    data: List[OptionAnswerAvailability]
    # Send it as `cursor` to read the next page. Null on the last page.
    next_cursor: str | None


class OptionAnswerAvailabilityRequest(TypedDict):
    answers: List[OptionAnswerAvailabilityRequestAnswersItem]


class OptionAnswerAvailabilityRequestAnswersItem(TypedDict):
    # The answer's `id`, as the product's `options` list it.
    id: str
    # `false` marks it sold out: no order takes it, on WhatsApp, in the panel or here, until it is `true` again.
    available: bool


class Order(TypedDict):
    """Products a customer ordered."""

    id: str
    object: Literal["order"]
    # The order's number, as the business and the customer read it.
    reference: str
    # Your own id for it, when your system created it through the API.
    external_id: str | None
    location_id: str
    # `pending_payment` waits for the customer to pay; `confirmed` is an order to prepare; `completed` was delivered; `canceled` and `expired` will not happen.
    status: Literal["pending_payment", "confirmed", "completed", "canceled", "expired"]
    fulfillment: OrderFulfillment
    customer: OrderCustomer | None
    items: List[OrderItemsItem]
    subtotal: Money
    discount: Money
    # The discount code the order was priced with. Null when none was used, or when promotions saved more: they never add up.
    discount_code: str | None
    # The promotions behind `discount`. Empty when a code or nothing applied.
    promotions: List[OrderPromotionsItem]
    delivery_fee: Money
    total: Money
    # What the business collected and still keeps, online or by hand: everything collected less `refunded`.
    paid: Money
    # What was given back to the customer, of what they had paid.
    refunded: Money
    # What is still owed: `total` less everything collected, which is `paid` plus `refunded`, and never below 0. A refund does not reopen the debt: paid in full and then refunded in full, it reads `paid` 0, `refunded` the total and `balance` 0.
    balance: Money
    # How the customer chose to pay. `cash` is paid when the order is picked up or delivered.
    payment_method: Literal["online", "online_transfer", "bank_transfer", "cash"] | None
    notes: str | None
    # Where the order came from: WhatsApp, the panel (`dashboard`), the in-store counter, an import, this API or Wonkka itself.
    source: Literal["whatsapp", "dashboard", "counter", "import", "api", "system"]
    # Where it is eaten, for a `dine_in` order. Null for any other.
    dining: OrderDining | None
    # A moment in UTC, in ISO 8601.
    created_at: str
    # A moment in UTC, in ISO 8601.
    updated_at: str
    confirmed_at: str | None
    # When the business took the order to prepare it.
    accepted_at: str | None
    # When it was ready to be picked up or sent.
    ready_at: str | None
    # When it was handed to the customer.
    delivered_at: str | None
    canceled_at: str | None
    # Why the business cancelled it, as the customer was told. Null for an order that is not cancelled, or that the customer cancelled.
    cancellation_reason: str | None
    completed_at: str | None


class OrderFulfillment(TypedDict):
    # How it reaches the customer; `dine_in` is eaten at a table of the location.
    mode: Literal["pickup", "delivery", "shipping", "dine_in"]
    # Where the order is on its way to the customer.
    status: Literal["pending", "accepted", "preparing", "ready", "delivering", "delivered", "canceled"]
    # When the customer asked for it; null is as soon as possible.
    scheduled_for: str | None
    address: str | None
    # Where it goes on the map, when the customer shared their location on WhatsApp. Null when only an address was written.
    coordinates: OrderFulfillmentCoordinates | None
    # Floor, apartment and what the courier needs to know.
    notes: str | None
    # The window the delivery goes in, for a business that delivers at set times. Null for any other order.
    delivery_window: OrderFulfillmentDeliveryWindow | None


class OrderFulfillmentCoordinates(TypedDict):
    latitude: float
    longitude: float


class OrderFulfillmentDeliveryWindow(TypedDict):
    # The delivery slot it was placed in.
    slot_id: str
    name: str
    # A moment in UTC, in ISO 8601.
    starts_at: str
    # A moment in UTC, in ISO 8601.
    ends_at: str


class OrderCustomer(TypedDict):
    id: str
    external_id: str | None
    name: str | None
    phone: str | None


class OrderItemsItem(TypedDict):
    id: str
    product_id: str | None
    # Your code for the product, as it is now.
    external_id: str | None
    # The item whose answer added this product to the order. Null for a product the customer ordered.
    parent_item_id: str | None
    # The product's name when the order was placed.
    name: str
    quantity: int
    # What a unit costs for the way the order is paid, before any discount.
    list_unit_price: Money
    unit_price: Money
    # What a promotion or the discount code took off the line. `total` already has it taken off.
    discount: Money
    total: Money
    notes: str | None
    # What the line answered to the product's options. A product an answer added is an item of its own.
    answers: List[OrderItemsItemAnswersItem]
    # What a bundle delivers: the products inside it, which carry no price of their own. Empty for any other product.
    components: List[OrderItemsItemComponentsItem]


class OrderItemsItemAnswersItem(TypedDict):
    # The answer of the product's option. Null when the business deleted it since.
    answer_id: str | None
    # What was asked, as it read when the order was placed.
    question: str
    # What was answered, as it read then.
    answer: str
    # How many units of the line took it.
    quantity: int
    # What it added to each unit, already inside `unit_price`.
    surcharge: Money


class OrderItemsItemComponentsItem(TypedDict):
    product_id: str
    external_id: str | None
    name: str
    # Units the whole line delivers of it.
    quantity: int


class OrderPromotionsItem(TypedDict):
    id: str | None
    # As the promotion read when the order was priced.
    name: str
    # What it took off the order.
    amount: Money


class OrderDining(TypedDict):
    # The table it is taken to. Null until they sit down, and on a bill at no table.
    table: OrderDiningTable | None
    # The table bill it is on. Null until they sit down.
    bill_id: str | None
    # The table reservation it was ordered ahead for.
    reservation_id: str | None


class OrderDiningTable(TypedDict):
    id: str
    name: str


class _OrderCancelRequired(TypedDict):
    # Why it was cancelled. The customer is told this reason.
    reason: str


class OrderCancel(_OrderCancelRequired, total=False):
    # Whether the customer is told on WhatsApp. Left out, they are.
    notify_customer: bool


class OrderChange(TypedDict):
    """What a change did to an order and to what it owes."""

    object: Literal["order_change"]
    # `false` when the request left the order as it was: nothing was written and nobody was told.
    changed: bool
    # Whether its lines or its delivery fee were priced again. A new address or new notes alone change no price.
    repriced: bool
    # What the order added up to before the change.
    previous_total: Money
    total: Money
    # What was already collected for the order.
    paid: Money
    # What is still owed after the change. A higher total leaves more owed; nothing is charged by this call.
    outstanding: Money
    # What was collected over the new total. It is not refunded by this call: the team decides and refunds it from the panel.
    overpaid: Money
    # What the change did to the order's payment request. `none`: no request was payable. `unchanged`: one is, and the total did not move. `replaced`: the request for the previous total was called off (its link no longer works) and the order was asked for again for the new total; the customer is sent the new link. `failed`: the previous request was called off and the change was saved, but the new link could not be created, so the order has no payment request: ask for it again or record the payment.
    payment_request: Literal["none", "unchanged", "replaced", "failed"]
    # Where the customer pays the new request, when `payment_request` is `replaced` and it was asked for online. Null otherwise.
    checkout_url: str | None
    # Whether the customer was told of the change on WhatsApp: a message with what the order has now, its total and, when it moved, where it goes. `false` when nothing changed, when `notify_customer` was `false`, when the business turned that message off, when the customer has no WhatsApp the business can write to or asked not to be written to, or when their last message to the business is more than 24 hours old.
    customer_notified: bool
    order: Order


class _OrderCreateRequired(TypedDict):
    # Who orders: the customer's `id`, or `ext:` followed by your `external_id`. Create the customer first with `PUT /customers/{id}`.
    customer_id: str
    items: List[OrderCreateItemsItem]


class OrderCreate(_OrderCreateRequired, total=False):
    # Your own id for the order. Sending the same one again creates nothing new and answers with the order already placed, so a retry is safe. An id another kind of record holds, or a record outside the key's location, is refused with `request.invalid` on `external_id`; so is the same id sent for a different customer by a key without `orders:read`.
    external_id: str
    fulfillment: OrderCreateFulfillment
    # How the customer will pay, among the ways the business takes. Left out, the only way it takes; with several, one is required.
    payment_method: Literal["online", "online_transfer", "bank_transfer", "cash"]
    discount_code: str
    notes: str
    # Whether the customer is told on WhatsApp that the order was received. Left out, they are. An order that has to be paid ahead asks for its payment either way.
    notify_customer: bool
    # For a point of sale the team operates: `true` takes the order as the team would at the counter, even while intake is paused or under the minimum. Left out, `false`: the order is the customer's own, and those two rules refuse it with `order.rejected`. Every other rule (prices, stock, opening hours, what is paid ahead) applies either way.
    override_rules: bool


class _OrderCreateItemsItemRequired(TypedDict):
    # The product's `id`, or `ext:` followed by your `external_id`.
    product_id: str
    quantity: int


class OrderCreateItemsItem(_OrderCreateItemsItemRequired, total=False):
    notes: str
    # The answers to the product's `options`. An option left unanswered takes its default; a required one without a default must be answered.
    answers: List[OrderCreateItemsItemAnswersItem]


class _OrderCreateItemsItemAnswersItemRequired(TypedDict):
    # The `id` of an answer of one of the product's `options`.
    answer_id: str


class OrderCreateItemsItemAnswersItem(_OrderCreateItemsItemAnswersItemRequired, total=False):
    # How many units of the line take it. Left out, all of them.
    quantity: int


class OrderCreateFulfillment(TypedDict, total=False):
    # How it reaches the customer. Left out, the way the business uses by default.
    mode: Literal["pickup", "delivery", "shipping"]
    # Where it goes; required for a delivery or a shipment.
    address: str
    # Floor, apartment and what the courier needs to know.
    notes: str
    # When the customer wants it, in UTC. Left out, as soon as possible.
    scheduled_for: str
    # The delivery zone the address is in, from `GET /delivery-options`. It can set the delivery fee. Only for a delivery.
    delivery_zone_id: str
    # The delivery slot the customer picked, from `GET /delivery-options`. Required for a delivery when the business delivers at set times; it takes the place of `scheduled_for`.
    delivery_slot_id: str
    # The day the slot is taken on, as `YYYY-MM-DD` in the location's time zone. Left out, today when the business only takes orders for the same day.
    delivery_date: str


class OrderDelay(TypedDict):
    # How much later than it was promised.
    minutes: int
    # Why it runs late. The customer is told this reason.
    reason: str


class OrderList(TypedDict):
    object: Literal["list"]
    data: List[Order]
    # Send it as `cursor` to read the next page. Null on the last page.
    next_cursor: str | None


class _OrderPaymentRequired(TypedDict):
    # How the customer paid.
    method: Literal["cash", "bank_transfer", "card", "other"]


class OrderPayment(_OrderPaymentRequired, total=False):
    # What was collected. Left out, it is everything the order still owes.
    amount: OrderPaymentAmount
    # Your id for the payment. Sending the same one again records nothing new, so a retry is safe.
    external_id: str
    note: str
    # Whether the customer gets the receipt on WhatsApp. Left out, the business's own rule decides.
    notify_customer: bool


class OrderPaymentAmount(TypedDict):
    """What was collected. Left out, it is everything the order still owes."""

    amount: int
    currency: str


class _OrderProgressRequired(TypedDict):
    # The step the order reached. Orders only move forward; `delivering` is for deliveries alone, and `pending` is only where an `undo` goes back to.
    status: Literal["pending", "accepted", "preparing", "ready", "delivering", "delivered"]


class OrderProgress(_OrderProgressRequired, total=False):
    # `true` takes back the last move made by mistake: `status` is then the step the order was at before it. It only works for a moment, until the customer is told about the move, and tells them nothing.
    undo: bool
    # Whether the customer is told on WhatsApp. Left out, they are. A move made without telling them cannot be taken back with `undo`.
    notify_customer: bool


class OrderQuote(TypedDict):
    """What an order would cost, without placing it."""

    object: Literal["order_quote"]
    location_id: str
    fulfillment: OrderQuoteFulfillment
    # The lines the order would have. A product an answer adds is a line of its own, and a line whose units answer differently is split.
    items: List[OrderQuoteItemsItem]
    subtotal: Money
    discount: Money
    # The discount code it is priced with, when it applies.
    discount_code: str | None
    # A valid code that was sent and not used, because the promotions save the customer more.
    discount_code_set_aside: str | None
    promotions: List[OrderQuotePromotionsItem]
    delivery_fee: Money
    total: Money
    # The way of paying it is priced for.
    payment_method: Literal["online", "online_transfer", "bank_transfer", "cash"] | None
    # Whether the order has to be paid before it is prepared: it would be created as `pending_payment`.
    payment_required: bool
    # Why `POST /orders` would refuse this order as it was sent, though it has a price. Empty when it would be taken, and always empty when it was sent with `override_rules`.
    blocked_by: List[OrderQuoteBlockedByItem]
    # The delivery's terms, for an order that goes to an address. Null for a pickup.
    delivery: OrderQuoteDelivery | None


class OrderQuoteFulfillment(TypedDict):
    mode: Literal["pickup", "delivery", "shipping", "dine_in"]
    # When the order would be for; null is as soon as possible.
    scheduled_for: str | None


class OrderQuoteItemsItem(TypedDict):
    product_id: str
    name: str
    quantity: int
    # What a unit costs for the way the order is paid, before any discount.
    list_unit_price: Money
    unit_price: Money
    # What a promotion or the discount code takes off the line.
    discount: Money
    total: Money


class OrderQuotePromotionsItem(TypedDict):
    id: str | None
    name: str
    amount: Money


class OrderQuoteBlockedByItem(TypedDict):
    # `intake_paused`: the business is not taking orders now. `below_minimum`: what goes to an address adds up to less than the minimum. `off_menu`: something in it is only sold at other hours (`menu_hours` in the order settings).
    reason: Literal["intake_paused", "below_minimum", "off_menu"]
    # The reason as `order.rejected` would say it, in the workspace's language.
    detail: str


class OrderQuoteDelivery(TypedDict):
    # Whether the order reached free delivery.
    free: bool
    # From what amount of products it is free; null: never.
    free_from: Money | None
    # What is still missing to reach free delivery.
    missing_for_free: Money
    # What the products must add up to; null: no minimum.
    minimum: Money | None
    # What is missing to that minimum; 0 when reached. Above 0 the order is not taken, by the assistant or by `POST /orders`, unless it is sent with `override_rules`.
    short_of_minimum: Money


class _OrderRescheduleRequired(TypedDict):
    # The new moment the customer gets it, in UTC, inside the location's opening hours.
    scheduled_for: str


class OrderReschedule(_OrderRescheduleRequired, total=False):
    # Whether the customer is told on WhatsApp. Left out, they are.
    notify_customer: bool


class OrderSettings(TypedDict):
    """How a location takes orders."""

    object: Literal["order_settings"]
    location_id: str
    # The ways an order reaches the customer here.
    fulfillment_modes: List[Literal["pickup", "delivery", "shipping"]]
    # The one an order takes when it names none.
    default_fulfillment_mode: Literal["pickup", "delivery", "shipping"]
    # Whether orders are only taken for today; otherwise they can be scheduled for a later day.
    same_day_only: bool
    # What a delivery costs where a zone or a slot does not say otherwise.
    delivery_fee: Money
    # What a delivery's products must add up to; null is no minimum. A zone may set its own.
    minimum_order: Money | None
    # From what amount of products the delivery is free; null is never.
    free_delivery_from: Money | None
    # The ways an order can be paid here. `cash` is paid when it is picked up or delivered, never for a shipment.
    payment_methods: List[Literal["online", "online_transfer", "bank_transfer", "cash"]]
    # Parts of the catalog only sold at some hours, on the location's clock. A product in several is sold during each; one in none, at any time.
    menu_hours: List[OrderSettingsMenuHoursItem]
    # Whether orders are being taken right now.
    intake: OrderSettingsIntake


class OrderSettingsMenuHoursItem(TypedDict):
    name: str
    # The days it runs on in the location's week, 0 being Sunday.
    weekdays: List[int]
    hours: OrderSettingsMenuHoursItemHours
    product_ids: List[str]
    category_ids: List[str]


class OrderSettingsMenuHoursItemHours(TypedDict):
    start_time: str
    end_time: str


class OrderSettingsIntake(TypedDict):
    """Whether orders are being taken right now."""

    # Whether the business stopped taking orders for now. Meanwhile the assistant takes none and `POST /orders` answers `order.rejected`, unless the order is sent with `override_rules`.
    paused: bool
    # When the pause lifts by itself; null while not paused, or until someone resumes it.
    paused_until: str | None


class OrderUpdate(TypedDict, total=False):
    # The lines the order has from now on: every product it keeps, with its quantity and answers, and any it adds. A line left out is removed. Left out altogether, the order's lines stay as they are.
    items: List[OrderUpdateItemsItem]
    fulfillment: OrderUpdateFulfillment
    # Whether the customer is told on WhatsApp. Left out, they are. The message only goes out while they can be written to freely, within 24 hours of their last message to the business: `customer_notified` says whether it did.
    notify_customer: bool
    # For a point of sale the team operates: `true` lets the change leave a delivery under its minimum, as the team may. Left out, `false`: that is refused with `order.rejected`.
    override_rules: bool


class _OrderUpdateItemsItemRequired(TypedDict):
    # The product's `id`, or `ext:` followed by your `external_id`.
    product_id: str
    quantity: int


class OrderUpdateItemsItem(_OrderUpdateItemsItemRequired, total=False):
    notes: str
    # The answers to the product's `options`. An option left unanswered takes its default; a required one without a default must be answered.
    answers: List[OrderUpdateItemsItemAnswersItem]


class _OrderUpdateItemsItemAnswersItemRequired(TypedDict):
    # The `id` of an answer of one of the product's `options`.
    answer_id: str


class OrderUpdateItemsItemAnswersItem(_OrderUpdateItemsItemAnswersItemRequired, total=False):
    # How many units of the line take it. Left out, all of them.
    quantity: int


class OrderUpdateFulfillment(TypedDict, total=False):
    # Where it goes now, for a delivery or a shipment. On its own it changes no price.
    address: str
    # Floor, apartment and what the courier needs to know, for a delivery. `null` or an empty text clears them.
    notes: str | None
    # The delivery zone it goes to now, from `GET /delivery-options`: the delivery fee is ruled again for it, free delivery included. Left out, the order keeps the fee it was taken with. Only for a delivery that is not in a delivery slot.
    delivery_zone_id: str


class Payment(TypedDict):
    """Money asked of a customer, or collected from them."""

    id: str
    object: Literal["payment"]
    location_id: str
    # `pending` waits for the customer to pay; `pending_review` waits for the team: a transfer the customer reported, or a charge to check with the provider (it came for another amount, or twice); `paid` was collected; `refund_processing` is being given back; `refunded` was given back in full; `disputed` is a charge the customer contested; `failed`, `canceled` and `expired` collected nothing.
    status: Literal["pending", "pending_review", "paid", "refund_processing", "refunded", "disputed", "failed", "canceled", "expired"]
    # How it was paid: for a payment the team recorded, and for a live charge the team took at the counter or in the panel (`card`, or `bank_transfer` for a QR or CVU transfer). Null for one the customer paid online from a link.
    method: Literal["cash", "bank_transfer", "card", "other"] | None
    # Who handled the money: `manual` was recorded by the team or by your system, `cresium`, `mercado_pago` and `stripe` collected it into the business's own account with them (a link the customer paid, or a live charge at the counter), and `other` is a provider the business used before.
    provider: Literal["manual", "cresium", "mercado_pago", "stripe", "other"]
    # What part it pays: a `deposit` to hold a booking, the `full` amount, a `recurring` fee of a membership, or an `adjustment` after a change.
    kind: Literal["deposit", "full", "recurring", "adjustment"]
    amount: Money
    # How much of it was given back to the customer.
    refunded: Money
    # What reached the business after the provider's fee. Null until the provider settles it, and for a manual payment.
    net: Money | None
    # What the provider kept. Null while `net` is.
    fee: Money | None
    # When the provider said the money was settled.
    settled_at: str | None
    # What the provider says of how the customer paid, once it has it. Null for a manual payment and while the provider has said nothing.
    provider_details: PaymentProviderDetails | None
    # What the payment left the business, as its provider tells it. Null for a manual payment and until the provider does.
    settlement: PaymentSettlement | None
    # Wonkka's own reference for the payment, the one the provider's records carry.
    reference: str
    # Your id for the payment, when your system recorded it. Use it to address the payment as `ext:<external_id>`.
    external_id: str | None
    # What it pays for: an order, a booking, an enrollment, a membership, a work order or the deposit of a table reservation, by its `id`. Null for a payment asked for on its own.
    pays: PaymentPays | None
    customer_id: str | None
    # The invoice issued for it, when there is one.
    invoice_id: str | None
    # Where the customer pays, while the payment is `pending` and was asked for online. Null otherwise, and for a transfer: see `transfer`.
    checkout_url: str | None
    # How the customer pays a transfer to the business's CVU at Cresium, while the payment is `pending`: the alias and CVU to give them as they are. Null otherwise.
    transfer: PaymentTransfer | None
    # Until when it can be paid.
    expires_at: str | None
    paid_at: str | None
    # A moment in UTC, in ISO 8601.
    created_at: str
    # A moment in UTC, in ISO 8601.
    updated_at: str


class PaymentProviderDetails(TypedDict):
    # How the provider says it was paid, in its own words: a card, or the bank transfer of the country.
    method_type: str | None
    # The card it was paid with. Null otherwise.
    card: PaymentProviderDetailsCard | None
    # How many installments the payer chose.
    installments: int | None


class PaymentProviderDetailsCard(TypedDict):
    brand: str | None
    # The last four digits, never more of the card.
    last_four: str | None


class PaymentSettlement(TypedDict):
    # The currency the business is settled in. Every amount here is in it.
    currency: str
    # What the payment was worth before the provider's fees.
    gross: Money
    # What the provider kept.
    fees: Money
    # What reaches the business. Null while the provider is still working it out.
    net: Money | None
    # The net once refunds and chargebacks took theirs.
    net_after_refunds: Money | None
    # The day the provider estimates the money can be withdrawn, as `YYYY-MM-DD`.
    available_on: str | None


class PaymentPays(TypedDict):
    type: Literal["order", "booking", "enrollment", "membership", "work_order", "table_reservation"]
    id: str


class PaymentTransfer(TypedDict):
    alias: str | None
    cvu: str
    # Who holds the CVU, as the customer's bank shows it before they send the money.
    holder: str | None


class PaymentConfirm(TypedDict, total=False):
    # How the money arrived. Left out, `bank_transfer`.
    method: Literal["cash", "bank_transfer", "card", "other"]
    # Your id for the payment, such as the bank's own.
    external_id: str
    note: str
    # Whether the customer gets the receipt on WhatsApp. Left out, the business's own rule decides.
    notify_customer: bool


class PaymentList(TypedDict):
    object: Literal["list"]
    data: List[Payment]
    # Send it as `cursor` to read the next page. Null on the last page.
    next_cursor: str | None


class PaymentReject(TypedDict):
    # Why the transfer is not taken. The customer reads it.
    reason: str


class PaymentRequest(TypedDict, total=False):
    # The order: its `id`, or `ext:` followed by your `external_id` to ask payment for.
    order_id: str
    # The booking: its `id`, or `ext:` followed by your `external_id` to ask payment for.
    booking_id: str
    # The enrollment, by its `id` to ask payment for.
    enrollment_id: str
    # The work order, by its `id` to ask payment for.
    work_order_id: str


class _PaymentVoidRequired(TypedDict):
    # Why it is annulled. The team reads it in the payment.
    reason: str


class PaymentVoid(_PaymentVoidRequired, total=False):
    # Whether what it paid for goes back to waiting for payment (`true`) or stays confirmed (`false`). Left out, it stays confirmed.
    reopen: bool


class Product(TypedDict):
    """Something the business sells."""

    id: str
    object: Literal["product"]
    location_id: str
    # Your own code for the product (its SKU). Unique in the location. Use it to address the product as `ext:<external_id>`.
    external_id: str | None
    name: str
    # Other names customers use for it; the WhatsApp assistant understands them and its search finds it by them. Up to 8, 40 characters each.
    alternate_names: List[str]
    description: str | None
    # A public link to the product's photo, as customers get it on WhatsApp. It changes when the photo does. Null when it has none.
    image_url: str | None
    # `item` is sold as is. `family` groups variants and is never sold itself. `bundle` is sold at its own price and delivers other products.
    kind: Literal["item", "family", "bundle"]
    # The family this product is a variant of, if any.
    parent_id: str | None
    # What tells this variant apart inside its family.
    variant_label: str | None
    # The list price. Null when the product has no price yet.
    price: Money | None
    # Units on hand. Null when the product is not counted, or is sold by date.
    stock: int | None
    # Units an order can still take: `stock` less what the orders being paid, prepared or already delivered hold. For a bundle, what its own count and its components' leave. Null when nothing limits it.
    available: int | None
    # What the product costs paid a certain way, where that differs from `price`. Empty when it costs the same however it is paid.
    payment_prices: List[ProductPaymentPricesItem]
    # The next list price the business scheduled, which an order for that day or later already pays. Null when none is scheduled.
    scheduled_price: ProductScheduledPrice | None
    # What one unit of a bundle delivers. Empty for any other product.
    components: List[ProductComponentsItem]
    # The catalog category it is listed under.
    category: ProductCategory | None
    # Set while the business marked it as run out, whatever its `stock` says: `available` is 0 meanwhile. Null when it is not. One that comes back by itself sends no event.
    sold_out: ProductSoldOut | None
    # Whether customers can be offered the product.
    active: bool
    # Whether the business recommends it first.
    featured: bool
    # For food: who it suits, such as `gluten_free`, and the allergens it contains, such as `contains_milk`. Empty means the business has not said, never that it contains none.
    food_labels: List[Literal["gluten_free", "vegan", "vegetarian", "lactose_free", "contains_gluten", "contains_milk", "contains_egg", "contains_fish", "contains_shellfish", "contains_peanuts", "contains_nuts", "contains_soy", "contains_sesame", "contains_sulphites"]]
    # What the business asks about each unit ordered, such as its scent or whether the customer brings a container. Send the answers picked in the order's `items[].answers`. Empty when it asks nothing.
    options: List[ProductOption]
    # A moment in UTC, in ISO 8601.
    created_at: str
    # A moment in UTC, in ISO 8601.
    updated_at: str


class ProductPaymentPricesItem(TypedDict):
    payment_method: Literal["online", "online_transfer", "bank_transfer", "cash"]
    price: Money


class ProductScheduledPrice(TypedDict):
    price: Money
    # The day it holds from, as `YYYY-MM-DD` in the location's time zone.
    effective_on: str


class ProductComponentsItem(TypedDict):
    product_id: str
    external_id: str | None
    name: str
    # Units of it in one bundle.
    quantity: int


class ProductCategory(TypedDict):
    id: str
    name: str


class ProductSoldOut(TypedDict):
    # When it comes back by itself. Null: once someone says it is back.
    until: str | None


class ProductAvailabilityList(TypedDict):
    object: Literal["list"]
    data: List[Product]
    # Send it as `cursor` to read the next page. Null on the last page.
    next_cursor: str | None


class ProductAvailabilityRequest(TypedDict):
    products: List[ProductAvailabilityRequestProductsItem]


class _ProductAvailabilityRequestProductsItemRequired(TypedDict):
    # The product's `id`, or `ext:` followed by your `external_id`.
    product_id: str
    # `false` marks it sold out: nobody can order it, on WhatsApp, the digital menu, the counter or here. `true` puts it back.
    available: bool


class ProductAvailabilityRequestProductsItem(_ProductAvailabilityRequestProductsItemRequired, total=False):
    # For one sold out: `today` puts it back by itself the next morning, at 6 on the location's clock; `back` waits until it is made available again. Left out, `today`.
    until: Literal["today", "back"]


class ProductDeleted(TypedDict):
    id: str
    object: Literal["product"]
    deleted: Literal[True]


class ProductList(TypedDict):
    object: Literal["list"]
    data: List[Product]
    # Send it as `cursor` to read the next page. Null on the last page.
    next_cursor: str | None


class ProductOption(TypedDict):
    """Something the business asks about a product when it is ordered."""

    id: str
    # Your own id for the option, when you gave it one with `PUT /products/{id}/options`.
    external_id: str | None
    # The option's short name, as the business calls it.
    name: str
    # What the customer is asked.
    question: str
    # Whether an order must answer it. One with a default answer takes it when the order sends none.
    required: bool
    # How many answers a line may take. With 1, each unit takes one answer and the units of a line may answer differently.
    max_choices: int
    answers: List[ProductOptionAnswersItem]


class ProductOptionAnswersItem(TypedDict):
    # Send it as `answer_id` when creating an order.
    id: str
    # Your own id for the answer, unique in its option.
    external_id: str | None
    label: str
    # What it adds to the price of each unit that takes it.
    surcharge: Money
    # A product of the catalog the answer adds to the order, one per unit that takes it, at that product's price.
    adds_product_id: str | None
    # Taken when the order does not answer the option.
    default: bool
    # False while it ran out: an order cannot take it until the business turns it back on.
    available: bool
    # The section the answer is listed under, such as a family of flavors.
    group: str | None


class _ProductOptionsSyncRequestRequired(TypedDict):
    # Up to 20 options, by your ids.
    options: List[ProductOptionWrite]


class ProductOptionsSyncRequest(_ProductOptionsSyncRequestRequired, total=False):
    # Left out, nothing you did not name is touched. `true` makes the request the whole truth for what your system made: an option of the product you did not name stops being asked for it, and is deleted when it has an `external_id` and no other product or category uses it; an answer with an `external_id` that you did not name is deleted from the options you sent. Options and answers made in the panel, which have no `external_id`, are never deleted.
    replace: bool


class _ProductOptionWriteRequired(TypedDict):
    # Your own id for the option, unique in the location. It decides which option is updated; a new one creates an option.
    external_id: str


class ProductOptionWrite(_ProductOptionWriteRequired, total=False):
    # The option's short name, as the business calls it. Required for a new option.
    name: str
    # What the customer is asked. Required for a new option.
    question: str
    # Whether an order must answer it. True for a new option when left out.
    required: bool
    # How many answers a line may take; 1 for a new option when left out.
    max_choices: int
    # How many answers this product takes, when it is not the option's `max_choices`: a 1/4 kg takes 3 flavors where the kilo takes 4. Only with several answers allowed. `null` goes back to the option's own; left out, it stays as it is.
    product_max_choices: int | None
    # The answers to add or update, by your ids. A new option needs at least one.
    answers: List[ProductOptionWriteAnswersItem]


class _ProductOptionWriteAnswersItemRequired(TypedDict):
    # Your own id for the answer, unique in its option. It decides which answer is updated; a new one adds an answer.
    external_id: str


class ProductOptionWriteAnswersItem(_ProductOptionWriteAnswersItemRequired, total=False):
    # Required for a new answer.
    label: str
    # What it adds to the price of each unit that takes it. Not together with `adds_product_id`.
    surcharge: ProductOptionWriteAnswersItemSurcharge
    # A product sold as is that the answer adds to the order, one per unit that takes it: its `id`, or `ext:` followed by your `external_id`. `null` stops adding it.
    adds_product_id: str | None
    # Taken when the order does not answer the option.
    default: bool
    # False while it ran out: kept, but no order can take it. Left out, a new answer is available and an existing one keeps what it had.
    available: bool
    # The section the answer is listed under, such as a family of flavors. `null` takes it out of its section.
    group: str | None


class ProductOptionWriteAnswersItemSurcharge(TypedDict):
    """What it adds to the price of each unit that takes it. Not together with `adds_product_id`."""

    amount: int
    # Must be the workspace's currency.
    currency: str


class _ProductStockAdjustRequestRequired(TypedDict):
    # Units that came in (positive) or went out (negative). The product's count moves by this much, whatever it is now.
    delta: int
    # Why. `received`: stock came in. `sold_elsewhere`: units sold outside Wonkka, at a counter or another channel. `damaged`: broken, expired or lost. `count`: a recount found a difference. `correction`: anything else.
    reason: Literal["received", "sold_elsewhere", "damaged", "correction", "count"]


class ProductStockAdjustRequest(_ProductStockAdjustRequestRequired, total=False):
    # A line the team reads in the product's stock history.
    note: str
    # Your own id for the adjustment. Sending the same one again for the product moves nothing and answers with the product as it is, so a retry is safe.
    external_id: str


class ProductSync(TypedDict):
    """What a sync changed."""

    object: Literal["product_sync"]
    # Products that did not exist.
    created: int
    # Products that were changed.
    updated: int
    # Products left as they were; each result says why.
    skipped: int
    # Images Wonkka is copying in the background.
    images_queued: int
    # One per product sent, in the order they were sent.
    results: List[ProductSyncResult]


class ProductSyncRequest(TypedDict):
    # From 1 to 100 products.
    products: List[ProductWrite]


class ProductSyncResult(TypedDict):
    external_id: str
    # The product's id in Wonkka; null when it was skipped.
    id: str | None
    status: Literal["created", "updated", "skipped"]
    # Why it was skipped. `name_and_price_required`: the code is new and a product cannot be created without both (a family needs its name). `is_a_family`: the code belongs to a family, which groups variants and is not sold itself. `not_a_family`: it was sent as a family and the code belongs to a product. `advanced_catalog_required`: families, variants and bundles need the advanced catalog, which the workspace does not have. `parent_rejected`: no family has that `parent_external_id`, or another of its variants already has the label. `in_use`: it cannot be withdrawn while an answer of a product option adds it to orders. `components_rejected`: a bundle's `components` name a product that does not exist, a family, another bundle, a product sold by date or the bundle itself, or a product that is not a bundle yet was sent as one without them. `cannot_be_bundle`: the product is sold by date, or another bundle delivers it. `external_id_taken`: the code belongs to a service or a class of the location.
    reason: Literal["name_and_price_required", "is_a_family", "not_a_family", "advanced_catalog_required", "parent_rejected", "in_use", "components_rejected", "cannot_be_bundle", "external_id_taken"] | None
    # True when a `stock` was sent for a product sold by date, whose stock lives in each date.
    stock_ignored: bool


class _ProductWriteRequired(TypedDict):
    # Your own code for the product. It decides which product is updated; a new code creates one.
    external_id: str


class ProductWrite(_ProductWriteRequired, total=False):
    # Required to create a product.
    name: str
    # Other names customers use for it; the WhatsApp assistant understands them and its search finds it by them. Up to 8, 40 characters each. The list replaces the one stored, without repeats or the name itself; send it empty to clear them. Left out, they stay as they are.
    alternate_names: List[str]
    # The list price, in the minor unit. Required to create a product.
    price: ProductWritePrice
    # Created when the location has no category by that name.
    category: str
    # Units on hand; `null` stops counting. Left as it is when omitted, and for products sold by date.
    stock: int | None
    description: str
    # Whether the business recommends it first.
    featured: bool
    # For food: who it suits and the allergens it contains. The list replaces the one it had; left out, it stays. A dish that is `gluten_free` cannot also be `contains_gluten`. Families take none: each variant has its own.
    food_labels: List[Literal["gluten_free", "vegan", "vegetarian", "lactose_free", "contains_gluten", "contains_milk", "contains_egg", "contains_fish", "contains_shellfish", "contains_peanuts", "contains_nuts", "contains_soy", "contains_sesame", "contains_sulphites"]]
    # `false` withdraws the product: customers are no longer offered it, and its history stays. `true` brings it back. Withdrawing a family withdraws its variants.
    active: bool
    # `family` creates or updates a family: a name that groups variants, with no price or stock of its own. `bundle` creates a bundle or turns a product into one: it is sold at its own price and delivers its `components`. Left out, a product sold as is, and a bundle stays a bundle. A product never becomes a family, nor a family a product.
    kind: Literal["item", "family", "bundle"]
    # What one unit of a bundle delivers, only with `kind` set to `bundle`. The list replaces the one the bundle had; left out, a bundle keeps its components. Each one is a product sold as is, counted from its own stock: not a family, another bundle or a product sold by date.
    components: List[ProductWriteComponentsItem]
    # The `external_id` of the family this product is a variant of; the family may come earlier in the same request. `null` takes it out of its family. Left as it is when omitted.
    parent_external_id: str | None
    # What tells this variant apart inside its family, unique in it. Only for a product with a family.
    variant_label: str | None
    # What the product costs paid a certain way. The list replaces the one the product had: send it empty to charge `price` however it is paid.
    payment_prices: List[ProductWritePaymentPricesItem]
    # A public `http(s)` address of a JPEG or PNG. Wonkka copies it in the background.
    image_url: str


class ProductWritePrice(TypedDict):
    """The list price, in the minor unit. Required to create a product."""

    amount: int
    # Must be the workspace's currency.
    currency: str


class ProductWriteComponentsItem(TypedDict):
    # The product one bundle delivers: its `id`, or `ext:` followed by your `external_id`. It may come earlier in the same request.
    product_id: str
    # Units of it in one bundle.
    quantity: int


class ProductWritePaymentPricesItem(TypedDict):
    payment_method: Literal["online", "online_transfer", "bank_transfer", "cash"]
    price: ProductWritePaymentPricesItemPrice


class ProductWritePaymentPricesItemPrice(TypedDict):
    amount: int
    # Must be the workspace's currency.
    currency: str


class Professional(TypedDict):
    """Someone of the team who attends bookings."""

    id: str
    object: Literal["professional"]
    location_id: str
    name: str
    # Other names customers call this person by; the WhatsApp assistant understands them and its search finds the person by any of them. Up to 8, 40 characters each.
    alternate_names: List[str]
    # Their photo, when they have one.
    avatar_url: str | None
    # `active` takes bookings; `inactive` is on leave and takes none for now; `archived` no longer works there.
    status: Literal["active", "inactive", "archived"]
    # The services this person attends.
    service_ids: List[str]
    # The hours they usually work each week, in the location's time zone: their own when they have any, else the location's. Their hours changes (`GET /hours-changes`) replace them on their dates, and on the dates of one of the location's they work only what it leaves open. `GET /services/{id}/availability` reads all of it.
    working_hours: List[ProfessionalWorkingHoursItem]


class ProfessionalWorkingHoursItem(TypedDict):
    # The day of the week, from 0 (Sunday) to 6 (Saturday).
    day_of_week: int
    # When it opens, as `HH:MM` in the location's time zone.
    start_time: str
    # When it closes, as `HH:MM` in the location's time zone.
    end_time: str


class ProfessionalList(TypedDict):
    object: Literal["list"]
    data: List[Professional]
    # Send it as `cursor` to read the next page. Null on the last page.
    next_cursor: str | None


class Promotion(TypedDict):
    """A discount the business gives without a code. Each line takes the one promotion that saves the most; promotions never add up with each other or with a discount code."""

    id: str
    object: Literal["promotion"]
    location_id: str
    name: str
    # `active` applies to orders; `inactive` is switched off.
    status: Literal["active", "inactive"]
    # What it does to each unit it applies to.
    discount: PromotionDiscount
    # Whether it applies to every product; otherwise only to `product_ids` and `category_ids`.
    applies_to_all: bool
    product_ids: List[str]
    category_ids: List[str]
    # Products inside what it targets that never take it; they still count toward its minimums.
    excluded_product_ids: List[str]
    excluded_category_ids: List[str]
    # Units of what it targets the order needs; 1 is any amount.
    min_quantity: int
    # Units past which it stops; null is no limit.
    max_quantity: int | None
    # What the products it targets must add up to; 0 is any amount.
    min_subtotal: Money
    # The ways of paying it runs for. Empty is any.
    payment_methods: List[Literal["online", "online_transfer", "bank_transfer", "cash"]]
    # The days it runs on in the location's week, 0 being Sunday.
    weekdays: List[int]
    # The hours it runs at on those days, on the location's clock; null is all day. Hours that end at or before they start go on past midnight.
    hours: PromotionHours | None
    # When it applies, no other promotion runs on the same order.
    exclusive: bool


class PromotionDiscount(TypedDict):
    """What it does to each unit it applies to."""

    # `percentage` takes a share off each unit, `fixed` an amount off each unit, and `price` sets what each unit costs.
    type: Literal["percentage", "fixed", "price"]
    # The share taken off, for `percentage`: 10 is 10%.
    percent: float | None
    # The amount off each unit for `fixed`, or the unit's price for `price`.
    amount: Money | None


class PromotionHours(TypedDict):
    start_time: str
    end_time: str


class PromotionList(TypedDict):
    object: Literal["list"]
    data: List[Promotion]
    # Send it as `cursor` to read the next page. Null on the last page.
    next_cursor: str | None


class Quote(TypedDict):
    """What the assistant quoted a customer before their order, kept as the PDF it sent."""

    id: str
    object: Literal["quote"]
    # What the quote is called, as its PDF prints it.
    reference: str
    location_id: str
    # Who it was quoted for. Null for someone who was not a customer of the business yet and never confirmed it.
    customer: QuoteCustomer | None
    # What the quote adds up to. Before delivery when it was sent ahead of the customer saying how they get their order.
    total: Money
    # The order it became, once the customer confirmed it. Null until then.
    order_id: str | None
    # The quote as a PDF, as the customer received it. A public link: anyone who has it opens it, without the API key.
    pdf_url: str
    # A moment in UTC, in ISO 8601.
    created_at: str


class QuoteCustomer(TypedDict):
    id: str
    external_id: str | None
    name: str | None
    phone: str | None


class QuoteList(TypedDict):
    object: Literal["list"]
    data: List[Quote]
    # Send it as `cursor` to read the next page. Null on the last page.
    next_cursor: str | None


class RecordRequest(TypedDict):
    """A link a customer fills in a record from."""

    id: str
    object: Literal["record_request"]
    location_id: str
    # Whose it is. Their name and phone are read from `GET /customers/{id}`, with its own scope.
    customer: RecordRequestCustomer
    # Who it is about, when it is someone the customer books for, such as their son. Null: the customer themselves.
    attendee_name: str | None
    # The record type.
    type: RecordRequestType
    booking_id: str | None
    # `open` waits for the customer; `completed` was answered; `expired` ran past `expires_at`; `canceled` was called off.
    status: Literal["open", "completed", "expired", "canceled"]
    # The page where the customer fills in and signs the record. Whoever has it can answer for them: give it to the customer alone. Null once it is not `open`.
    url: str | None
    # With `send`: `queued` is on its way on WhatsApp; `not_sent` could not go (the customer has no WhatsApp here or opted out, or the business turned that message off), so give them the `url` yourself. Null when it was not asked to be sent.
    delivery: Literal["queued", "not_sent"] | None
    # A moment in UTC, in ISO 8601.
    expires_at: str
    # A moment in UTC, in ISO 8601.
    created_at: str


class RecordRequestCustomer(TypedDict):
    """Whose it is. Their name and phone are read from `GET /customers/{id}`, with its own scope."""

    id: str
    external_id: str | None


class RecordRequestType(TypedDict):
    """The record type."""

    id: str
    # What the business calls it. Null when the type is `restricted`.
    name: str | None
    # Whether only some of the team may read its records. Its name then stays out of the API.
    restricted: bool


class _RecordRequestCreateRequired(TypedDict):
    # Who is asked: the customer's `id`, or `ext:` followed by your `external_id`.
    customer_id: str
    # Which record, from `GET /record-types`: one whose `customer_fills` is true.
    record_type_id: str


class RecordRequestCreate(_RecordRequestCreateRequired, total=False):
    # The customer's booking it is for, by its `id` or `ext:` and your `external_id`. The record then shows with that visit. When the booking is for someone else (`attendee_name`), the record asked for is theirs.
    booking_id: str
    # Whose record it is, when it is someone the customer books for and there is no booking to say so. Leave it out with `booking_id`.
    attendee_name: str
    # Whether Wonkka sends the link to the customer on WhatsApp. Left out or `false`, nothing is sent and `url` is yours to give them.
    send: bool


class RecordType(TypedDict):
    """A kind of record the business keeps about its customers, with its rules. Its document and fields are not part of the API."""

    id: str
    object: Literal["record_type"]
    location_id: str
    # What the business calls it. Null when the type is `restricted`: the panel shows which one has this `id`.
    name: str | None
    # Whether only some of the team may read its records (managers, or who wrote each one). Its name and its records stay out of the API; whether a customer has it does not.
    restricted: bool
    # `once`: one in force per customer, such as a medical clearance. `visit`: an entry per visit, which is never asked for and never expires.
    frequency: Literal["once", "visit"]
    # Whether the customer fills it in from a link, which is what `POST /record-requests` gives. Otherwise only the team does, in the panel.
    customer_fills: bool
    # `never` expires; `months` after its date (`validity_months`); or on the `date` written on each record.
    expiry: Literal["never", "months", "date"]
    # How long it is valid, when `expiry` is `months`.
    validity_months: int | None
    # Whether the customer is asked for a new one on WhatsApp before it expires.
    reminds_expiry: bool
    # What a booking does when the customer has none in force. `ask` sends them the link after booking. `require` refuses what the customer books on their own until it is complete, with the assistant or with `POST /bookings` (`booking.rejected`); the team still can, and so does `override_rules`. An enrollment made with `POST /enrollments` is the team's, and is not stopped.
    booking_rule: Literal["none", "ask", "require"]
    # The services `booking_rule` is about. Null: every service, or no rule.
    booking_service_ids: List[str] | None
    # `block`: the door does not let in who has none in force (`record_required` in an access check).
    access_rule: Literal["none", "block"]
    # A moment in UTC, in ISO 8601.
    created_at: str
    # A moment in UTC, in ISO 8601.
    updated_at: str


class RecordTypeList(TypedDict):
    object: Literal["list"]
    data: List[RecordType]
    # Send it as `cursor` to read the next page. Null on the last page.
    next_cursor: str | None


class Refund(TypedDict):
    """Money of a payment that goes back to the customer."""

    id: str
    object: Literal["refund"]
    payment_id: str
    location_id: str
    # `pending` is on its way back to the customer; `completed` reached them; `failed` did not go through; `in_review` waits for the team: to check it with the provider.
    status: Literal["pending", "completed", "failed", "in_review"]
    amount: Money
    # Why the money goes back, as the team wrote it.
    reason: str
    requested_at: str | None
    completed_at: str | None
    # A moment in UTC, in ISO 8601.
    created_at: str
    # A moment in UTC, in ISO 8601.
    updated_at: str


class _RefundCreateRequired(TypedDict):
    # Why the money goes back. The team reads it in the payment.
    reason: str


class RefundCreate(_RefundCreateRequired, total=False):
    # How much goes back, in the payment's currency: a part of it. Left out, everything of the payment not given back yet.
    amount: RefundCreateAmount


class RefundCreateAmount(TypedDict):
    """How much goes back, in the payment's currency: a part of it. Left out, everything of the payment not given back yet."""

    amount: int
    currency: str


class RefundList(TypedDict):
    object: Literal["list"]
    data: List[Refund]
    # Send it as `cursor` to read the next page. Null on the last page.
    next_cursor: str | None


class RentalExtend(TypedDict, total=False):
    # How many periods to add, of the kind it was booked by (its `stay_unit`), for a rental sold that way. Send this or `ends_at`.
    added_units: int
    # When it ends now, in ISO 8601: one of the ends `GET /bookings/{id}/extension` lists. The end the booking already has changes nothing, so sending this again is safe.
    ends_at: str
    # Whether the customer is told on WhatsApp. Left out, they are.
    notify_customer: bool


class RentalExtension(TypedDict):
    """Until when a rental can be kept, and what that costs."""

    object: Literal["rental_extension"]
    booking_id: str
    # When the rental ends now.
    ends_at: str
    # Every end it can be kept until, soonest first; empty when its unit is taken right after.
    options: List[RentalExtensionOptionsItem]


class RentalExtensionOptionsItem(TypedDict):
    # When it would end: what `POST /bookings/{id}/extend` takes as `ends_at`.
    ends_at: str
    # How many periods that adds; null for a rental by the hour.
    added_units: int | None
    # What that adds to the booking's total.
    price: Money


class RentalRate(TypedDict):
    """Another period a rental is sold by, at its own price."""

    # What one period of this rate is. Neither the rental's own `unit` nor another rate's.
    unit: Literal["day", "night", "week", "half_month", "month"]
    price: Money
    # The fewest periods it is rented for.
    min_units: int
    # The most periods it is rented for; null: no limit of its own, up to 90 days or nights, 52 weeks, 24 half months or 12 months.
    max_units: int | None


class _RentalRateWriteRequired(TypedDict):
    # What one period of this rate is. Neither the rental's own `unit` nor another rate's.
    unit: Literal["day", "night", "week", "half_month", "month"]
    # What one period of this rate costs, in the minor unit.
    price: RentalRateWritePrice


class RentalRateWrite(_RentalRateWriteRequired, total=False):
    # The fewest periods it is rented for. Left out, 1.
    min_units: int
    # The most periods it is rented for. Left out or null, no limit of its own: up to 90 days or nights, 52 weeks, 24 half months or 12 months.
    max_units: int | None


class RentalRateWritePrice(TypedDict):
    """What one period of this rate costs, in the minor unit."""

    amount: int
    # Must be the workspace's currency.
    currency: str


class RentalTerms(TypedDict):
    """How a rental sold by dates works."""

    # What one period is, and what the price is for: a `day` (a bike, a car), a `night` (a cabin), a `week`, a `half_month` of 15 days or a `month`, from a date to the same one of the next month (a parking space).
    unit: Literal["day", "night", "week", "half_month", "month"]
    # When it is handed over on its first day, as `HH:MM` in the location's time zone.
    start_time: str
    # When it comes back, as `HH:MM`. No later than `start_time`, it ends on the date its last period is complete: one night, the next day; one month from the 5th, the 5th. Later than `start_time`, on the date before: one day comes back the same day. By the night it is never later.
    end_time: str
    # The fewest periods it is rented for.
    min_units: int
    # The most periods it is rented for; null: no limit of its own, up to 90 days or nights, 52 weeks, 24 half months or 12 months.
    max_units: int | None
    # Whether it only starts and ends while the location is open.
    within_hours: bool
    # The other periods it is sold by, each at its own price; empty when it is sold only by its `unit`.
    other_rates: List[RentalRate]


class _RentalTermsWriteRequired(TypedDict):
    # What one period is, and what the price is for: a `day` (a bike, a car), a `night` (a cabin), a `week`, a `half_month` of 15 days or a `month`, from a date to the same one of the next month (a parking space).
    unit: Literal["day", "night", "week", "half_month", "month"]
    # When it is handed over on its first day, as `HH:MM` in the location's time zone.
    start_time: str
    # When it comes back, as `HH:MM`. No later than `start_time`, it ends on the date its last period is complete: one night, the next day; one month from the 5th, the 5th. Later than `start_time`, on the date before: one day comes back the same day. By the night it is never later.
    end_time: str


class RentalTermsWrite(_RentalTermsWriteRequired, total=False):
    # The fewest periods it is rented for. Left out, 1.
    min_units: int
    # The most periods it is rented for. Left out or null, no limit of its own: up to 90 days or nights, 52 weeks, 24 half months or 12 months.
    max_units: int | None
    # Whether it only starts and ends while the location is open. `false` for a place that takes guests on a day its desk is closed. Left out, `true`.
    within_hours: bool
    # The other periods it is sold by, each at its own price: a bed by the night that is also rented by the week and by the month. They share its hours and its units. The list replaces the saved one, and an empty one removes them. Left out, the saved ones stay, except one with the `unit` you send as the rental's own.
    other_rates: List[RentalRateWrite]


class Service(TypedDict):
    """Something customers book a time for."""

    id: str
    object: Literal["service"]
    location_id: str
    # Your own code for the service, when it has one. Unique in the location. Use it to address the service as `ext:<external_id>`.
    external_id: str | None
    # An appointment with the business, or something it rents out.
    kind: Literal["appointment", "rental"]
    name: str
    # Other names customers use for it; the WhatsApp assistant understands them and its search finds it by them. Up to 8, 40 characters each.
    alternate_names: List[str]
    # Where it is given: `business`, the customer comes; `customer`, the business goes to the customer's address, which `createBooking` then asks for in `visit`.
    place: Literal["business", "customer"]
    # Whether customers can book it now: false once it is switched off or left without a price. Lists return only bookable services; an event's data may carry one that is not.
    bookable: bool
    description: str | None
    # The service's photo, when it has one.
    image_url: str | None
    category: ServiceCategory | None
    # How long a booking of it lasts. 1440 for a rental by dates: `rental_terms` says how it is sold.
    duration_minutes: int | None
    # Set when it is rented by dates: it is booked by dates (`rental_starts` of its availability, `stay_units` of a booking) and not by the hour. Null for an appointment or a rental by the hour.
    rental_terms: RentalTerms | None
    # What it costs. With `rental_terms`, what one period of its `unit` costs; the ones in `other_rates` have their own price.
    price: Money | None
    # The next list price the business scheduled, which a booking for that day or later already pays. Null when none is scheduled.
    scheduled_price: ServiceScheduledPrice | None
    # What the business asks ahead to hold a time of this service.
    prepayment: ServicePrepayment
    # The ways a customer can pay ahead at this location: what `payment_method` takes when creating a booking. Empty when the location takes no payment ahead.
    payment_methods: List[Literal["online", "online_transfer", "bank_transfer"]]
    # The service's cancellation policy.
    cancellation: ServiceCancellation
    # Whether a booking must say who attends it: send a `professional_id` when creating one.
    requires_professional: bool
    # Whether a booking takes one of the service's units. Send a `resource_id` to choose it; left out, the first free one is given.
    requires_resource: bool
    # The units of the service that can be booked (courts, rooms); empty when it has none.
    resources: List[ServiceResourcesItem]
    # A moment in UTC, in ISO 8601.
    updated_at: str


class ServiceCategory(TypedDict):
    id: str
    name: str


class ServiceScheduledPrice(TypedDict):
    price: Money
    # The day it holds from, as `YYYY-MM-DD` in the location's time zone.
    effective_on: str


class ServicePrepayment(TypedDict):
    """What the business asks ahead to hold a time of this service."""

    # What a booking must pay ahead: nothing, a deposit, or the full price.
    requirement: Literal["none", "deposit", "full"]
    # The deposit at the service's price, when `requirement` is `deposit`.
    deposit: Money | None


class ServiceCancellation(TypedDict):
    """The service's cancellation policy."""

    # How long before the start a customer may still cancel and get money back. 0: no deadline.
    deadline_minutes: int
    # How much of what was paid goes back when they cancel in time, from 0 to 100.
    refund_percent: int


class ServiceResourcesItem(TypedDict):
    id: str
    name: str


class ServiceList(TypedDict):
    object: Literal["list"]
    data: List[Service]
    # Send it as `cursor` to read the next page. Null on the last page.
    next_cursor: str | None


class ServiceSync(TypedDict):
    """What a sync changed."""

    object: Literal["service_sync"]
    # Services that did not exist.
    created: int
    # Services that were changed.
    updated: int
    # Services left as they were; each result says why.
    skipped: int
    # One per service sent, in the order they were sent.
    results: List[ServiceSyncResult]


class ServiceSyncRequest(TypedDict):
    # From 1 to 50 services.
    services: List[ServiceWrite]


class ServiceSyncResult(TypedDict):
    external_id: str
    # The service's id in Wonkka; null when it was skipped.
    id: str | None
    status: Literal["created", "updated", "skipped"]
    # Why it was skipped. `name_duration_and_price_required`: the code is new and a service cannot be created without the three (a rental by dates needs no duration). `kind_cannot_change`: the `kind` sent is not the service's own. `external_id_taken`: something else of the location's catalog (a product, a class or a plan) already has that code. `rejected`: the business's own rules refused it; `detail` says why.
    reason: Literal["name_duration_and_price_required", "kind_cannot_change", "external_id_taken", "rejected"] | None
    # With `rejected`, why, in the workspace's language and as the panel says it. With `created` or `updated`, set only when the service was saved but could not be withdrawn or brought back: why `active` was left as it was. Null otherwise.
    detail: str | None


class _ServiceWriteRequired(TypedDict):
    # Your own code for the service. It decides which service is updated; a new code creates one.
    external_id: str


class ServiceWrite(_ServiceWriteRequired, total=False):
    # What a new service is: an appointment (the default) or something rented out, which one sent with `rental_terms` always is. A service never changes kind.
    kind: Literal["appointment", "rental"]
    # Required to create a service.
    name: str
    # Other names customers use for it; the WhatsApp assistant understands them and its search finds it by them. Up to 8, 40 characters each. The list replaces the one stored, without repeats or the name itself; send it empty to clear them. Left out, they stay as they are.
    alternate_names: List[str]
    description: str
    # How long a booking of it lasts. Required to create a service. A rental by dates (`rental_terms`) does not need it.
    duration_minutes: int
    # The list price, in the minor unit. Required to create a service. With `rental_terms`, it is the price of one period of its `unit`; the ones in `other_rates` have their own.
    price: ServiceWritePrice
    # Set to rent it by dates instead of by the hour: a cabin, a car. The object replaces the terms the rental had, except `other_rates`, which stay when they are left out. `null` goes back to renting it by the hour and needs `duration_minutes`. Left out, nothing changes. Bookings already made stay as they are.
    rental_terms: RentalTermsWrite | None
    # `false` withdraws the service: it can no longer be booked, and its history stays. `true` brings it back.
    active: bool
    # Whether a booking must say who attends it. The location needs at least one professional for it.
    requires_professional: bool
    # What the business asks ahead to hold a time of this service.
    prepayment: ServiceWritePrepayment


class ServiceWritePrice(TypedDict):
    """The list price, in the minor unit. Required to create a service. With `rental_terms`, it is the price of one period of its `unit`; the ones in `other_rates` have their own."""

    amount: int
    # Must be the workspace's currency.
    currency: str


class _ServiceWritePrepaymentRequired(TypedDict):
    # What a booking must pay ahead: nothing, a deposit, or the full price. Asking for money ahead needs a way to collect it online.
    requirement: Literal["none", "deposit", "full"]


class ServiceWritePrepayment(_ServiceWritePrepaymentRequired, total=False):
    """What the business asks ahead to hold a time of this service."""

    # The deposit, when `requirement` is `deposit`.
    deposit: ServiceWritePrepaymentDeposit


class ServiceWritePrepaymentDeposit(TypedDict):
    """The deposit, when `requirement` is `deposit`."""

    amount: int
    # Must be the workspace's currency.
    currency: str


class StockAdjustment(TypedDict):
    """One change of a product's count, said by difference."""

    id: str
    object: Literal["stock_adjustment"]
    product_id: str
    location_id: str
    # Your own id for the adjustment, when you sent one.
    external_id: str | None
    # Units that came in (positive) or went out (negative).
    delta: int
    # The product's count right after it.
    stock: int
    reason: Literal["received", "sold_elsewhere", "damaged", "correction", "count"]
    note: str | None
    # Who made it: an API key, or someone of the team from the panel.
    source: Literal["api", "panel"]
    # A moment in UTC, in ISO 8601.
    created_at: str


class StockAdjustmentList(TypedDict):
    object: Literal["list"]
    data: List[StockAdjustment]
    # Send it as `cursor` to read the next page. Null on the last page.
    next_cursor: str | None


class SurveyResponse(TypedDict):
    """A customer's answer to a satisfaction survey."""

    id: str
    object: Literal["survey_response"]
    location_id: str
    # `service` asks how a visit or an order went; `agent` asks whether chatting with the assistant helped.
    kind: Literal["service", "agent"]
    # What the customer tapped: `great`, `good` or `poor` for a `service` survey; `helpful` or `unhelpful` for an `agent` one.
    rating: Literal["great", "good", "poor", "helpful", "unhelpful"]
    # What they wrote after rating, when they did.
    comment: str | None
    # What the question named, as the customer read it.
    subject: str | None
    customer: SurveyResponseCustomer | None
    # What the survey asked about: one entry per visit or order it covered. Empty for an `agent` survey.
    about: List[SurveyResponseAboutItem]
    # The conversation the customer answered in.
    conversation_id: str | None
    # A moment in UTC, in ISO 8601.
    asked_at: str
    # A moment in UTC, in ISO 8601.
    responded_at: str


class SurveyResponseCustomer(TypedDict):
    id: str
    external_id: str | None
    name: str | None
    phone: str | None


class SurveyResponseAboutItem(TypedDict):
    type: Literal["booking", "rental", "class", "order"]
    # The booking or rental it is about.
    booking_id: str | None
    # The class enrollment it is about.
    enrollment_id: str | None
    # The order it is about.
    order_id: str | None
    service: SurveyResponseAboutItemService | None
    professional: SurveyResponseAboutItemProfessional | None
    # When the visit ended or the order was delivered.
    ended_at: str


class SurveyResponseAboutItemService(TypedDict):
    id: str
    name: str


class SurveyResponseAboutItemProfessional(TypedDict):
    id: str
    name: str


class SurveyResponseList(TypedDict):
    object: Literal["list"]
    data: List[SurveyResponse]
    # Send it as `cursor` to read the next page. Null on the last page.
    next_cursor: str | None


class TableAvailability(TypedDict):
    """When a group gets a table on a day."""

    object: Literal["table_availability"]
    location_id: str
    # The day, as `YYYY-MM-DD` in the location's time zone.
    date: str
    guests: int
    # The time zone the location keeps its hours in.
    timezone: str
    # The day's times. Empty when the location is closed.
    times: List[TableAvailabilityTimesItem]


class TableAvailabilityTimesItem(TypedDict):
    # A moment in UTC, in ISO 8601.
    starts_at: str
    # The same, on the location's clock.
    time: str
    # Whether a table for them is free and a customer may still reserve that time.
    available: bool


class TableBill(TypedDict):
    """What the people at a table owe, from when they sit until they leave."""

    id: str
    object: Literal["table_bill"]
    location_id: str
    # `open` while people are at the table; `closed` once it was freed.
    status: Literal["open", "closed"]
    # Where they sit. Null for a bill at no table, as one kept at the bar.
    table: TableBillTable | None
    # Who it is for, when it was opened at no table. It stays once they sit down.
    name: str | None
    # People at the table. Null until someone says.
    guests: int | None
    # Of them, those who pay no cover charge, such as children.
    exempt_guests: int
    # Who serves it, the first one first.
    waiters: List[TableBillWaitersItem]
    # The orders on it, oldest first, without the cancelled ones. Read one's items with `GET /orders/{id}`.
    orders: List[TableBillOrdersItem]
    # The discount code all its orders are priced with.
    discount_code: str | None
    # What its orders add up to, cover charge included.
    total: Money
    # What was collected of it, less what was given back.
    paid: Money
    # What is still owed.
    balance: Money
    # What was left as a tip. It is never part of `total`.
    tips: Money
    # They asked for someone at the table, and for what. Null once attended.
    call: TableBillCall | None
    # When they asked for the bill.
    bill_requested_at: str | None
    # A moment in UTC, in ISO 8601.
    opened_at: str
    closed_at: str | None
    # A moment in UTC, in ISO 8601.
    created_at: str
    # When the bill itself last changed. Its orders and their payments keep their own.
    updated_at: str


class TableBillTable(TypedDict):
    id: str
    name: str


class TableBillWaitersItem(TypedDict):
    id: str
    name: str


class TableBillOrdersItem(TypedDict):
    id: str
    reference: str
    total: Money
    balance: Money


class TableBillCall(TypedDict):
    # A moment in UTC, in ISO 8601.
    requested_at: str
    reason: str


class TableBillCreate(TypedDict, total=False):
    # The table, from `GET /tables`. Leave it out and send `name` for a bill at no table.
    table_id: str
    # Who a bill at no table is for, as one kept at the bar. It has at least one letter. `moveTableBill` takes it to a table once they sit down.
    name: str
    # People at the table, whom the cover charge counts.
    guests: int
    # Of them, those who pay no cover charge.
    exempt_guests: int
    # Who serves it, from `waiters` of `GET /dining-settings`.
    waiter_ids: List[str]


class TableBillList(TypedDict):
    object: Literal["list"]
    data: List[TableBill]
    # Send it as `cursor` to read the next page. Null on the last page.
    next_cursor: str | None


class TableBillMove(TypedDict):
    # Where they sit now. A table with an open bill of its own joins it.
    table_id: str


class _TableBillOrderRequired(TypedDict):
    items: List[TableBillOrderItemsItem]


class TableBillOrder(_TableBillOrderRequired, total=False):
    # Your own id for the order. Sending the same one again places nothing new and answers with the order already placed, so a retry is safe.
    external_id: str
    # Who orders: the customer's `id`, or `ext:` followed by your `external_id`. Left out, nobody in particular.
    customer_id: str
    # For the kitchen, about the whole order.
    notes: str


class _TableBillOrderItemsItemRequired(TypedDict):
    # The product's `id`, or `ext:` followed by your `external_id`.
    product_id: str
    quantity: int


class TableBillOrderItemsItem(_TableBillOrderItemsItemRequired, total=False):
    notes: str
    # The answers to the product's `options`. An option left unanswered takes its default; a required one without a default must be answered.
    answers: List[TableBillOrderItemsItemAnswersItem]


class _TableBillOrderItemsItemAnswersItemRequired(TypedDict):
    # The `id` of an answer of one of the product's `options`.
    answer_id: str


class TableBillOrderItemsItemAnswersItem(_TableBillOrderItemsItemAnswersItemRequired, total=False):
    # How many units of the line take it. Left out, all of them.
    quantity: int


class _TableBillPaymentRequired(TypedDict):
    # How it was paid.
    method: Literal["cash", "bank_transfer", "card", "other"]


class TableBillPayment(_TableBillPaymentRequired, total=False):
    # What was collected, without the tip. Left out, it is everything the bill still owes. It pays the oldest orders first.
    amount: TableBillPaymentAmount
    # What they left on top, kept apart from the sale.
    tip: TableBillPaymentTip
    # `true` frees the table once nothing is owed. Left out, it stays open.
    close: bool
    # Your id for the payment. Sending the same one again records nothing new, so a retry is safe.
    external_id: str
    note: str


class TableBillPaymentAmount(TypedDict):
    """What was collected, without the tip. Left out, it is everything the bill still owes. It pays the oldest orders first."""

    amount: int
    currency: str


class _TableBillPaymentTipRequired(TypedDict):
    amount: TableBillPaymentTipAmount


class TableBillPaymentTip(_TableBillPaymentTipRequired, total=False):
    """What they left on top, kept apart from the sale."""

    # How the tip was left. Left out, like the payment.
    method: Literal["cash", "bank_transfer", "card", "other"]
    # Whose it is, shared in equal parts. Left out, of who serves the table; with nobody serving, the whole team's.
    waiter_ids: List[str]


class TableBillPaymentTipAmount(TypedDict):
    amount: int
    currency: str


class TableBillUpdate(TypedDict, total=False):
    # People at the table now. Their cover charges are added to the bill or taken off it.
    guests: int
    # Of them, those who pay no cover charge.
    exempt_guests: int
    # Who serves it from now on, all of them.
    waiter_ids: List[str]
    # `true` tells the team the table asked for the bill; `false` that somebody took it.
    bill_requested: bool
    # Somebody went to the table that was calling.
    call_answered: Literal[True]


class TableReservation(TypedDict):
    """A table kept for a customer."""

    id: str
    object: Literal["table_reservation"]
    # Its number, as the business and the customer read it.
    reference: str
    # Your own id for it, when your system made it. Use it to address the reservation as `ext:<external_id>`.
    external_id: str | None
    location_id: str
    # `awaiting_deposit` waits for the customer to pay to keep the table, until `expires_at`; `confirmed` keeps it; `seated` arrived; `no_show` did not come; `canceled` will not happen.
    status: Literal["awaiting_deposit", "confirmed", "seated", "no_show", "canceled"]
    customer: TableReservationCustomer
    guests: int
    # A moment in UTC, in ISO 8601.
    starts_at: str
    # Until when the table is kept for them.
    ends_at: str
    # The table the team gave them. Null: any that is free when they come.
    table: TableReservationTable | None
    # The part of the room they asked for. Null: any.
    area: TableReservationArea | None
    notes: str | None
    # What they pay to keep the table, taken off their bill. Null when nothing was asked.
    deposit: TableReservationDeposit | None
    # The table bill opened when they sat down.
    bill_id: str | None
    # Where it came from: WhatsApp, the panel (`dashboard`) or this API, mostly.
    source: Literal["whatsapp", "dashboard", "counter", "import", "api", "system"]
    # Until when the deposit can be paid.
    expires_at: str | None
    seated_at: str | None
    no_show_at: str | None
    canceled_at: str | None
    # A moment in UTC, in ISO 8601.
    created_at: str
    # A moment in UTC, in ISO 8601.
    updated_at: str


class TableReservationCustomer(TypedDict):
    id: str
    external_id: str | None
    name: str | None
    phone: str | None


class TableReservationTable(TypedDict):
    id: str
    name: str


class TableReservationArea(TypedDict):
    id: str
    name: str


class TableReservationDeposit(TypedDict):
    total: Money
    # What the business collected and still keeps, online or by hand: everything collected less `refunded`.
    paid: Money
    # What was given back to the customer, of what they had paid.
    refunded: Money
    # What is still owed: `total` less everything collected, which is `paid` plus `refunded`, and never below 0. A refund does not reopen the debt: paid in full and then refunded in full, it reads `paid` 0, `refunded` the total and `balance` 0.
    balance: Money


class TableReservationCancel(TypedDict, total=False):
    # Whether the customer is told on WhatsApp. Left out, they are.
    notify_customer: bool


class _TableReservationCreateRequired(TypedDict):
    # Who it is for: the customer's `id`, or `ext:` followed by your `external_id`. Create the customer first with `PUT /customers/{id}`.
    customer_id: str
    # When they come, in ISO 8601: one of the times of `GET /table-availability`.
    starts_at: str
    guests: int


class TableReservationCreate(_TableReservationCreateRequired, total=False):
    # Your own id for the reservation. Sending the same one again makes nothing new and answers with the one already made, so a retry is safe.
    external_id: str
    # A table for them, from `GET /tables`. Left out, any that is free when they come.
    table_id: str
    # The part of the room they asked for, from `areas` of `GET /dining-settings`. Left out, any.
    area_id: str
    # What they asked for.
    notes: str
    # Whether the customer is told on WhatsApp. Left out, they are.
    notify_customer: bool
    # For a system the team operates: `true` reserves as the team can, over a full room, outside the hours and past what customers may reserve on their own. Left out, `false`.
    override_rules: bool


class TableReservationList(TypedDict):
    object: Literal["list"]
    data: List[TableReservation]
    # Send it as `cursor` to read the next page. Null on the last page.
    next_cursor: str | None


class _TableReservationSeatRequired(TypedDict):
    # The table they sit at.
    table_id: str


class TableReservationSeat(_TableReservationSeatRequired, total=False):
    # `true` sits them at a table that is taken, on its bill. Left out, a taken table is refused.
    join: bool


class TableReservationUpdate(TypedDict, total=False):
    # When they come now, in ISO 8601.
    starts_at: str
    guests: int
    # Another table for them; `null` leaves it for when they come.
    table_id: str | None
    # Another part of the room; `null` is any.
    area_id: str | None
    # What they asked for; `null` clears it.
    notes: str | None
    # Whether a customer whose time changed is told on WhatsApp. Left out, they are.
    notify_customer: bool
    # For a system the team operates: `true` reserves as the team can, over a full room, outside the hours and past what customers may reserve on their own. Left out, `false`.
    override_rules: bool


class WebhookDelivery(TypedDict):
    """One event on its way to one of your endpoints."""

    id: str
    object: Literal["webhook_delivery"]
    # The event it carries. Read it whole from the events feed by its `id`.
    event: WebhookDeliveryEvent
    # `delivered` once your endpoint answered with a 2xx; `pending` while it waits for its first try or for the next one after a failure; `failed` when every try failed and Wonkka gave up.
    status: Literal["pending", "delivered", "failed"]
    # How many times it was sent, the ones you asked for included. Wonkka tries at once and then, while the endpoint does not answer 2xx, after 1, 5 and 30 minutes and 2, 6 and 24 hours; a try you ask for uses none of those up.
    attempts: int
    # The HTTP status your endpoint answered the last try with. Null before the first try and when it could not be reached.
    response_status: int | None
    # Why the last try failed: `timeout` (no answer in 10 seconds), `unreachable`, `http_<status>`, `endpoint_disabled` or `event_gone` (there was nothing left to send). Null when it has not failed.
    error: str | None
    # When it is tried next. Null once it was delivered or given up.
    next_attempt_at: str | None
    delivered_at: str | None
    # A moment in UTC, in ISO 8601.
    created_at: str


class WebhookDeliveryEvent(TypedDict):
    """The event it carries. Read it whole from the events feed by its `id`."""

    id: str
    type: str


class WebhookDeliveryList(TypedDict):
    object: Literal["list"]
    data: List[WebhookDelivery]
    # Send it as `cursor` to read the next page. Null on the last page.
    next_cursor: str | None


class WebhookEndpoint(TypedDict):
    """A URL of yours that Wonkka sends the workspace's events to. An endpoint made through the API is switched off when the key or connection that made it is revoked."""

    id: str
    object: Literal["webhook_endpoint"]
    name: str
    url: str
    # The event types it hears about. Empty, for an endpoint made in the panel, is every event except `message.received` and `record.completed`.
    events: List[Literal["order.created", "order.updated", "order.overdue", "order_intake.updated", "product.created", "product.updated", "product.deleted", "product.stock_changed", "table_bill.opened", "table_bill.updated", "table_bill.closed", "table_reservation.created", "table_reservation.updated", "booking.created", "booking.updated", "class_session.created", "class_session.updated", "enrollment.created", "enrollment.updated", "enrollment.waitlist_offered", "membership.created", "membership.updated", "membership.payment_due", "membership.payment_paid", "membership.expired", "membership.plan_change_requested", "membership.renewal_requested", "check_in.created", "work_order.created", "work_order.updated", "asset.created", "asset.updated", "service.created", "service.updated", "professional.created", "professional.updated", "block.created", "block.deleted", "customer.created", "customer.updated", "record.completed", "conversation.handoff_requested", "conversation.resolved", "message.received", "survey.responded", "payment.created", "payment.paid", "payment.failed", "payment.expired", "payment.canceled", "payment.refunded", "payment.review_required", "payment.disputed", "invoice.issued", "credit_note.issued"]]
    # The location it is held to when a key held to one location made it: it then hears only that location's events and workspace-level ones. Null: every location.
    location_id: str | None
    # `active` receives events; `failing` did not answer the last ones and is still tried; `disabled` receives nothing, switched off by you or after failing for days.
    status: Literal["active", "failing", "disabled"]
    last_delivered_at: str | None
    failing_since: str | None
    # A moment in UTC, in ISO 8601.
    created_at: str


class _WebhookEndpointCreateRequired(TypedDict):
    # What you call it.
    name: str
    # A public `https` address of yours.
    url: str


class WebhookEndpointCreate(_WebhookEndpointCreateRequired, total=False):
    # The event types it hears about. The key must be able to read each one: an event needs the read scope of what it is about, and naming one the key cannot read answers `auth.insufficient_scope`. Empty is every event the key may read, written out in the answer's `events`, except `message.received` and `record.completed`, which have to be named.
    events: List[Literal["order.created", "order.updated", "order.overdue", "order_intake.updated", "product.created", "product.updated", "product.deleted", "product.stock_changed", "table_bill.opened", "table_bill.updated", "table_bill.closed", "table_reservation.created", "table_reservation.updated", "booking.created", "booking.updated", "class_session.created", "class_session.updated", "enrollment.created", "enrollment.updated", "enrollment.waitlist_offered", "membership.created", "membership.updated", "membership.payment_due", "membership.payment_paid", "membership.expired", "membership.plan_change_requested", "membership.renewal_requested", "check_in.created", "work_order.created", "work_order.updated", "asset.created", "asset.updated", "service.created", "service.updated", "professional.created", "professional.updated", "block.created", "block.deleted", "customer.created", "customer.updated", "record.completed", "conversation.handoff_requested", "conversation.resolved", "message.received", "survey.responded", "payment.created", "payment.paid", "payment.failed", "payment.expired", "payment.canceled", "payment.refunded", "payment.review_required", "payment.disputed", "invoice.issued", "credit_note.issued"]]


class WebhookEndpointCreated(TypedDict):
    """A new webhook endpoint, with its signing secret."""

    id: str
    object: Literal["webhook_endpoint"]
    name: str
    url: str
    # The event types it hears about. Empty, for an endpoint made in the panel, is every event except `message.received` and `record.completed`.
    events: List[Literal["order.created", "order.updated", "order.overdue", "order_intake.updated", "product.created", "product.updated", "product.deleted", "product.stock_changed", "table_bill.opened", "table_bill.updated", "table_bill.closed", "table_reservation.created", "table_reservation.updated", "booking.created", "booking.updated", "class_session.created", "class_session.updated", "enrollment.created", "enrollment.updated", "enrollment.waitlist_offered", "membership.created", "membership.updated", "membership.payment_due", "membership.payment_paid", "membership.expired", "membership.plan_change_requested", "membership.renewal_requested", "check_in.created", "work_order.created", "work_order.updated", "asset.created", "asset.updated", "service.created", "service.updated", "professional.created", "professional.updated", "block.created", "block.deleted", "customer.created", "customer.updated", "record.completed", "conversation.handoff_requested", "conversation.resolved", "message.received", "survey.responded", "payment.created", "payment.paid", "payment.failed", "payment.expired", "payment.canceled", "payment.refunded", "payment.review_required", "payment.disputed", "invoice.issued", "credit_note.issued"]]
    # The location it is held to when a key held to one location made it: it then hears only that location's events and workspace-level ones. Null: every location.
    location_id: str | None
    # `active` receives events; `failing` did not answer the last ones and is still tried; `disabled` receives nothing, switched off by you or after failing for days.
    status: Literal["active", "failing", "disabled"]
    last_delivered_at: str | None
    failing_since: str | None
    # A moment in UTC, in ISO 8601.
    created_at: str
    # What signs every event sent to the endpoint. It is shown this once: keep it to check each signature.
    secret: str


class WebhookEndpointDeleted(TypedDict):
    id: str
    object: Literal["webhook_endpoint"]
    deleted: Literal[True]


class WebhookEndpointList(TypedDict):
    object: Literal["list"]
    data: List[WebhookEndpoint]
    # Send it as `cursor` to read the next page. Null on the last page.
    next_cursor: str | None


class WebhookEndpointUpdate(TypedDict, total=False):
    # `false` switches it off; `true` switches it back on with a clean record.
    enabled: bool
    # The event types it hears about. The key must be able to read each one: an event needs the read scope of what it is about, and naming one the key cannot read answers `auth.insufficient_scope`. Empty is every event the key may read, written out in the answer's `events`, except `message.received` and `record.completed`, which have to be named.
    events: List[Literal["order.created", "order.updated", "order.overdue", "order_intake.updated", "product.created", "product.updated", "product.deleted", "product.stock_changed", "table_bill.opened", "table_bill.updated", "table_bill.closed", "table_reservation.created", "table_reservation.updated", "booking.created", "booking.updated", "class_session.created", "class_session.updated", "enrollment.created", "enrollment.updated", "enrollment.waitlist_offered", "membership.created", "membership.updated", "membership.payment_due", "membership.payment_paid", "membership.expired", "membership.plan_change_requested", "membership.renewal_requested", "check_in.created", "work_order.created", "work_order.updated", "asset.created", "asset.updated", "service.created", "service.updated", "professional.created", "professional.updated", "block.created", "block.deleted", "customer.created", "customer.updated", "record.completed", "conversation.handoff_requested", "conversation.resolved", "message.received", "survey.responded", "payment.created", "payment.paid", "payment.failed", "payment.expired", "payment.canceled", "payment.refunded", "payment.review_required", "payment.disputed", "invoice.issued", "credit_note.issued"]]


class WebhookTest(TypedDict):
    """How an endpoint answered a test event."""

    object: Literal["webhook_test"]
    # Whether your endpoint answered with a 2xx.
    delivered: bool
    # The HTTP status your endpoint answered. Null when it could not be reached in time.
    status: int | None


class WorkOrder(TypedDict):
    """What the business does to a customer's asset, from drop-off to pick-up: its stage on the board, its parts and labour, the customer's answers to its quote and what is paid."""

    id: str
    object: Literal["work_order"]
    reference: str
    location_id: str
    # `open` until it enters a `delivered` or `canceled` stage.
    status: Literal["open", "delivered", "canceled"]
    # The board column it is in.
    stage: WorkOrderStage
    # Goes up by one on every stage move. Send it to `POST /work-orders/{id}/move` so a move never overwrites a newer one.
    revision: int
    customer: WorkOrderCustomer
    asset: WorkOrderAsset
    # The booking it came with: the drop-off, or the visit to the customer.
    booking_id: str | None
    # The asset's reading at this visit.
    reading: int | None
    # What the customer said is wrong.
    problem: str | None
    diagnosis: str | None
    # When the business promised it would be ready.
    promised_at: str | None
    # Where its quote stands.
    quote: WorkOrderQuote
    items: List[WorkOrderItem]
    # Its money. It is collected and invoiced like an order: its payments name it in `pays`.
    totals: WorkOrderTotals
    operation_id: str
    # A moment in UTC, in ISO 8601.
    created_at: str
    # A moment in UTC, in ISO 8601.
    updated_at: str
    # A moment in UTC, in ISO 8601.
    stage_changed_at: str
    delivered_at: str | None
    canceled_at: str | None


class WorkOrderStage(TypedDict):
    """A column of a location's work order board."""

    id: str
    object: Literal["work_order_stage"]
    location_id: str
    name: str
    # What the stage means. `requested` holds what customers asked for in the chat until the team takes it, `ready` is the one with the work done (the customer is told to pick up, unless the team works at the customer's), `delivered` closes the work order and `canceled` closes it without the work.
    kind: Literal["requested", "received", "diagnosis", "quote", "in_progress", "waiting", "ready", "delivered", "canceled"]
    # Whether the customer is told on WhatsApp when a work order enters it.
    notifies_customer: bool
    # Its place on the board, from 0 on the left.
    position: int


class WorkOrderCustomer(TypedDict):
    id: str
    external_id: str | None
    name: str | None
    phone: str | None


class WorkOrderAsset(TypedDict):
    id: str
    title: str
    kind: str


class WorkOrderQuote(TypedDict):
    """Where its quote stands."""

    # `draft` before a quote is sent; then `sent`, `partial` while some items wait for an answer, and `answered`.
    status: Literal["draft", "sent", "partial", "answered"]
    # How many quotes were sent. 0 before the first.
    revision: int
    sent_at: str | None
    answered_at: str | None


class WorkOrderTotals(TypedDict):
    """Its money. It is collected and invoiced like an order: its payments name it in `pays`."""

    # What the customer approved: what is charged.
    approved: Money
    pending: Money
    declined: Money
    paid: Money
    # What is left to pay of `approved`.
    balance: Money


class _WorkOrderCreateRequired(TypedDict):
    # Who brought it: the customer's `id`, or `ext:` followed by your `external_id`.
    customer_id: str


class WorkOrderCreate(_WorkOrderCreateRequired, total=False):
    """Send `asset_id` or `asset`, one of them."""

    # The location it is for. Required only when the workspace has several locations and the API key is not limited to one.
    location_id: str
    # One of the customer's assets. Send it or `asset`.
    asset_id: str
    # An asset the customer brings for the first time: it is created with the work order.
    asset: WorkOrderCreateAsset
    problem: str | None
    reading: int | None
    promised_at: str | None
    # The drop-off booking it comes from.
    booking_id: str | None


class _WorkOrderCreateAssetRequired(TypedDict):
    kind_id: str
    # Its values, by the `id` of each field of its kind. Fields the kind does not have are left out.
    values: Dict[str, Any]


class WorkOrderCreateAsset(_WorkOrderCreateAssetRequired, total=False):
    """An asset the customer brings for the first time: it is created with the work order."""

    notes: str | None


class WorkOrderDecisions(TypedDict, total=False):
    """The customer's answers the team heard another way (in person, on a call), by item `id`."""

    approve: List[str]
    decline: List[str]
    # Items to ask about again.
    pending: List[str]


class WorkOrderItem(TypedDict):
    """A part or labour line."""

    id: str
    # A `part` is a product; `labour` is a service.
    kind: Literal["part", "labour"]
    # The product or service of the catalog it is, when it is one. A part that counts stock leaves it when the work order is delivered.
    product_id: str | None
    name: str
    quantity: int
    unit_price: Money
    total: Money
    # The customer's answer. Only `approved` items are charged; one changed after its quote went out is `pending` again.
    decision: Literal["pending", "approved", "declined"]
    # Who answered: the customer on WhatsApp, or the team for them.
    decided_by: Literal["customer", "team"] | None
    decided_at: str | None
    # The quote it was sent in. Null until it is.
    quote_revision: int | None


class _WorkOrderItemCreateRequired(TypedDict):
    kind: Literal["part", "labour"]
    name: str
    quantity: int
    # In the currency's minor unit.
    unit_price: int


class WorkOrderItemCreate(_WorkOrderItemCreateRequired, total=False):
    # The product (a part) or service (labour) of the catalog. Left out or null: a line written freely.
    product_id: str | None


class WorkOrderItemDelete(TypedDict):
    item_id: str


class _WorkOrderItemUpdateRequired(TypedDict):
    item_id: str
    kind: Literal["part", "labour"]
    name: str
    quantity: int
    # In the currency's minor unit.
    unit_price: int


class WorkOrderItemUpdate(_WorkOrderItemUpdateRequired, total=False):
    """The whole line as it should be. Changing its name, quantity or price after its quote went out makes it `pending` again."""

    # The product (a part) or service (labour) of the catalog. Left out or null: a line written freely.
    product_id: str | None


class WorkOrderList(TypedDict):
    object: Literal["list"]
    data: List[WorkOrder]
    # Send it as `cursor` to read the next page. Null on the last page.
    next_cursor: str | None


class _WorkOrderMoveRequired(TypedDict):
    stage_id: str


class WorkOrderMove(_WorkOrderMoveRequired, total=False):
    # The `revision` you read. When the work order moved since, nothing changes and the answer is `work_order.stale`. Left out: it moves whatever happened before.
    revision: int
    # `false` keeps the customer from being told, even when the stage notifies.
    notify_customer: bool


class _WorkOrderPaymentRequired(TypedDict):
    # How the customer paid.
    method: Literal["cash", "bank_transfer", "card", "other"]


class WorkOrderPayment(_WorkOrderPaymentRequired, total=False):
    # What was collected. Left out, it is everything the work order still owes.
    amount: WorkOrderPaymentAmount
    # Your id for the payment. Sending the same one again records nothing new, so a retry is safe.
    external_id: str
    note: str
    # Whether the customer gets the receipt on WhatsApp. Left out, the business's own rule decides.
    notify_customer: bool


class WorkOrderPaymentAmount(TypedDict):
    """What was collected. Left out, it is everything the work order still owes."""

    amount: int
    currency: str


class WorkOrderStageList(TypedDict):
    object: Literal["list"]
    data: List[WorkOrderStage]
    # Send it as `cursor` to read the next page. Null on the last page.
    next_cursor: str | None


class WorkOrderUpdate(TypedDict, total=False):
    """A field left out keeps its value and `null` clears it."""

    problem: str | None
    diagnosis: str | None
    reading: int | None
    promised_at: str | None


class DeleteProductBody(TypedDict):
    pass


class CancelGiftCardBody(TypedDict):
    pass


class CancelRecordRequestBody(TypedDict):
    pass


class HoldConversationBody(TypedDict):
    pass


class ReleaseConversationBody(TypedDict):
    pass


class ResolveConversationBody(TypedDict):
    pass


class DeleteBlockBody(TypedDict):
    pass


class DeleteHoursChangeBody(TypedDict):
    pass


class ResumeMembershipBody(TypedDict):
    pass


class CancelPaymentRequestBody(TypedDict):
    pass


class CancelLiveChargeBody(TypedDict):
    pass


class CloseTableBillBody(TypedDict):
    pass


class MarkTableReservationNoShowBody(TypedDict):
    pass


class SendWorkOrderQuoteBody(TypedDict):
    pass


class DeleteWebhookEndpointBody(TypedDict):
    pass


class SendTestWebhookBody(TypedDict):
    pass


class RetryWebhookDeliveryBody(TypedDict):
    pass


class _Account:
    def __init__(self, client: Client) -> None:
        self._client = client

    def retrieve(self) -> Account:
        """Retrieve the account."""
        return self._client.request("GET", "/account")


class _Locations:
    def __init__(self, client: Client) -> None:
        self._client = client

    def list(self, *, limit: Optional[int] = None, cursor: Optional[str] = None) -> LocationList:
        """List locations."""
        return self._client.request("GET", "/locations", query={"limit": limit, "cursor": cursor})


class _Products:
    def __init__(self, client: Client) -> None:
        self._client = client

    def list(self, *, limit: Optional[int] = None, cursor: Optional[str] = None, location_id: Optional[str] = None, active: Optional[bool] = None, updated_after: Optional[str] = None, category_id: Optional[str] = None, kind: Optional[Literal["item", "family", "bundle"]] = None, parent_id: Optional[str] = None) -> ProductList:
        """List products."""
        return self._client.request("GET", "/products", query={"limit": limit, "cursor": cursor, "location_id": location_id, "active": active, "updated_after": updated_after, "category_id": category_id, "kind": kind, "parent_id": parent_id})

    def retrieve(self, id: str, *, location_id: Optional[str] = None) -> Product:
        """Retrieve a product."""
        return self._client.request("GET", "/products/" + path_id(id), query={"location_id": location_id})

    def sync(self, body: ProductSyncRequest, *, location_id: Optional[str] = None) -> ProductSync:
        """Sync products."""
        return self._client.request("POST", "/products/batch", body=body, query={"location_id": location_id})

    def delete(self, id: str, body: DeleteProductBody, *, location_id: Optional[str] = None) -> ProductDeleted:
        """Delete a product."""
        return self._client.request("POST", "/products/" + path_id(id) + "/delete", body=body, query={"location_id": location_id})

    def adjust_stock(self, id: str, body: ProductStockAdjustRequest, *, location_id: Optional[str] = None) -> Product:
        """Adjust a product's stock."""
        return self._client.request("POST", "/products/" + path_id(id) + "/stock", body=body, query={"location_id": location_id})

    def list_stock_adjustments(self, id: str, *, limit: Optional[int] = None, cursor: Optional[str] = None, location_id: Optional[str] = None) -> StockAdjustmentList:
        """List a product's stock adjustments."""
        return self._client.request("GET", "/products/" + path_id(id) + "/stock-adjustments", query={"limit": limit, "cursor": cursor, "location_id": location_id})

    def set_availability(self, body: ProductAvailabilityRequest, *, location_id: Optional[str] = None) -> ProductAvailabilityList:
        """Mark products as sold out or available."""
        return self._client.request("POST", "/products/availability", body=body, query={"location_id": location_id})

    def set_option_answers_availability(self, body: OptionAnswerAvailabilityRequest, *, location_id: Optional[str] = None) -> OptionAnswerAvailabilityList:
        """Mark option answers sold out or back."""
        return self._client.request("POST", "/product-options/availability", body=body, query={"location_id": location_id})

    def sync_options(self, id: str, body: ProductOptionsSyncRequest, *, location_id: Optional[str] = None) -> Product:
        """Sync a product's options."""
        return self._client.request("PUT", "/products/" + path_id(id) + "/options", body=body, query={"location_id": location_id})

    def list_categories(self, *, limit: Optional[int] = None, cursor: Optional[str] = None, location_id: Optional[str] = None) -> CategoryList:
        """List categories."""
        return self._client.request("GET", "/categories", query={"limit": limit, "cursor": cursor, "location_id": location_id})


class _Discounts:
    def __init__(self, client: Client) -> None:
        self._client = client

    def list_promotions(self, *, limit: Optional[int] = None, cursor: Optional[str] = None, location_id: Optional[str] = None) -> PromotionList:
        """List promotions."""
        return self._client.request("GET", "/promotions", query={"limit": limit, "cursor": cursor, "location_id": location_id})

    def list_codes(self, *, limit: Optional[int] = None, cursor: Optional[str] = None, location_id: Optional[str] = None) -> DiscountCodeList:
        """List discount codes."""
        return self._client.request("GET", "/discount-codes", query={"limit": limit, "cursor": cursor, "location_id": location_id})

    def create_code(self, body: DiscountCodeCreate, *, location_id: Optional[str] = None) -> DiscountCode:
        """Create a discount code."""
        return self._client.request("POST", "/discount-codes", body=body, query={"location_id": location_id})

    def validate_code(self, body: DiscountCodeValidate, *, location_id: Optional[str] = None) -> DiscountCodeValidation:
        """Check a discount code."""
        return self._client.request("POST", "/discount-codes/validate", body=body, query={"location_id": location_id})

    def list_loyalty_programs(self, *, limit: Optional[int] = None, cursor: Optional[str] = None, location_id: Optional[str] = None) -> LoyaltyProgramList:
        """List loyalty cards."""
        return self._client.request("GET", "/loyalty-programs", query={"limit": limit, "cursor": cursor, "location_id": location_id})

    def retrieve_customer_loyalty(self, id: str, *, location_id: Optional[str] = None) -> CustomerLoyalty:
        """Retrieve a customer's loyalty cards."""
        return self._client.request("GET", "/customers/" + path_id(id) + "/loyalty", query={"location_id": location_id})

    def list_gift_cards(self, *, limit: Optional[int] = None, cursor: Optional[str] = None, location_id: Optional[str] = None, customer_id: Optional[str] = None) -> GiftCardList:
        """List gift cards."""
        return self._client.request("GET", "/gift-cards", query={"limit": limit, "cursor": cursor, "location_id": location_id, "customer_id": customer_id})

    def retrieve_gift_card(self, id: str) -> GiftCard:
        """Retrieve a gift card."""
        return self._client.request("GET", "/gift-cards/" + path_id(id))

    def create_gift_card(self, body: GiftCardCreate, *, location_id: Optional[str] = None) -> GiftCard:
        """Sell a gift card."""
        return self._client.request("POST", "/gift-cards", body=body, query={"location_id": location_id})

    def cancel_gift_card(self, id: str, body: CancelGiftCardBody) -> GiftCard:
        """Cancel a gift card."""
        return self._client.request("POST", "/gift-cards/" + path_id(id) + "/cancel", body=body)


class _Customers:
    def __init__(self, client: Client) -> None:
        self._client = client

    def list(self, *, limit: Optional[int] = None, cursor: Optional[str] = None, phone: Optional[str] = None, email: Optional[str] = None, document_number: Optional[str] = None, external_id: Optional[str] = None, updated_after: Optional[str] = None, query: Optional[str] = None) -> CustomerList:
        """List customers."""
        return self._client.request("GET", "/customers", query={"limit": limit, "cursor": cursor, "phone": phone, "email": email, "document_number": document_number, "external_id": external_id, "updated_after": updated_after, "query": query})

    def retrieve(self, id: str) -> Customer:
        """Retrieve a customer."""
        return self._client.request("GET", "/customers/" + path_id(id))

    def sync(self, id: str, body: CustomerWrite, *, location_id: Optional[str] = None) -> Customer:
        """Create or update a customer."""
        return self._client.request("PUT", "/customers/" + path_id(id), body=body, query={"location_id": location_id})

    def retrieve_insights(self, id: str, *, location_id: Optional[str] = None) -> CustomerInsights:
        """Retrieve a customer's insights."""
        return self._client.request("GET", "/customers/" + path_id(id) + "/insights", query={"location_id": location_id})

    def retrieve_notes(self, id: str) -> CustomerNotes:
        """Retrieve a customer's notes."""
        return self._client.request("GET", "/customers/" + path_id(id) + "/notes")

    def update_notes(self, id: str, body: CustomerNotesWrite) -> CustomerNotes:
        """Replace a customer's notes."""
        return self._client.request("PUT", "/customers/" + path_id(id) + "/notes", body=body)


class _Records:
    def __init__(self, client: Client) -> None:
        self._client = client

    def list_types(self, *, limit: Optional[int] = None, cursor: Optional[str] = None, location_id: Optional[str] = None) -> RecordTypeList:
        """List record types."""
        return self._client.request("GET", "/record-types", query={"limit": limit, "cursor": cursor, "location_id": location_id})

    def retrieve_customer_standing(self, id: str, *, location_id: Optional[str] = None, attendee_name: Optional[str] = None) -> CustomerRecordStanding:
        """Retrieve how a customer stands with their records."""
        return self._client.request("GET", "/customers/" + path_id(id) + "/record-standing", query={"location_id": location_id, "attendee_name": attendee_name})

    def list_customer(self, id: str, *, limit: Optional[int] = None, cursor: Optional[str] = None, location_id: Optional[str] = None, record_type_id: Optional[str] = None) -> CustomerRecordList:
        """List a customer's records."""
        return self._client.request("GET", "/customers/" + path_id(id) + "/records", query={"limit": limit, "cursor": cursor, "location_id": location_id, "record_type_id": record_type_id})

    def create_request(self, body: RecordRequestCreate, *, location_id: Optional[str] = None) -> RecordRequest:
        """Ask a customer for a record."""
        return self._client.request("POST", "/record-requests", body=body, query={"location_id": location_id})

    def cancel_request(self, id: str, body: CancelRecordRequestBody) -> RecordRequest:
        """Cancel a record request."""
        return self._client.request("POST", "/record-requests/" + path_id(id) + "/cancel", body=body)


class _Conversations:
    def __init__(self, client: Client) -> None:
        self._client = client

    def list(self, *, limit: Optional[int] = None, cursor: Optional[str] = None, location_id: Optional[str] = None, state: Optional[Literal["open", "resolved"]] = None, needs_attention: Optional[bool] = None, unread: Optional[bool] = None, customer_id: Optional[str] = None, phone: Optional[str] = None, label_id: Optional[str] = None, query: Optional[str] = None) -> ConversationList:
        """List conversations."""
        return self._client.request("GET", "/conversations", query={"limit": limit, "cursor": cursor, "location_id": location_id, "state": state, "needs_attention": needs_attention, "unread": unread, "customer_id": customer_id, "phone": phone, "label_id": label_id, "query": query})

    def retrieve(self, id: str) -> Conversation:
        """Retrieve a conversation."""
        return self._client.request("GET", "/conversations/" + path_id(id))

    def list_messages(self, id: str, *, limit: Optional[int] = None, cursor: Optional[str] = None) -> MessageList:
        """List a conversation's messages."""
        return self._client.request("GET", "/conversations/" + path_id(id) + "/messages", query={"limit": limit, "cursor": cursor})

    def send_message(self, id: str, body: MessageSend) -> Message:
        """Send a message."""
        return self._client.request("POST", "/conversations/" + path_id(id) + "/messages", body=body)

    def hold(self, id: str, body: HoldConversationBody) -> Conversation:
        """Take a conversation."""
        return self._client.request("POST", "/conversations/" + path_id(id) + "/hold", body=body)

    def release(self, id: str, body: ReleaseConversationBody) -> Conversation:
        """Give a conversation back."""
        return self._client.request("POST", "/conversations/" + path_id(id) + "/release", body=body)

    def resolve(self, id: str, body: ResolveConversationBody) -> Conversation:
        """Resolve a conversation."""
        return self._client.request("POST", "/conversations/" + path_id(id) + "/resolve", body=body)


class _Surveys:
    def __init__(self, client: Client) -> None:
        self._client = client

    def list_responses(self, *, limit: Optional[int] = None, cursor: Optional[str] = None, location_id: Optional[str] = None, kind: Optional[Literal["service", "agent"]] = None, rating: Optional[Literal["great", "good", "poor", "helpful", "unhelpful"]] = None, customer_id: Optional[str] = None, responded_after: Optional[str] = None) -> SurveyResponseList:
        """List survey responses."""
        return self._client.request("GET", "/survey-responses", query={"limit": limit, "cursor": cursor, "location_id": location_id, "kind": kind, "rating": rating, "customer_id": customer_id, "responded_after": responded_after})


class _Assistant:
    def __init__(self, client: Client) -> None:
        self._client = client

    def retrieve_knowledge(self, *, location_id: Optional[str] = None) -> AssistantKnowledge:
        """Retrieve the assistant's knowledge."""
        return self._client.request("GET", "/assistant/knowledge", query={"location_id": location_id})

    def update_knowledge(self, body: AssistantKnowledgeWrite, *, location_id: Optional[str] = None) -> AssistantKnowledge:
        """Update the assistant's knowledge."""
        return self._client.request("PUT", "/assistant/knowledge", body=body, query={"location_id": location_id})


class _Orders:
    def __init__(self, client: Client) -> None:
        self._client = client

    def list(self, *, limit: Optional[int] = None, cursor: Optional[str] = None, location_id: Optional[str] = None, status: Optional[Literal["pending_payment", "confirmed", "completed", "canceled", "expired"]] = None, created_after: Optional[str] = None, created_before: Optional[str] = None, updated_after: Optional[str] = None, customer_id: Optional[str] = None, external_id: Optional[str] = None) -> OrderList:
        """List orders."""
        return self._client.request("GET", "/orders", query={"limit": limit, "cursor": cursor, "location_id": location_id, "status": status, "created_after": created_after, "created_before": created_before, "updated_after": updated_after, "customer_id": customer_id, "external_id": external_id})

    def retrieve(self, id: str) -> Order:
        """Retrieve an order."""
        return self._client.request("GET", "/orders/" + path_id(id))

    def create(self, body: OrderCreate, *, location_id: Optional[str] = None) -> Order:
        """Create an order."""
        return self._client.request("POST", "/orders", body=body, query={"location_id": location_id})

    def retrieve_delivery_options(self, *, location_id: Optional[str] = None, date: Optional[str] = None, zone_id: Optional[str] = None) -> DeliveryOptions:
        """Retrieve delivery options."""
        return self._client.request("GET", "/delivery-options", query={"location_id": location_id, "date": date, "zone_id": zone_id})

    def progress(self, id: str, body: OrderProgress) -> Order:
        """Move an order forward."""
        return self._client.request("POST", "/orders/" + path_id(id) + "/progress", body=body)

    def cancel(self, id: str, body: OrderCancel) -> Order:
        """Cancel an order."""
        return self._client.request("POST", "/orders/" + path_id(id) + "/cancel", body=body)

    def update(self, id: str, body: OrderUpdate) -> OrderChange:
        """Change an order."""
        return self._client.request("PUT", "/orders/" + path_id(id), body=body)

    def record_payment(self, id: str, body: OrderPayment) -> Order:
        """Record a payment collected elsewhere."""
        return self._client.request("POST", "/orders/" + path_id(id) + "/payments", body=body)

    def quote(self, body: OrderCreate, *, location_id: Optional[str] = None) -> OrderQuote:
        """Quote an order."""
        return self._client.request("POST", "/orders/quote", body=body, query={"location_id": location_id})

    def retrieve_settings(self, *, location_id: Optional[str] = None) -> OrderSettings:
        """Retrieve order settings."""
        return self._client.request("GET", "/order-settings", query={"location_id": location_id})

    def reschedule(self, id: str, body: OrderReschedule) -> Order:
        """Reschedule an order."""
        return self._client.request("POST", "/orders/" + path_id(id) + "/reschedule", body=body)

    def delay(self, id: str, body: OrderDelay) -> Order:
        """Announce a delay."""
        return self._client.request("POST", "/orders/" + path_id(id) + "/delay", body=body)

    def list_quotes(self, *, limit: Optional[int] = None, cursor: Optional[str] = None, location_id: Optional[str] = None, customer_id: Optional[str] = None, created_after: Optional[str] = None) -> QuoteList:
        """List quotes."""
        return self._client.request("GET", "/quotes", query={"limit": limit, "cursor": cursor, "location_id": location_id, "customer_id": customer_id, "created_after": created_after})

    def retrieve_quote(self, id: str) -> Quote:
        """Retrieve a quote."""
        return self._client.request("GET", "/quotes/" + path_id(id))


class _Bookings:
    def __init__(self, client: Client) -> None:
        self._client = client

    def list(self, *, limit: Optional[int] = None, cursor: Optional[str] = None, location_id: Optional[str] = None, status: Optional[Literal["pending_payment", "confirmed", "completed", "canceled", "expired"]] = None, starts_after: Optional[str] = None, starts_before: Optional[str] = None, updated_after: Optional[str] = None, customer_id: Optional[str] = None, professional_id: Optional[str] = None, service_id: Optional[str] = None, sort: Optional[Literal["created_at", "starts_at"]] = None) -> BookingList:
        """List bookings."""
        return self._client.request("GET", "/bookings", query={"limit": limit, "cursor": cursor, "location_id": location_id, "status": status, "starts_after": starts_after, "starts_before": starts_before, "updated_after": updated_after, "customer_id": customer_id, "professional_id": professional_id, "service_id": service_id, "sort": sort})

    def retrieve(self, id: str) -> Booking:
        """Retrieve a booking."""
        return self._client.request("GET", "/bookings/" + path_id(id))

    def create(self, body: BookingCreate, *, location_id: Optional[str] = None) -> Booking:
        """Create a booking."""
        return self._client.request("POST", "/bookings", body=body, query={"location_id": location_id})

    def cancel(self, id: str, body: BookingCancel) -> Booking:
        """Cancel a booking."""
        return self._client.request("POST", "/bookings/" + path_id(id) + "/cancel", body=body)

    def create_group(self, body: BookingGroupCreate, *, location_id: Optional[str] = None) -> BookingGroup:
        """Create several bookings."""
        return self._client.request("POST", "/booking-groups", body=body, query={"location_id": location_id})

    def preview_repeat(self, id: str, body: BookingRepeatPreviewCreate) -> BookingRepeatPreview:
        """Preview repeating a booking."""
        return self._client.request("POST", "/bookings/" + path_id(id) + "/repeat/preview", body=body)

    def repeat(self, id: str, body: BookingRepeatCreate) -> BookingRepeat:
        """Repeat a booking."""
        return self._client.request("POST", "/bookings/" + path_id(id) + "/repeat", body=body)

    def reschedule(self, id: str, body: BookingReschedule) -> Booking:
        """Reschedule a booking."""
        return self._client.request("POST", "/bookings/" + path_id(id) + "/reschedule", body=body)

    def retrieve_rental_extension(self, id: str) -> RentalExtension:
        """Retrieve how long a rental can be kept."""
        return self._client.request("GET", "/bookings/" + path_id(id) + "/extension")

    def extend_rental(self, id: str, body: RentalExtend) -> Booking:
        """Extend a rental."""
        return self._client.request("POST", "/bookings/" + path_id(id) + "/extend", body=body)

    def mark_attendance(self, id: str, body: BookingAttendance) -> Booking:
        """Mark a booking's attendance."""
        return self._client.request("POST", "/bookings/" + path_id(id) + "/attendance", body=body)

    def retrieve_settings(self, *, location_id: Optional[str] = None) -> BookingSettings:
        """Retrieve the booking rules."""
        return self._client.request("GET", "/booking-settings", query={"location_id": location_id})

    def list_blocks(self, *, limit: Optional[int] = None, cursor: Optional[str] = None, location_id: Optional[str] = None, ends_after: Optional[str] = None, starts_before: Optional[str] = None, professional_id: Optional[str] = None, resource_id: Optional[str] = None) -> BlockList:
        """List blocks."""
        return self._client.request("GET", "/blocks", query={"limit": limit, "cursor": cursor, "location_id": location_id, "ends_after": ends_after, "starts_before": starts_before, "professional_id": professional_id, "resource_id": resource_id})

    def create_block(self, body: BlockCreate, *, location_id: Optional[str] = None) -> Block:
        """Create a block."""
        return self._client.request("POST", "/blocks", body=body, query={"location_id": location_id})

    def delete_block(self, id: str, body: DeleteBlockBody) -> BlockDeleted:
        """Delete a block."""
        return self._client.request("POST", "/blocks/" + path_id(id) + "/delete", body=body)

    def list_hours_changes(self, *, limit: Optional[int] = None, cursor: Optional[str] = None, location_id: Optional[str] = None, professional_id: Optional[str] = None) -> HoursChangeList:
        """List hours changes."""
        return self._client.request("GET", "/hours-changes", query={"limit": limit, "cursor": cursor, "location_id": location_id, "professional_id": professional_id})

    def create_hours_change(self, body: HoursChangeCreate, *, location_id: Optional[str] = None) -> HoursChange:
        """Create an hours change."""
        return self._client.request("POST", "/hours-changes", body=body, query={"location_id": location_id})

    def delete_hours_change(self, id: str, body: DeleteHoursChangeBody) -> HoursChangeDeleted:
        """Delete an hours change."""
        return self._client.request("POST", "/hours-changes/" + path_id(id) + "/delete", body=body)

    def list_services(self, *, limit: Optional[int] = None, cursor: Optional[str] = None, location_id: Optional[str] = None) -> ServiceList:
        """List services."""
        return self._client.request("GET", "/services", query={"limit": limit, "cursor": cursor, "location_id": location_id})

    def retrieve_service(self, id: str) -> Service:
        """Retrieve a service."""
        return self._client.request("GET", "/services/" + path_id(id))

    def sync_services(self, body: ServiceSyncRequest, *, location_id: Optional[str] = None) -> ServiceSync:
        """Sync services."""
        return self._client.request("POST", "/services/batch", body=body, query={"location_id": location_id})

    def retrieve_service_availability(self, id: str, *, date: Optional[str] = None, date_from: Optional[str] = None, date_to: Optional[str] = None, professional_id: Optional[str] = None, stay_units: Optional[int] = None, stay_unit: Optional[Literal["day", "night", "week", "half_month", "month"]] = None) -> Availability:
        """Retrieve a service's free times."""
        return self._client.request("GET", "/services/" + path_id(id) + "/availability", query={"date": date, "date_from": date_from, "date_to": date_to, "professional_id": professional_id, "stay_units": stay_units, "stay_unit": stay_unit})

    def list_professionals(self, *, limit: Optional[int] = None, cursor: Optional[str] = None, location_id: Optional[str] = None) -> ProfessionalList:
        """List professionals."""
        return self._client.request("GET", "/professionals", query={"limit": limit, "cursor": cursor, "location_id": location_id})

    def retrieve_professional(self, id: str) -> Professional:
        """Retrieve a professional."""
        return self._client.request("GET", "/professionals/" + path_id(id))

    def record_payment(self, id: str, body: BookingPayment) -> Booking:
        """Record a booking's payment collected elsewhere."""
        return self._client.request("POST", "/bookings/" + path_id(id) + "/payments", body=body)


class _Classes:
    def __init__(self, client: Client) -> None:
        self._client = client

    def list(self, *, limit: Optional[int] = None, cursor: Optional[str] = None, location_id: Optional[str] = None, status: Optional[Literal["scheduled", "canceled"]] = None, starts_after: Optional[str] = None, starts_before: Optional[str] = None) -> ClassList:
        """List classes."""
        return self._client.request("GET", "/classes", query={"limit": limit, "cursor": cursor, "location_id": location_id, "status": status, "starts_after": starts_after, "starts_before": starts_before})

    def retrieve(self, id: str) -> ClassSession:
        """Retrieve a class."""
        return self._client.request("GET", "/classes/" + path_id(id))

    def cancel(self, id: str, body: ClassCancel) -> ClassSession:
        """Cancel a class."""
        return self._client.request("POST", "/classes/" + path_id(id) + "/cancel", body=body)

    def list_services(self, *, limit: Optional[int] = None, cursor: Optional[str] = None, location_id: Optional[str] = None) -> ClassServiceList:
        """List class services."""
        return self._client.request("GET", "/class-services", query={"limit": limit, "cursor": cursor, "location_id": location_id})

    def list_schedules(self, *, limit: Optional[int] = None, cursor: Optional[str] = None, location_id: Optional[str] = None, service_id: Optional[str] = None) -> ClassScheduleList:
        """List class schedules."""
        return self._client.request("GET", "/class-schedules", query={"limit": limit, "cursor": cursor, "location_id": location_id, "service_id": service_id})


class _Enrollments:
    def __init__(self, client: Client) -> None:
        self._client = client

    def list(self, *, limit: Optional[int] = None, cursor: Optional[str] = None, location_id: Optional[str] = None, class_session_id: Optional[str] = None, status: Optional[Literal["enrolled", "waitlisted", "canceled"]] = None, customer_id: Optional[str] = None, starts_after: Optional[str] = None, starts_before: Optional[str] = None) -> EnrollmentList:
        """List enrollments."""
        return self._client.request("GET", "/enrollments", query={"limit": limit, "cursor": cursor, "location_id": location_id, "class_session_id": class_session_id, "status": status, "customer_id": customer_id, "starts_after": starts_after, "starts_before": starts_before})

    def retrieve(self, id: str) -> Enrollment:
        """Retrieve an enrollment."""
        return self._client.request("GET", "/enrollments/" + path_id(id))

    def create(self, body: EnrollmentCreate) -> Enrollment:
        """Create an enrollment."""
        return self._client.request("POST", "/enrollments", body=body)

    def cancel(self, id: str, body: EnrollmentCancel) -> Enrollment:
        """Cancel an enrollment."""
        return self._client.request("POST", "/enrollments/" + path_id(id) + "/cancel", body=body)

    def mark_attendance(self, id: str, body: EnrollmentAttendance) -> Enrollment:
        """Mark attendance."""
        return self._client.request("POST", "/enrollments/" + path_id(id) + "/attendance", body=body)

    def move(self, id: str, body: EnrollmentMove) -> Enrollment:
        """Move an enrollment."""
        return self._client.request("POST", "/enrollments/" + path_id(id) + "/move", body=body)

    def record_payment(self, id: str, body: EnrollmentPayment) -> Enrollment:
        """Record an enrollment's payment collected elsewhere."""
        return self._client.request("POST", "/enrollments/" + path_id(id) + "/payments", body=body)


class _Memberships:
    def __init__(self, client: Client) -> None:
        self._client = client

    def list_plans(self, *, limit: Optional[int] = None, cursor: Optional[str] = None, location_id: Optional[str] = None) -> MembershipPlanList:
        """List membership plans."""
        return self._client.request("GET", "/membership-plans", query={"limit": limit, "cursor": cursor, "location_id": location_id})

    def list(self, *, limit: Optional[int] = None, cursor: Optional[str] = None, location_id: Optional[str] = None, status: Optional[Literal["active", "past_due", "paused", "canceled", "expired"]] = None, customer_id: Optional[str] = None) -> MembershipList:
        """List memberships."""
        return self._client.request("GET", "/memberships", query={"limit": limit, "cursor": cursor, "location_id": location_id, "status": status, "customer_id": customer_id})

    def retrieve(self, id: str) -> Membership:
        """Retrieve a membership."""
        return self._client.request("GET", "/memberships/" + path_id(id))

    def create(self, body: MembershipCreate, *, location_id: Optional[str] = None) -> Membership:
        """Create a membership."""
        return self._client.request("POST", "/memberships", body=body, query={"location_id": location_id})

    def cancel(self, id: str, body: MembershipCancel) -> Membership:
        """Cancel a membership."""
        return self._client.request("POST", "/memberships/" + path_id(id) + "/cancel", body=body)

    def pause(self, id: str, body: MembershipPause) -> Membership:
        """Pause a membership."""
        return self._client.request("POST", "/memberships/" + path_id(id) + "/pause", body=body)

    def resume(self, id: str, body: ResumeMembershipBody) -> Membership:
        """Resume a membership."""
        return self._client.request("POST", "/memberships/" + path_id(id) + "/resume", body=body)

    def renew(self, id: str, body: MembershipRenew) -> Membership:
        """Renew a membership."""
        return self._client.request("POST", "/memberships/" + path_id(id) + "/renew", body=body)

    def set_schedule(self, id: str, body: MembershipSchedule) -> Membership:
        """Set a member's schedule."""
        return self._client.request("PUT", "/memberships/" + path_id(id) + "/schedule", body=body)

    def adjust_benefit(self, id: str, body: MembershipBenefitAdjust) -> Membership:
        """Set the uses of a benefit."""
        return self._client.request("POST", "/memberships/" + path_id(id) + "/benefit-usage", body=body)

    def list_coupons(self, *, limit: Optional[int] = None, cursor: Optional[str] = None, location_id: Optional[str] = None) -> MembershipCouponList:
        """List membership coupons."""
        return self._client.request("GET", "/membership-coupons", query={"limit": limit, "cursor": cursor, "location_id": location_id})

    def retrieve_coupon(self, id: str) -> MembershipCouponState:
        """Retrieve a member's coupon."""
        return self._client.request("GET", "/memberships/" + path_id(id) + "/coupon")

    def preview_coupon(self, id: str, body: MembershipCouponPreviewRequest) -> MembershipCouponPreview:
        """Preview a member's coupon."""
        return self._client.request("POST", "/memberships/" + path_id(id) + "/coupon/preview", body=body)

    def set_coupon(self, id: str, body: MembershipCouponSet) -> MembershipCouponState:
        """Set a member's coupon."""
        return self._client.request("PUT", "/memberships/" + path_id(id) + "/coupon", body=body)


class _Access:
    def __init__(self, client: Client) -> None:
        self._client = client

    def check(self, body: AccessCheckCreate, *, location_id: Optional[str] = None) -> AccessCheck:
        """Check access."""
        return self._client.request("POST", "/access-checks", body=body, query={"location_id": location_id})

    def create_check_in(self, body: CheckInCreate) -> CheckIn:
        """Create a check-in."""
        return self._client.request("POST", "/check-ins", body=body)

    def list_check_ins(self, *, limit: Optional[int] = None, cursor: Optional[str] = None, location_id: Optional[str] = None, customer_id: Optional[str] = None, checked_in_after: Optional[str] = None, checked_in_before: Optional[str] = None) -> CheckInList:
        """List check-ins."""
        return self._client.request("GET", "/check-ins", query={"limit": limit, "cursor": cursor, "location_id": location_id, "customer_id": customer_id, "checked_in_after": checked_in_after, "checked_in_before": checked_in_before})


class _Payments:
    def __init__(self, client: Client) -> None:
        self._client = client

    def list(self, *, limit: Optional[int] = None, cursor: Optional[str] = None, location_id: Optional[str] = None, status: Optional[Literal["pending", "pending_review", "paid", "refund_processing", "refunded", "disputed", "failed", "canceled", "expired"]] = None, method: Optional[Literal["cash", "bank_transfer", "card", "other"]] = None, paid_after: Optional[str] = None, paid_before: Optional[str] = None, order_id: Optional[str] = None, booking_id: Optional[str] = None, enrollment_id: Optional[str] = None, membership_id: Optional[str] = None, work_order_id: Optional[str] = None, table_reservation_id: Optional[str] = None, customer_id: Optional[str] = None) -> PaymentList:
        """List payments."""
        return self._client.request("GET", "/payments", query={"limit": limit, "cursor": cursor, "location_id": location_id, "status": status, "method": method, "paid_after": paid_after, "paid_before": paid_before, "order_id": order_id, "booking_id": booking_id, "enrollment_id": enrollment_id, "membership_id": membership_id, "work_order_id": work_order_id, "table_reservation_id": table_reservation_id, "customer_id": customer_id})

    def retrieve(self, id: str) -> Payment:
        """Retrieve a payment."""
        return self._client.request("GET", "/payments/" + path_id(id))

    def create_request(self, body: PaymentRequest) -> Payment:
        """Ask a customer to pay."""
        return self._client.request("POST", "/payment-requests", body=body)

    def void(self, id: str, body: PaymentVoid) -> Payment:
        """Annul a recorded payment."""
        return self._client.request("POST", "/payments/" + path_id(id) + "/void", body=body)

    def confirm(self, id: str, body: PaymentConfirm) -> Payment:
        """Confirm a transfer."""
        return self._client.request("POST", "/payments/" + path_id(id) + "/confirm", body=body)

    def reject(self, id: str, body: PaymentReject) -> Payment:
        """Reject a reported transfer."""
        return self._client.request("POST", "/payments/" + path_id(id) + "/reject", body=body)

    def cancel_request(self, id: str, body: CancelPaymentRequestBody) -> Payment:
        """Close a payment link."""
        return self._client.request("POST", "/payment-requests/" + path_id(id) + "/cancel", body=body)

    def start_live_charge(self, body: LiveChargeCreate) -> LiveCharge:
        """Charge while the buyer waits."""
        return self._client.request("POST", "/live-charges", body=body)

    def retrieve_live_charge(self, id: str) -> LiveCharge:
        """Retrieve a live charge."""
        return self._client.request("GET", "/live-charges/" + path_id(id))

    def cancel_live_charge(self, id: str, body: CancelLiveChargeBody) -> LiveCharge:
        """Call off a live charge."""
        return self._client.request("POST", "/live-charges/" + path_id(id) + "/cancel", body=body)

    def refund(self, id: str, body: RefundCreate) -> Refund:
        """Refund a payment."""
        return self._client.request("POST", "/payments/" + path_id(id) + "/refunds", body=body)

    def list_cash_shifts(self, *, limit: Optional[int] = None, cursor: Optional[str] = None, location_id: Optional[str] = None) -> CashShiftList:
        """List till shifts."""
        return self._client.request("GET", "/cash-shifts", query={"limit": limit, "cursor": cursor, "location_id": location_id})

    def retrieve_cash_shift(self, id: str, *, location_id: Optional[str] = None) -> CashShiftDetail:
        """Retrieve a till shift."""
        return self._client.request("GET", "/cash-shifts/" + path_id(id), query={"location_id": location_id})

    def list_refunds(self, *, limit: Optional[int] = None, cursor: Optional[str] = None, location_id: Optional[str] = None, payment_id: Optional[str] = None, status: Optional[Literal["pending", "completed", "failed", "in_review"]] = None) -> RefundList:
        """List refunds."""
        return self._client.request("GET", "/refunds", query={"limit": limit, "cursor": cursor, "location_id": location_id, "payment_id": payment_id, "status": status})

    def retrieve_refund(self, id: str) -> Refund:
        """Retrieve a refund."""
        return self._client.request("GET", "/refunds/" + path_id(id))

    def list_disputes(self, *, limit: Optional[int] = None, cursor: Optional[str] = None, location_id: Optional[str] = None, payment_id: Optional[str] = None, status: Optional[Literal["open", "won", "lost"]] = None) -> DisputeList:
        """List disputes."""
        return self._client.request("GET", "/disputes", query={"limit": limit, "cursor": cursor, "location_id": location_id, "payment_id": payment_id, "status": status})

    def retrieve_dispute(self, id: str) -> Dispute:
        """Retrieve a dispute."""
        return self._client.request("GET", "/disputes/" + path_id(id))


class _WorkOrders:
    def __init__(self, client: Client) -> None:
        self._client = client

    def list_stages(self, *, location_id: Optional[str] = None) -> WorkOrderStageList:
        """List work order stages."""
        return self._client.request("GET", "/work-order-stages", query={"location_id": location_id})

    def list_asset_kinds(self, *, location_id: Optional[str] = None) -> AssetKindList:
        """List asset kinds."""
        return self._client.request("GET", "/asset-kinds", query={"location_id": location_id})

    def list_assets(self, *, limit: Optional[int] = None, cursor: Optional[str] = None, location_id: Optional[str] = None, customer_id: Optional[str] = None, kind_id: Optional[str] = None, updated_after: Optional[str] = None) -> AssetList:
        """List assets."""
        return self._client.request("GET", "/assets", query={"limit": limit, "cursor": cursor, "location_id": location_id, "customer_id": customer_id, "kind_id": kind_id, "updated_after": updated_after})

    def retrieve_asset(self, id: str) -> Asset:
        """Retrieve an asset."""
        return self._client.request("GET", "/assets/" + path_id(id))

    def create_asset(self, body: AssetCreate) -> Asset:
        """Create an asset."""
        return self._client.request("POST", "/assets", body=body)

    def update_asset(self, id: str, body: AssetUpdate) -> Asset:
        """Update an asset."""
        return self._client.request("PUT", "/assets/" + path_id(id), body=body)

    def list(self, *, limit: Optional[int] = None, cursor: Optional[str] = None, location_id: Optional[str] = None, customer_id: Optional[str] = None, asset_id: Optional[str] = None, stage_id: Optional[str] = None, status: Optional[Literal["open", "delivered", "canceled"]] = None, updated_after: Optional[str] = None) -> WorkOrderList:
        """List work orders."""
        return self._client.request("GET", "/work-orders", query={"limit": limit, "cursor": cursor, "location_id": location_id, "customer_id": customer_id, "asset_id": asset_id, "stage_id": stage_id, "status": status, "updated_after": updated_after})

    def retrieve(self, id: str) -> WorkOrder:
        """Retrieve a work order."""
        return self._client.request("GET", "/work-orders/" + path_id(id))

    def create(self, body: WorkOrderCreate) -> WorkOrder:
        """Create a work order."""
        return self._client.request("POST", "/work-orders", body=body)

    def update(self, id: str, body: WorkOrderUpdate) -> WorkOrder:
        """Update a work order."""
        return self._client.request("PUT", "/work-orders/" + path_id(id), body=body)

    def add_item(self, id: str, body: WorkOrderItemCreate) -> WorkOrder:
        """Add an item to a work order."""
        return self._client.request("POST", "/work-orders/" + path_id(id) + "/items", body=body)

    def update_item(self, id: str, body: WorkOrderItemUpdate) -> WorkOrder:
        """Update a work order item."""
        return self._client.request("POST", "/work-orders/" + path_id(id) + "/items/update", body=body)

    def delete_item(self, id: str, body: WorkOrderItemDelete) -> WorkOrder:
        """Delete a work order item."""
        return self._client.request("POST", "/work-orders/" + path_id(id) + "/items/delete", body=body)

    def send_quote(self, id: str, body: SendWorkOrderQuoteBody) -> WorkOrder:
        """Send a work order's quote."""
        return self._client.request("POST", "/work-orders/" + path_id(id) + "/quote", body=body)

    def decide_items(self, id: str, body: WorkOrderDecisions) -> WorkOrder:
        """Record answers to a work order's items."""
        return self._client.request("POST", "/work-orders/" + path_id(id) + "/decisions", body=body)

    def move(self, id: str, body: WorkOrderMove) -> WorkOrder:
        """Move a work order to another stage."""
        return self._client.request("POST", "/work-orders/" + path_id(id) + "/move", body=body)

    def record_payment(self, id: str, body: WorkOrderPayment) -> WorkOrder:
        """Record a work order's payment collected elsewhere."""
        return self._client.request("POST", "/work-orders/" + path_id(id) + "/payments", body=body)


class _DiningRoom:
    def __init__(self, client: Client) -> None:
        self._client = client

    def list_tables(self, *, location_id: Optional[str] = None) -> DiningTableList:
        """List tables."""
        return self._client.request("GET", "/tables", query={"location_id": location_id})

    def retrieve_dining_settings(self, *, location_id: Optional[str] = None) -> DiningSettings:
        """Retrieve the dining room's settings."""
        return self._client.request("GET", "/dining-settings", query={"location_id": location_id})

    def list_table_bills(self, *, limit: Optional[int] = None, cursor: Optional[str] = None, location_id: Optional[str] = None, status: Optional[Literal["open", "closed"]] = None, table_id: Optional[str] = None, opened_after: Optional[str] = None) -> TableBillList:
        """List table bills."""
        return self._client.request("GET", "/table-bills", query={"limit": limit, "cursor": cursor, "location_id": location_id, "status": status, "table_id": table_id, "opened_after": opened_after})

    def retrieve_table_bill(self, id: str) -> TableBill:
        """Retrieve a table bill."""
        return self._client.request("GET", "/table-bills/" + path_id(id))

    def open_table_bill(self, body: TableBillCreate, *, location_id: Optional[str] = None) -> TableBill:
        """Open a table's bill."""
        return self._client.request("POST", "/table-bills", body=body, query={"location_id": location_id})

    def update_table_bill(self, id: str, body: TableBillUpdate) -> TableBill:
        """Update a table bill."""
        return self._client.request("POST", "/table-bills/" + path_id(id), body=body)

    def create_table_bill_order(self, id: str, body: TableBillOrder) -> Order:
        """Order for a table."""
        return self._client.request("POST", "/table-bills/" + path_id(id) + "/orders", body=body)

    def move_table_bill(self, id: str, body: TableBillMove) -> TableBill:
        """Move a bill to another table."""
        return self._client.request("POST", "/table-bills/" + path_id(id) + "/move", body=body)

    def record_table_bill_payment(self, id: str, body: TableBillPayment) -> TableBill:
        """Record a table's payment."""
        return self._client.request("POST", "/table-bills/" + path_id(id) + "/payments", body=body)

    def close_table_bill(self, id: str, body: CloseTableBillBody) -> TableBill:
        """Close a table's bill."""
        return self._client.request("POST", "/table-bills/" + path_id(id) + "/close", body=body)

    def retrieve_table_availability(self, *, location_id: Optional[str] = None, date: str, guests: int, area_id: Optional[str] = None) -> TableAvailability:
        """Retrieve the free times for a table."""
        return self._client.request("GET", "/table-availability", query={"location_id": location_id, "date": date, "guests": guests, "area_id": area_id})

    def list_table_reservations(self, *, limit: Optional[int] = None, cursor: Optional[str] = None, location_id: Optional[str] = None, status: Optional[Literal["awaiting_deposit", "confirmed", "seated", "no_show", "canceled"]] = None, starts_after: Optional[str] = None, starts_before: Optional[str] = None, customer_id: Optional[str] = None) -> TableReservationList:
        """List table reservations."""
        return self._client.request("GET", "/table-reservations", query={"limit": limit, "cursor": cursor, "location_id": location_id, "status": status, "starts_after": starts_after, "starts_before": starts_before, "customer_id": customer_id})

    def retrieve_table_reservation(self, id: str) -> TableReservation:
        """Retrieve a table reservation."""
        return self._client.request("GET", "/table-reservations/" + path_id(id))

    def create_table_reservation(self, body: TableReservationCreate, *, location_id: Optional[str] = None) -> TableReservation:
        """Reserve a table."""
        return self._client.request("POST", "/table-reservations", body=body, query={"location_id": location_id})

    def update_table_reservation(self, id: str, body: TableReservationUpdate) -> TableReservation:
        """Update a table reservation."""
        return self._client.request("POST", "/table-reservations/" + path_id(id), body=body)

    def cancel_table_reservation(self, id: str, body: TableReservationCancel) -> TableReservation:
        """Cancel a table reservation."""
        return self._client.request("POST", "/table-reservations/" + path_id(id) + "/cancel", body=body)

    def seat_table_reservation(self, id: str, body: TableReservationSeat) -> TableReservation:
        """Seat a table reservation."""
        return self._client.request("POST", "/table-reservations/" + path_id(id) + "/seat", body=body)

    def mark_table_reservation_no_show(self, id: str, body: MarkTableReservationNoShowBody) -> TableReservation:
        """Mark a table reservation as a no-show."""
        return self._client.request("POST", "/table-reservations/" + path_id(id) + "/no-show", body=body)


class _Invoices:
    def __init__(self, client: Client) -> None:
        self._client = client

    def list(self, *, limit: Optional[int] = None, cursor: Optional[str] = None, location_id: Optional[str] = None, kind: Optional[Literal["invoice", "credit_note"]] = None, payment_id: Optional[str] = None, customer_id: Optional[str] = None) -> InvoiceList:
        """List invoices."""
        return self._client.request("GET", "/invoices", query={"limit": limit, "cursor": cursor, "location_id": location_id, "kind": kind, "payment_id": payment_id, "customer_id": customer_id})

    def retrieve(self, id: str) -> Invoice:
        """Retrieve an invoice."""
        return self._client.request("GET", "/invoices/" + path_id(id))


class _Webhooks:
    def __init__(self, client: Client) -> None:
        self._client = client

    def list_endpoints(self, *, limit: Optional[int] = None, cursor: Optional[str] = None) -> WebhookEndpointList:
        """List webhook endpoints."""
        return self._client.request("GET", "/webhook-endpoints", query={"limit": limit, "cursor": cursor})

    def create_endpoint(self, body: WebhookEndpointCreate) -> WebhookEndpointCreated:
        """Create a webhook endpoint."""
        return self._client.request("POST", "/webhook-endpoints", body=body)

    def update_endpoint(self, id: str, body: WebhookEndpointUpdate) -> WebhookEndpoint:
        """Update a webhook endpoint."""
        return self._client.request("PUT", "/webhook-endpoints/" + path_id(id), body=body)

    def delete_endpoint(self, id: str, body: DeleteWebhookEndpointBody) -> WebhookEndpointDeleted:
        """Delete a webhook endpoint."""
        return self._client.request("POST", "/webhook-endpoints/" + path_id(id) + "/delete", body=body)

    def send_test(self, id: str, body: SendTestWebhookBody) -> WebhookTest:
        """Send a test event."""
        return self._client.request("POST", "/webhook-endpoints/" + path_id(id) + "/test", body=body)

    def list_deliveries(self, id: str, *, limit: Optional[int] = None, cursor: Optional[str] = None, status: Optional[Literal["pending", "delivered", "failed"]] = None) -> WebhookDeliveryList:
        """List an endpoint's deliveries."""
        return self._client.request("GET", "/webhook-endpoints/" + path_id(id) + "/deliveries", query={"limit": limit, "cursor": cursor, "status": status})

    def retry_delivery(self, id: str, body: RetryWebhookDeliveryBody) -> WebhookDelivery:
        """Send a delivery again."""
        return self._client.request("POST", "/webhook-deliveries/" + path_id(id) + "/retry", body=body)


class _Events:
    def __init__(self, client: Client) -> None:
        self._client = client

    def list(self, *, limit: Optional[int] = None, cursor: Optional[str] = None, type: Optional[Literal["order.created", "order.updated", "order.overdue", "order_intake.updated", "product.created", "product.updated", "product.deleted", "product.stock_changed", "table_bill.opened", "table_bill.updated", "table_bill.closed", "table_reservation.created", "table_reservation.updated", "booking.created", "booking.updated", "class_session.created", "class_session.updated", "enrollment.created", "enrollment.updated", "enrollment.waitlist_offered", "membership.created", "membership.updated", "membership.payment_due", "membership.payment_paid", "membership.expired", "membership.plan_change_requested", "membership.renewal_requested", "check_in.created", "work_order.created", "work_order.updated", "asset.created", "asset.updated", "service.created", "service.updated", "professional.created", "professional.updated", "block.created", "block.deleted", "customer.created", "customer.updated", "record.completed", "conversation.handoff_requested", "conversation.resolved", "message.received", "survey.responded", "payment.created", "payment.paid", "payment.failed", "payment.expired", "payment.canceled", "payment.refunded", "payment.review_required", "payment.disputed", "invoice.issued", "credit_note.issued"]] = None) -> EventList:
        """List events."""
        return self._client.request("GET", "/events", query={"limit": limit, "cursor": cursor, "type": type})


class Wonkka:
    """The Wonkka API. `Wonkka(api_key)`, then a method per endpoint,
    grouped by resource: `wonkka.products.list()`.

    `timeout` is the seconds to wait for each answer. `max_retries` is how
    many times a request that failed on the way or on Wonkka's side is sent
    again; 0 never retries."""

    def __init__(
        self,
        api_key: str,
        *,
        base_url: str = "https://api.wonkka.app/v1",
        timeout: float = 30.0,
        max_retries: int = 2,
    ) -> None:
        client = Client(api_key, base_url, timeout, max_retries)
        self.account = _Account(client)
        self.locations = _Locations(client)
        self.products = _Products(client)
        self.discounts = _Discounts(client)
        self.customers = _Customers(client)
        self.records = _Records(client)
        self.conversations = _Conversations(client)
        self.surveys = _Surveys(client)
        self.assistant = _Assistant(client)
        self.orders = _Orders(client)
        self.bookings = _Bookings(client)
        self.classes = _Classes(client)
        self.enrollments = _Enrollments(client)
        self.memberships = _Memberships(client)
        self.access = _Access(client)
        self.payments = _Payments(client)
        self.work_orders = _WorkOrders(client)
        self.dining_room = _DiningRoom(client)
        self.invoices = _Invoices(client)
        self.webhooks = _Webhooks(client)
        self.events = _Events(client)
