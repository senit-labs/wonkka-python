# Changelog

Every release of the Wonkka API and its SDKs, which share one version.

## 1.1.0 (2026-12-17)

The first published release of the API and its SDKs. Beyond bookings,
customers, orders, payments, members and classes, it covers:

- Session packs: membership plans with `type: pack`, paid once for a number
  of uses, with optional `validity_days`.
- Loyalty programs: `listLoyaltyPrograms` and `getCustomerLoyalty`.
- Gift cards: `listGiftCards`, `getGiftCard`, `createGiftCard` and
  `cancelGiftCard`, at `/gift-cards/{id}`, where `id` is the card's id or its
  code.
