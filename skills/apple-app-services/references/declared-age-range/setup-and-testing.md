# Setup and testing

Entitlement, sandbox scenarios, and related signals for age assurance.

## Signature / Usage

```swift
static var ageRatingCode: Int? { get async }   // StoreKit AppStore
```

```swift
func getAgeRatingCode() async -> Int? {
    guard let ageRatingCode = await AppStore.ageRatingCode else {
        print("Age rating code unavailable")
        return nil
    }
    return ageRatingCode
}
```

## Options / Props

| Item | Minimum OS | Description |
| --- | --- | --- |
| `com.apple.developer.declared-age-range` | iOS / iPadOS / macOS 26.0 | Boolean entitlement; add the Declared Age Range capability in Xcode. |
| `AppStore.ageRatingCode` | iOS / iPadOS / Mac Catalyst / macOS / tvOS / visionOS / watchOS 26.2 | Current age rating code of the app; compare with the last known value. |
| `RESCIND_CONSENT` | — | App Store Server Notifications V2 `notificationType` sent when a parent or guardian withdraws consent. |

### Sandbox test cases

Developer Mode > Settings > Developer > Sandbox Apple Account > Manage > **Age Assurance** (or **Revoke App Consent**). Age ranges are inclusive.

| Test case | Lower | Upper | Age declaration | Significant change notification | PermissionKit response |
| --- | --- | --- | --- | --- | --- |
| Under 13, age confirmed, approved | — | 12 | `confirmed` | True | `approve` |
| 13-15, age confirmed, approved | 13 | 15 | `confirmed` | True | `approve` |
| 16-17, age confirmed, declined | 16 | 17 | `confirmed` | True | `decline` |
| 18+, not confirmed, not applicable | 18 | — | `selfDeclared` | False | `AskError.notAvailable` |
| 18+, confirmed, not applicable | 18 | — | `confirmed` | False | `AskError.notAvailable` |
| 18+, confirmed, applicable | 18 | — | `confirmed` | True | `AskError.notAvailable` |

## Notes

- For 18+ cases, PermissionKit throws `AskError.notAvailable` instead of returning a choice.
- In iOS 26.5 and later, sandbox scenarios for people under 18 return `.confirmed`.
- **Revoke App Consent** takes your bundle ID and triggers a `RESCIND_CONSENT` notification to your server (the payload has `appData` with `bundleId` and `environment`). Restrict the child's access to consent-gated features when you receive it. Apple says it prevents the app from launching after revocation.
- If the age rating changed, consider informing parents or guardians with [Significant change](../permissionkit/significant-change.md).
- The age assurance page states that to use all the related frameworks, build against the iOS 26.2 / iPadOS 26.2 SDKs or later with Xcode 26.2 (17C52) or later.
- Source: https://developer.apple.com/documentation/bundleresources/entitlements/com.apple.developer.declared-age-range (fetched 2026-12-26)
- Source: https://developer.apple.com/documentation/storekit/testing-age-assurance-in-sandbox (fetched 2026-12-26)
- Source: https://developer.apple.com/documentation/storekit/appstore/ageratingcode (fetched 2026-12-26)
- Source: https://developer.apple.com/support/age-assurance/ (fetched 2026-12-26)

## Related

- [AgeRangeService](./agerangeservice.md)
- [AppStore](../storekit/appstore.md)
