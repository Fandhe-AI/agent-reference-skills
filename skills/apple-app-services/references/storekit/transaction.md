# Transaction

Information that represents the customer's purchase of a product in your app.

## Signature / Usage

```swift
struct Transaction
```

```swift
// Listen for new/updated transactions at app launch
Task(priority: .background) {
    for await verificationResult in Transaction.updates {
        guard case .verified(let transaction) = verificationResult else { continue }
        // Deliver content
        await transaction.finish()
    }
}

// Check current entitlements
for await result in Transaction.currentEntitlements {
    if case .verified(let transaction) = result {
        // Grant access
    }
}
```

## Options / Props

| Member | Type | Description |
|--------|------|-------------|
| `id` | `UInt64` | Unique transaction identifier |
| `originalID` | `UInt64` | Original transaction ID (consistent across renewals) |
| `productID` | `String` | Product identifier |
| `productType` | `Product.ProductType` | Type of In-App Purchase |
| `purchaseDate` | `Date` | Date of purchase |
| `expirationDate` | `Date?` | Subscription expiration date |
| `isUpgraded` | `Bool` | Whether a higher-tier subscription was purchased |
| `revocationDate` | `Date?` | Date the transaction was revoked |
| `revocationReason` | `Transaction.RevocationReason?` | Reason for revocation |
| `appAccountToken` | `UUID?` | UUID linking purchase to your backend account |
| `environment` | `AppStore.Environment` | App Store environment (production, sandbox, xcode) |
| `signedDate` | `Date` | Date the JWS was signed by the App Store |
| `ownershipType` | `Transaction.OwnershipType` | `.purchased`, `.familyShared`, or `.assigned` (access through an organization or group) |
| `purchasedQuantity` | `Int` | Number of purchased seats or consumable products |
| `multiSeatInfo` | `Transaction.MultiSeatInfo?` | Invitation model, price tiers, and revoked seats of a multiseat subscription (27.3+) |
| `revocationType` | `Transaction.RevocationType?` | Type of refund or revocation, including `.assignmentRevocation` (26.4+) |
| `additionalTransactionReason` | `Transaction.AdditionalTransactionReason?` | Why more than one transaction represents the period, such as `.seatAddition` (27.3+) |
| `billingPlanType` | `SubscriptionInfo.BillingPlanType?` | Billing plan type (26.4+) |
| `commitmentInfo` | `Transaction.CommitmentInfo?` | Commitment information (26.4+) |

## Notes

Available iOS 15.0+, iPadOS 15.0+, macOS 12.0+, tvOS 15.0+, watchOS 8.0+, visionOS 1.0+.

The App Store signs transactions in JWS format; StoreKit automatically verifies them and wraps in `VerificationResult`. Always call `transaction.finish()` after delivering content. Use `Transaction.updates` for ongoing listener and `Transaction.currentEntitlements` to restore state at launch.

Key sequences: `Transaction.updates`, `Transaction.currentEntitlements`, `Transaction.all`, `Transaction.unfinished`.

When `additionalTransactionReason` isn't `nil`, evaluate every transaction in the period together to get the number of seats. For a multiseat subscription, `price` is the average price per seat; add up `multiSeatInfo.priceTiers` instead of multiplying `price` by `purchasedQuantity`.

- Source: <https://developer.apple.com/documentation/storekit/transaction/multiseatinfo-swift.property> (fetched 2026-12-23)
- Source: <https://developer.apple.com/documentation/storekit/transaction/additionaltransactionreason-swift.property> (fetched 2026-12-23)
- Source: <https://developer.apple.com/documentation/storekit/transaction/revocationtype-swift.property> (fetched 2026-12-23)
- Source: <https://developer.apple.com/documentation/storekit/transaction/purchasedquantity> (fetched 2026-12-23)
- Source: <https://developer.apple.com/documentation/storekit/transaction/ownershiptype-swift.struct/assigned> (fetched 2026-12-23)
- Source: <https://developer.apple.com/documentation/storekit/transaction/billingplantype> (fetched 2026-12-23)
- Source: <https://developer.apple.com/documentation/storekit/transaction/commitmentinfo-swift.property> (fetched 2026-12-23)

## Related

- [Transaction.updates](./transaction-updates.md)
- [Transaction.currentEntitlements](./transaction-currententitlements.md)
- [VerificationResult](./verificationresult.md)
- [Product](./product.md)
- [Multiseat subscriptions](./multiseat-subscriptions.md)
