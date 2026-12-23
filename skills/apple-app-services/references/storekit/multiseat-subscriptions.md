# Multiseat subscriptions

An auto-renewable subscription that a customer can buy in a quantity greater than one, where each unit is a seat that gives one person access. A multiseat purchase uses the same product ID as an individual purchase.

## Signature / Usage

```swift
guard product.supportsMultiSeatPurchase,
      let pricingTerms = product.subscription?.pricingTerms else {
    return
}

for terms in pricingTerms {
    guard case .seatBased(let seatPricing) = terms.pricingModel else {
        continue
    }
    for tier in seatPricing.priceTiers {
        let seats = tier.maximumSeats.map { "\(tier.minimumSeats)-\($0)" } ?? "\(tier.minimumSeats) or more"
        print("\(seats) seats: \(tier.billingInfo.displayPrice) per seat")
    }
}
```

```swift
let result = try await product.purchase(options: [.seats(12)])
```

```swift
struct InviteMembersView: View {
    let originalTransactionID: UInt64
    @State private var isPresentingInvitationSheet = false

    var body: some View {
        Button("Invite Members") {
            isPresentingInvitationSheet = true
        }
        .multiSeatInvitationSheet(
            isPresented: $isPresentingInvitationSheet,
            originalTransactionID: originalTransactionID
        )
    }
}
```

## Options / Props

### Multiseat API

"All platforms" means iOS, iPadOS, Mac Catalyst, macOS, tvOS, visionOS, and watchOS.

| Declaration | Availability | Description |
| --- | --- | --- |
| `Product.supportsMultiSeatPurchase: Bool` | 27.3+, all platforms | Whether multiseat purchases are allowed for the product |
| `Product.PurchaseOption.seats(_:)` | iOS 15.0+, macOS 12.0+, all platforms (back-deployed) | Total number of seats after the purchase |
| `Product.PurchaseOption.multiSeatInvitationSheetSuppressed(_:)` | iOS 15.0+, macOS 12.0+, all platforms (back-deployed) | Turns off the invitation sheet that follows a purchase with Apple-hosted invitations; takes effect on iOS / iPadOS / macOS 27.3+ (earlier versions still show the sheet) |
| `Transaction.multiSeatInfo` | 27.3+, all platforms | `invitationManagement`, `priceTiers` (`price`, `quantity`), `revokedSeatQuantity: Int?` |
| `Product.SubscriptionInfo.RenewalInfo.multiSeatInfo` | 27.3+, all platforms | `renewalPriceTiers` for the next renewal |
| `AppStore.presentMultiSeatInvitationSheet(from:originalTransactionID:)` | iOS / iPadOS / Mac Catalyst 27.3+ (`UIViewController`), macOS 27.3+ (`NSWindow`) | Invitation sheet |
| `multiSeatInvitationSheet(isPresented:originalTransactionID:onCompletion:)` | iOS / iPadOS / Mac Catalyst / macOS 27.3+ | SwiftUI invitation sheet |
| `AppStore.presentMultiSeatDataSharingConsentSheet(from:originalTransactionID:)` | iOS / iPadOS / Mac Catalyst 27.3+ (`UIViewController`), macOS 27.3+ (`NSWindow`) | Data sharing consent sheet |
| `multiSeatDataSharingConsentSheet(isPresented:originalTransactionID:onCompletion:)` | iOS / iPadOS / Mac Catalyst / macOS 27.3+ | SwiftUI data sharing consent sheet |
| `Product.SubscriptionInfo.multiSeatDataSharingConsentEligibility(originalTransactionID:)` | iOS / iPadOS / Mac Catalyst / macOS 27.3+ | Returns `.eligible` or `.ineligible(_:)` |

The `originalTransactionID` parameters are `UInt64`; pass the `originalID` of the subscription's transaction.

### MultiSeatDataSharingConsentEligibility.IneligibilityReason

| Value | Description |
| --- | --- |
| `alreadyConsented` | The group purchaser already shares group information with you. Do not ask again |
| `noOwnedActiveSubscription` | The person is not the group purchaser of an active multiseat subscription |
| `notAppleManaged` | The subscription does not use Apple-hosted invitations |

### Transaction.MultiSeatInfo.InvitationManagement

| Value | Description |
| --- | --- |
| `apple` | Apple hosts the invitations. Each member who joins gets their own transaction |
| `developer` | You host the invitations and manage seats with the App Store Server API. Invited members get no App Store transaction |

## Notes

- Group Purchases require Xcode 27.3 or later. Customers can buy multiseat subscriptions on iOS, iPadOS, and macOS; transactions that grant access arrive on every platform.
- Presenting the invitation sheet yourself requires iOS 27.3, iPadOS 27.3, or macOS 27.3 or later. In earlier versions, the system still presents the invitation sheet after a group purchase, even with `multiSeatInvitationSheetSuppressed(true)`.
- A group holds up to 100 people, including the group purchaser. Volume Purchasing (Apple Business / Apple School Manager) has no maximum group size.
- Decide each person's access from their own verified, unrevoked transaction, not from the group purchaser's. Iterate `Transaction.currentEntitlements`: it emits the latest transaction of subscriptions whose renewal state is `subscribed` or `inGracePeriod`. Do not reject a transaction only because its `expirationDate` has passed; during a Billing Grace Period the whole group keeps access while the group purchaser's `gracePeriodExpirationDate` (`gracePeriodExpiresDate` on the server) is in the future. If billing does not recover and the subscription expires, revoke access for everyone in the group.
- Corrected: the purchase guide describes the check only as "while its expiration date is in the future", which leaves out the grace period. The life cycle guide and the `currentEntitlements` and `RenewalState` pages include it, and this page follows them.
- Apple-hosted invited members and organization assignees have `ownershipType` `assigned`. For developer-hosted invitations your server is the source of truth.
- Read `invitationManagement` from the group purchaser's `multiSeatInfo` rather than relying on the app's current App Store Connect setting; existing subscriptions keep their original model.
- No API calculates the total price for a group size. Multiply each tier's per-seat price by the seats that fall in that tier and add the results. A transaction's `price` is the average price per seat.
- Only the group purchaser can reduce seats, in their subscription settings. A purchase with a total lower than the current seat count fails with `Product.PurchaseError.seatReductionNotAllowed`; a product that does not allow multiseat purchases fails with `multiSeatPurchaseDisabled`.
- Check eligibility again each time before presenting the data sharing consent sheet; otherwise it fails with `StoreKitError.unsupported`.
- If the person dismisses the invitation sheet without completing it, the call throws (or the completion handler receives) `StoreKitError.userCancelled`.
- Discrepancy in the official docs: the guide and the `multiSeatInvitationSheetSuppressed(_:)` page still name `subscriptionGroupID:` variants of the invitation and consent sheets, and the guide names a `multiSeatDataSharingConsentEligibility` instance property. The iOS & iPadOS 27.3 release notes (191322945) state that these APIs take the original transaction ID and that the property is no longer available. This page follows the release notes and the symbol pages.
- Source: <https://developer.apple.com/documentation/storekit/supporting-multiseat-purchases-in-your-app> (fetched 2026-12-23)
- Source: <https://developer.apple.com/documentation/storekit/product/purchaseoption/seats(_:)> (fetched 2026-12-23)
- Source: <https://developer.apple.com/documentation/storekit/product/supportsmultiseatpurchase> (fetched 2026-12-23)
- Source: <https://developer.apple.com/documentation/storekit/product/purchaseoption/multiseatinvitationsheetsuppressed(_:)> (fetched 2026-12-23)
- Source: <https://developer.apple.com/documentation/storekit/transaction/multiseatinfo-swift.property> (fetched 2026-12-23)
- Source: <https://developer.apple.com/documentation/storekit/product/subscriptioninfo/renewalinfo/multiseatinfo-swift.property> (fetched 2026-12-23)
- Source: <https://developer.apple.com/documentation/storekit/appstore/presentmultiseatinvitationsheet(from:originaltransactionid:)-297p2> (fetched 2026-12-23)
- Source: <https://developer.apple.com/documentation/storekit/appstore/presentmultiseatinvitationsheet(from:originaltransactionid:)-6bty5> (fetched 2026-12-23)
- Source: <https://developer.apple.com/documentation/storekit/appstore/presentmultiseatdatasharingconsentsheet(from:originaltransactionid:)-8pwjw> (fetched 2026-12-23)
- Source: <https://developer.apple.com/documentation/storekit/appstore/presentmultiseatdatasharingconsentsheet(from:originaltransactionid:)-4cvx8> (fetched 2026-12-23)
- Source: <https://developer.apple.com/documentation/storekit/product/subscriptioninfo/multiseatdatasharingconsenteligibility(originaltransactionid:)> (fetched 2026-12-23)
- Source: <https://developer.apple.com/documentation/swiftui/view/multiseatdatasharingconsentsheet(ispresented:originaltransactionid:oncompletion:)> (fetched 2026-12-23)
- Source: <https://developer.apple.com/documentation/swiftui/view/multiseatinvitationsheet(ispresented:originaltransactionid:oncompletion:)> (fetched 2026-12-23)
- Source: <https://developer.apple.com/documentation/storekit/managing-the-life-cycle-of-multiseat-subscriptions> (fetched 2026-12-23)
- Source: <https://developer.apple.com/documentation/storekit/transaction/currententitlements> (fetched 2026-12-23)
- Source: <https://developer.apple.com/documentation/storekit/product/subscriptioninfo/renewalstate> (fetched 2026-12-23)
- Source: <https://developer.apple.com/documentation/ios-ipados-release-notes/ios-ipados-27_3-release-notes> (fetched 2026-12-23)

## Related

- [Product.PurchaseOption](./product-purchaseoption.md)
- [Product.PurchaseError](./product-purchaseerror.md)
- [Transaction](./transaction.md)
- [Product.SubscriptionInfo](./product-subscriptioninfo.md)
- [AppStore](./appstore.md)
- [SubscriptionStoreView](./subscriptionstoreview.md)
