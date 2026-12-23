# AppStore

Namespace for App Store interactions: subscription management, device verification, payment capability checks, transaction sync, and offer code redemption.

## Signature / Usage

```swift
enum AppStore
```

```swift
// Check if user can make purchases
guard AppStore.canMakePayments else { return }

// Sync transactions (e.g., after account restore)
try await AppStore.sync()

// Show manage subscriptions sheet (iOS/iPadOS)
try await AppStore.showManageSubscriptions(in: windowScene)
```

## Options / Props

| Member | Type | Description |
|--------|------|-------------|
| `canMakePayments` | `static var Bool` | Whether the user can make In-App Purchases |
| `sync()` | `static func` | Synchronizes transaction info and subscription status with App Store |
| `showManageSubscriptions(in:)` | `static func` | Presents the manage subscriptions sheet for a `UIWindowScene` (iOS / iPadOS 15.0+, visionOS 1.0+; Mac Catalyst: declared 15.0+, usable 27.3+) |
| `showManageSubscriptions(in:subscriptionGroupID:)` | `static func` | Presents the sheet filtered to a specific subscription group (iOS / iPadOS 17.0+, visionOS 1.0+; Mac Catalyst: declared 17.0+, see Notes) |
| `deviceVerificationID` | `static var UUID?` | UUID for verifying signed data belongs to the current device |
| `ageRatingCode` | `static var Int?` | Current age rating code for the app |
| `showManageSubscriptions(from:)` | `static func` | Presents the sheet from an `NSWindow` (macOS 27.3+) |
| `showManageSubscriptions(from:subscriptionGroupID:)` | `static func` | Same, for a specific subscription group (macOS 27.3+) |
| `presentMerchandising(_:from:)` | `static func` | Displays a sheet that merchandises subscription bundles (iOS / iPadOS / Mac Catalyst / tvOS 26.0+, macOS 26.2+) |
| `presentMultiSeatInvitationSheet(from:originalTransactionID:)` | `static func` | Invitation sheet for a multiseat subscription (iOS / iPadOS / Mac Catalyst 27.3+ with `UIViewController`, macOS 27.3+ with `NSWindow`) |
| `presentMultiSeatDataSharingConsentSheet(from:originalTransactionID:)` | `static func` | Data sharing consent sheet (iOS / iPadOS / Mac Catalyst 27.3+ with `UIViewController`, macOS 27.3+ with `NSWindow`) |

## Notes

Available iOS 15.0+, iPadOS 15.0+, macOS 12.0+, tvOS 15.0+, watchOS 8.0+, visionOS 1.0+.

`AppStore.sync()` is equivalent to restoring purchases — call it in response to an explicit user action (e.g., "Restore Purchases" button), not automatically.

`showManageSubscriptions(in:)` is declared for Mac Catalyst 15.0+ (the `subscriptionGroupID:` variant for 17.0+), but its discussion sets stricter conditions on a Mac:

- Mac apps built with Mac Catalyst can use the method in Mac Catalyst 27.3 and later. Check with `if #available(macCatalyst 27.3, *)`.
- AppKit apps use `showManageSubscriptions(from:)` in macOS 27.3 and later.
- Earlier versions of macOS don't support the sheet, so don't show the user interface for this feature there.
- For iOS apps running on Apple silicon, don't show the user interface for this feature if `isiOSAppOnMac` is `true`.

The page of the `subscriptionGroupID:` variant doesn't repeat the Mac Catalyst condition. Because earlier versions of macOS don't support the sheet, apply the same check to it.

- Source: <https://developer.apple.com/documentation/storekit/appstore/showmanagesubscriptions(in:subscriptiongroupid:)> (fetched 2026-12-23)
- Source: <https://developer.apple.com/documentation/storekit/appstore/showmanagesubscriptions(in:)> (fetched 2026-12-23)
- Source: <https://developer.apple.com/documentation/storekit/appstore/showmanagesubscriptions(from:)> (fetched 2026-12-23)
- Source: <https://developer.apple.com/documentation/storekit/appstore/showmanagesubscriptions(from:subscriptiongroupid:)> (fetched 2026-12-23)
- Source: <https://developer.apple.com/documentation/storekit/appstore/presentmerchandising(_:from:)-hkrd> (fetched 2026-12-23)
- Source: <https://developer.apple.com/documentation/storekit/appstore/presentmerchandising(_:from:)-8bblo> (fetched 2026-12-23)
- Source: <https://developer.apple.com/documentation/storekit/appstore/presentmultiseatinvitationsheet(from:originaltransactionid:)-297p2> (fetched 2026-12-23)
- Source: <https://developer.apple.com/documentation/storekit/appstore/presentmultiseatinvitationsheet(from:originaltransactionid:)-6bty5> (fetched 2026-12-23)
- Source: <https://developer.apple.com/documentation/storekit/appstore/presentmultiseatdatasharingconsentsheet(from:originaltransactionid:)-8pwjw> (fetched 2026-12-23)
- Source: <https://developer.apple.com/documentation/storekit/appstore/presentmultiseatdatasharingconsentsheet(from:originaltransactionid:)-4cvx8> (fetched 2026-12-23)

## Related

- [AppTransaction](./apptransaction.md)
- [Transaction](./transaction.md)
- [Multiseat subscriptions](./multiseat-subscriptions.md)
