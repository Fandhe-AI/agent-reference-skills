# Product.PurchaseOption

Optional settings for a product purchase that add account info, offer details, or behavioral flags.

## Signature / Usage

```swift
struct PurchaseOption
```

```swift
let result = try await product.purchase(options: [
    .appAccountToken(accountUUID),
    .quantity(2)
])
```

## Options / Props

| Option | Description |
|--------|-------------|
| `appAccountToken(_:)` | Associates a UUID with the purchase to link it to an account in your system |
| `quantity(_:)` | Sets the quantity for consumable purchases |
| `winBackOffer(_:)` | Applies a win-back offer to the purchase |
| `promotionalOffer(_:compactJWS:)` | Applies a promotional offer using a compact JWS |
| `introductoryOfferEligibility(compactJWS:)` | Sets introductory offer eligibility via JWS |
| `onStorefrontChange(shouldContinuePurchase:)` | Controls whether the purchase continues if the storefront changes |
| `simulatesAskToBuyInSandbox(_:)` | Simulates Ask to Buy in sandbox testing |
| `custom(key:value:)` | Adds a custom key-value pair to the purchase |
| `seats(_:)` | Sets the total number of seats of a multiseat subscription after the purchase, not the number to add; up to 100 in a single App Store purchase (iOS 15.0+, macOS 12.0+) |
| `multiSeatInvitationSheetSuppressed(_:)` | With `true`, turns off the invitation sheet that follows a multiseat purchase with Apple-hosted invitations (iOS 15.0+, macOS 12.0+; takes effect on iOS / iPadOS / macOS 27.3+, earlier versions still show the sheet) |
| `billingPlanType(_:)` | Takes a `Product.SubscriptionInfo.BillingPlanType` (26.4+) |

## Notes

Available iOS 15.0+, iPadOS 15.0+, macOS 12.0+, tvOS 15.0+, watchOS 8.0+, visionOS 1.0+.

Invalid options cause the purchase to throw `StoreKitError` or `Product.PurchaseError`. `appAccountToken` is the primary mechanism for associating purchases with your backend user accounts.

`seats(_:)` and `multiSeatInvitationSheetSuppressed(_:)` are back-deployed; they are declared for iOS, iPadOS, Mac Catalyst, macOS, tvOS, visionOS, and watchOS, but customers can buy multiseat subscriptions on iOS, iPadOS, and macOS. Use `seats(_:)` only when `supportsMultiSeatPurchase` is `true`; use `quantity(_:)` for consumables and non-renewing subscriptions.

Presenting the invitation sheet yourself requires iOS 27.3, iPadOS 27.3, or macOS 27.3 or later. In earlier versions, the system still presents the invitation sheet after a group purchase, even with `multiSeatInvitationSheetSuppressed(true)`.

- Source: <https://developer.apple.com/documentation/storekit/product/purchaseoption/seats(_:)> (fetched 2026-12-23)
- Source: <https://developer.apple.com/documentation/storekit/product/purchaseoption/multiseatinvitationsheetsuppressed(_:)> (fetched 2026-12-23)
- Source: <https://developer.apple.com/documentation/storekit/product/purchaseoption/billingplantype(_:)> (fetched 2026-12-23)
- Source: <https://developer.apple.com/documentation/storekit/supporting-multiseat-purchases-in-your-app> (fetched 2026-12-23)

## Related

- [Product](./product.md)
- [Product.PurchaseResult](./product-purchaseresult.md)
- [Multiseat subscriptions](./multiseat-subscriptions.md)
