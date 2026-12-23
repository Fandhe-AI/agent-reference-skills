# Product.SubscriptionInfo

Information about an auto-renewable subscription: status, period, group, and offer details.

## Signature / Usage

```swift
struct SubscriptionInfo
```

```swift
// Access via Product
if let subscription = product.subscription {
    let statuses = try await subscription.status
    let period = subscription.subscriptionPeriod
    let isEligible = await subscription.isEligibleForIntroOffer
}
```

## Options / Props

| Member | Type | Description |
|--------|------|-------------|
| `status` | `[Product.SubscriptionInfo.Status]` | Array of status objects for the subscription group |
| `subscriptionGroupID` | `String` | Subscription group identifier |
| `groupDisplayName` | `String` | Localized subscription group name |
| `groupLevel` | `Int` | Rank relative to other subscriptions in the group |
| `subscriptionPeriod` | `Product.SubscriptionPeriod` | Duration between renewals |
| `isEligibleForIntroOffer` | `Bool` | Whether the customer can receive the introductory offer |
| `introductoryOffer` | `Product.SubscriptionOffer?` | Introductory offer info, if configured |
| `promotionalOffers` | `[Product.SubscriptionOffer]` | Available promotional offers |
| `winBackOffers` | `[Product.SubscriptionOffer]` | Available win-back offers |
| `pricingTerms` | `[Product.SubscriptionInfo.PricingTerms]` | Available pricing terms, including billing plan types (26.4+) and `pricingModel` (27.3+) |
| `bundledSubscriptions` | `[Product.SubscriptionInfo.BundledSubscription]` | Auto-renewable subscriptions that a subscription bundle contains (27.0+) |
| `multiSeatDataSharingConsentEligibility(originalTransactionID:)` | `static func` | Eligibility for the data sharing consent sheet of a multiseat subscription (iOS / iPadOS / Mac Catalyst / macOS 27.3+) |

## Notes

Available iOS 15.0+, iPadOS 15.0+, macOS 12.0+, tvOS 15.0+, watchOS 8.0+, visionOS 1.0+.

Access via `product.subscription` — returns `nil` for non-subscription products. Use `status` to determine active entitlement. Use `isEligibleForIntroOffer` before displaying introductory pricing.

`PricingTerms.pricingModel` is either `.singlePrice(_:)` or `.seatBased(_:)`. The `billingPrice`, `billingDisplayPrice`, `billingPeriod`, and `commitmentInfo` members of `PricingTerms` are deprecated in 27.3; use `pricingModel`.

- Source: <https://developer.apple.com/documentation/storekit/product/subscriptioninfo/pricingterms-swift.property> (fetched 2026-12-23)
- Source: <https://developer.apple.com/documentation/storekit/product/subscriptioninfo/pricingterms-swift.struct/pricingmodel-swift.property> (fetched 2026-12-23)
- Source: <https://developer.apple.com/documentation/storekit/product/subscriptioninfo/pricingterms-swift.struct/billingprice> (fetched 2026-12-23)
- Source: <https://developer.apple.com/documentation/storekit/product/subscriptioninfo/pricingterms-swift.struct/billingdisplayprice> (fetched 2026-12-23)
- Source: <https://developer.apple.com/documentation/storekit/product/subscriptioninfo/pricingterms-swift.struct/billingperiod> (fetched 2026-12-23)
- Source: <https://developer.apple.com/documentation/storekit/product/subscriptioninfo/pricingterms-swift.struct/commitmentinfo> (fetched 2026-12-23)
- Source: <https://developer.apple.com/documentation/storekit/product/subscriptioninfo/bundledsubscriptions> (fetched 2026-12-23)
- Source: <https://developer.apple.com/documentation/storekit/product/subscriptioninfo/multiseatdatasharingconsenteligibility(originaltransactionid:)> (fetched 2026-12-23)

## Related

- [Product.SubscriptionInfo.Status](./product-subscriptioninfo-status.md)
- [Product.SubscriptionInfo.RenewalState](./product-subscriptioninfo-renewalstate.md)
- [Product](./product.md)
- [Multiseat subscriptions](./multiseat-subscriptions.md)
