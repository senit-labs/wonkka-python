# Changelog

Every release of the Wonkka API and its SDKs, which share one version.

## 1.7.0 (2026-12-31)

- Added the field: `GET /bookings response.data[].visit`.
- Added the field: `POST /bookings request.visit`.
- Added the field: `GET /services response.data[].place`.
- Added the value "requested": `GET /work-order-stages response.data[].kind`.
- Added the value "requested": `GET /work-orders response.data[].stage.kind`.

## 1.6.0 (2026-12-31)

- Added the value "dining": `GET /account response.modules[]`.
- Added the value "dining:read": `GET /account response.api_key.scopes[]`.
- Added the value "dining:write": `GET /account response.api_key.scopes[]`.
- Added the value "dining": `GET /locations response.data[].modules[]`.
- Added the field: `GET /products response.data[].sold_out`.
- Added the field: `GET /products response.data[].food_labels`.
- Added the field: `POST /products/batch request.products[].food_labels`.
- Added the field: `GET /promotions response.data[].hours`.
- Added the value "dine_in": `GET /orders response.data[].fulfillment.mode`.
- Added the field: `GET /orders response.data[].dining`.
- Added the value "dine_in": `POST /orders/quote response.fulfillment.mode`.
- Added the value "off_menu": `POST /orders/quote response.blocked_by[].reason`.
- Added the field: `GET /order-settings response.menu_hours`.
- Added the parameter: `GET /payments query table_reservation_id`.
- Added the value "table_reservation": `GET /payments response.data[].pays.type`.
- Added the value "table_reservation": `POST /live-charges response.pays.type`.
- Added the value "table_bill.opened": `GET /webhook-endpoints response.data[].events[]`.
- Added the value "table_bill.updated": `GET /webhook-endpoints response.data[].events[]`.
- Added the value "table_bill.closed": `GET /webhook-endpoints response.data[].events[]`.
- Added the value "table_reservation.created": `GET /webhook-endpoints response.data[].events[]`.
- Added the value "table_reservation.updated": `GET /webhook-endpoints response.data[].events[]`.
- Added the value "table_bill.opened": `POST /webhook-endpoints request.events[]`.
- Added the value "table_bill.updated": `POST /webhook-endpoints request.events[]`.
- Added the value "table_bill.closed": `POST /webhook-endpoints request.events[]`.
- Added the value "table_reservation.created": `POST /webhook-endpoints request.events[]`.
- Added the value "table_reservation.updated": `POST /webhook-endpoints request.events[]`.
- Added the value "table_bill.opened": `POST /webhook-endpoints response.events[]`.
- Added the value "table_bill.updated": `POST /webhook-endpoints response.events[]`.
- Added the value "table_bill.closed": `POST /webhook-endpoints response.events[]`.
- Added the value "table_reservation.created": `POST /webhook-endpoints response.events[]`.
- Added the value "table_reservation.updated": `POST /webhook-endpoints response.events[]`.
- Added the value "table_bill.opened": `PUT /webhook-endpoints/{id} request.events[]`.
- Added the value "table_bill.updated": `PUT /webhook-endpoints/{id} request.events[]`.
- Added the value "table_bill.closed": `PUT /webhook-endpoints/{id} request.events[]`.
- Added the value "table_reservation.created": `PUT /webhook-endpoints/{id} request.events[]`.
- Added the value "table_reservation.updated": `PUT /webhook-endpoints/{id} request.events[]`.
- Added the value "table_bill.opened": `GET /events query type`.
- Added the value "table_bill.updated": `GET /events query type`.
- Added the value "table_bill.closed": `GET /events query type`.
- Added the value "table_reservation.created": `GET /events query type`.
- Added the value "table_reservation.updated": `GET /events query type`.
- Added the value "table_bill.opened": `GET /events response.data[].type`.
- Added the value "table_bill.updated": `GET /events response.data[].type`.
- Added the value "table_bill.closed": `GET /events response.data[].type`.
- Added the value "table_reservation.created": `GET /events response.data[].type`.
- Added the value "table_reservation.updated": `GET /events response.data[].type`.
- Added the variant TableBill: `GET /events response.data[].data`.
- Added the variant TableReservation: `GET /events response.data[].data`.
- Added the endpoint (setProductsAvailability): `POST /products/availability`.
- Added the endpoint (listTables): `GET /tables`.
- Added the endpoint (getDiningSettings): `GET /dining-settings`.
- Added the endpoint (listTableBills): `GET /table-bills`.
- Added the endpoint (openTableBill): `POST /table-bills`.
- Added the endpoint (getTableBill): `GET /table-bills/{id}`.
- Added the endpoint (updateTableBill): `POST /table-bills/{id}`.
- Added the endpoint (createTableBillOrder): `POST /table-bills/{id}/orders`.
- Added the endpoint (moveTableBill): `POST /table-bills/{id}/move`.
- Added the endpoint (recordTableBillPayment): `POST /table-bills/{id}/payments`.
- Added the endpoint (closeTableBill): `POST /table-bills/{id}/close`.
- Added the endpoint (getTableAvailability): `GET /table-availability`.
- Added the endpoint (listTableReservations): `GET /table-reservations`.
- Added the endpoint (createTableReservation): `POST /table-reservations`.
- Added the endpoint (getTableReservation): `GET /table-reservations/{id}`.
- Added the endpoint (updateTableReservation): `POST /table-reservations/{id}`.
- Added the endpoint (cancelTableReservation): `POST /table-reservations/{id}/cancel`.
- Added the endpoint (seatTableReservation): `POST /table-reservations/{id}/seat`.
- Added the endpoint (markTableReservationNoShow): `POST /table-reservations/{id}/no-show`.
- Added the event: `event table_bill.opened`.
- Added the event: `event table_bill.updated`.
- Added the event: `event table_bill.closed`.
- Added the event: `event table_reservation.created`.
- Added the event: `event table_reservation.updated`.

## 1.5.1 (2026-12-23)

No changes to the API. The SDKs were fixed or improved.

## 1.5.0 (2026-12-23)

- Added the field: `POST /bookings request.stay_unit`.
- Added the field: `GET /services response.data[].rental_terms.other_rates`.
- Added the field: `POST /services/batch request.services[].rental_terms.other_rates`.
- Added the parameter: `GET /services/{id}/availability query stay_unit`.
- Added the field: `GET /services/{id}/availability response.stay_unit`.

## 1.4.0 (2026-12-23)

- Added the field: `GET /bookings response.data[].stay_unit`.
- Added the field: `GET /bookings response.data[].stay_units`.
- Added the field: `POST /bookings request.stay_units`.
- Added the field: `GET /services response.data[].rental_terms`.
- Added the field: `POST /services/batch request.services[].rental_terms`.
- Added the parameter: `GET /services/{id}/availability query stay_units`.
- Added the field: `GET /services/{id}/availability response.rental_starts`.
- Added the endpoint (getRentalExtension): `GET /bookings/{id}/extension`.
- Added the endpoint (extendRental): `POST /bookings/{id}/extend`.

## 1.3.0 (2026-12-21)

- Added the field: `GET /products response.data[].alternate_names`.
- Added the field: `POST /products/batch request.products[].alternate_names`.
- Added the field: `GET /assistant/knowledge response.handoff_topics`.
- Added the field: `PUT /assistant/knowledge request.handoff_topics`.
- Added the field: `GET /services response.data[].alternate_names`.
- Added the field: `POST /services/batch request.services[].alternate_names`.
- Added the field: `GET /professionals response.data[].alternate_names`.
- Added the field: `GET /class-services response.data[].alternate_names`.
- Added the field: `GET /membership-plans response.data[].alternate_names`.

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
