# Changelog

Every release of the Wonkka API and its SDKs, which share one version.

## 1.2.1 (2026-12-18)

No changes to the API. The SDKs were fixed or improved.

## 1.2.0 (2026-12-18)

- Added the value "records": `GET /account response.modules[]`.
- Added the value "records:read": `GET /account response.api_key.scopes[]`.
- Added the value "records:write": `GET /account response.api_key.scopes[]`.
- Added the value "records": `GET /locations response.data[].modules[]`.
- Added the field: `POST /bookings request.attendee_name`.
- Added the value "record_required": `POST /access-checks response.reason_code`.
- Added the value "record.completed": `GET /webhook-endpoints response.data[].events[]`.
- Added the value "record.completed": `POST /webhook-endpoints request.events[]`.
- Added the value "record.completed": `POST /webhook-endpoints response.events[]`.
- Added the value "record.completed": `PUT /webhook-endpoints/{id} request.events[]`.
- Added the value "record.completed": `GET /events query type`.
- Added the value "record.completed": `GET /events response.data[].type`.
- Added the variant CustomerRecord: `GET /events response.data[].data`.
- Added the endpoint (listRecordTypes): `GET /record-types`.
- Added the endpoint (getCustomerRecordStanding): `GET /customers/{id}/record-standing`.
- Added the endpoint (listCustomerRecords): `GET /customers/{id}/records`.
- Added the endpoint (createRecordRequest): `POST /record-requests`.
- Added the endpoint (cancelRecordRequest): `POST /record-requests/{id}/cancel`.
- Added the endpoint (previewBookingRepeat): `POST /bookings/{id}/repeat/preview`.
- Added the endpoint (repeatBooking): `POST /bookings/{id}/repeat`.
- Added the event: `event record.completed`.

## 1.1.0 (2026-12-17)

The first published release of the API and its SDKs. Beyond bookings,
customers, orders, payments, members and classes, it covers:

- Session packs: membership plans with `type: pack`, paid once for a number
  of uses, with optional `validity_days`.
- Loyalty programs: `listLoyaltyPrograms` and `getCustomerLoyalty`.
- Gift cards: `listGiftCards`, `getGiftCard`, `createGiftCard` and
  `cancelGiftCard`, at `/gift-cards/{id}`, where `id` is the card's id or its
  code.
