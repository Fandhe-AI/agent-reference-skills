# Regulatory features

Checks whether age-related obligations apply to the person using your app.

## Signature / Usage

```swift
var isEligibleForAgeFeatures: Bool { get async throws }
var requiredRegulatoryFeatures: Set<AgeRangeService.RegulatoryFeature> { get async throws }

enum RegulatoryFeature {
    case declaredAgeRangeRequired
    case significantAppChangeRequiresAdultNotification
    case significantAppChangeRequiresParentalConsent
}
```

```swift
import SwiftUI
import DeclaredAgeRange

func checkRegulatoryRequirements() async {
    do {
        let requiredFeatures = try await AgeRangeService.shared.requiredRegulatoryFeatures

        if requiredFeatures.contains(.declaredAgeRangeRequired) {
            // You must request the person's age range.
            // Implement age range request flow.
        }

        if requiredFeatures.contains(.significantAppChangeRequiresParentalConsent) {
            // Significant app changes require parental or guardian consent.
            // Use PermissionKit to request consent from parents or guardians.
        }

        if requiredFeatures.contains(.significantAppChangeRequiresAdultNotification) {
            // You must notify the adult of your app's significant changes.
            // Present appropriate notification UI.
        }
    } catch {
        // Handle error.
    }
}
```

## Options / Props

| Member | Minimum OS (iOS / iPadOS / Mac Catalyst / macOS) | Description |
| --- | --- | --- |
| `isEligibleForAgeFeatures` | 26.2 | `true` when your app needs to support age assurance for the current user. Returns `false` on macOS. Throws `AgeRangeService.Error.notAvailable` if unavailable. |
| `requiredRegulatoryFeatures` | 26.4 | Regulatory features that apply to the person's region and account settings. Throws `notAvailable` if the service is unavailable. |
| `declaredAgeRangeRequired` | 26.4 | The person is required to share their age range with your app. |
| `significantAppChangeRequiresAdultNotification` | 26.4 | Adults must acknowledge your app's significant change. |
| `significantAppChangeRequiresParentalConsent` | 26.4 | A parent or guardian must acknowledge and consent to a significant change. |

## Notes

- On macOS, `isEligibleForAgeFeatures` returns `false` because the system doesn't require age assurance there; you can still call `requestAgeRange`.
- In regulated regions the system can provide the age range automatically (the person can't decline), and the region's age gates may differ from the ones you pass.
- You determine what constitutes a significant update based on applicable regulations. Apple directs compliance questions to your legal counsel.
- Apple's age assurance page (fetched 2026-12-26) lists these OS requirements for automatic age category sharing. They are separate from the API availability above:
  - Brazil: shared when the person (or a parent or guardian) agrees; iOS or iPadOS 27.1 or later.
  - Texas: from June 4, 2026, for Apple Accounts created on or after that date; iOS or iPadOS 27.4 or later (27.4 was in beta on 2026-12-26).
  - California: from January 1, 2027, for Apple Accounts created on or after that date; iOS, iPadOS, or macOS 27.3 or later.
  - Alabama, Utah, Louisiana: "Coming soon". For Alabama HB161, the page says Apple is pausing rollout of its compliance solution.
  - Indonesia and the United Arab Emirates: new requirements for Apple Accounts "will soon apply".
- Source: https://developer.apple.com/support/age-assurance/ (fetched 2026-12-26)
- Source: https://developer.apple.com/documentation/declaredagerange/agerangeservice/iseligibleforagefeatures (fetched 2026-12-26)
- Source: https://developer.apple.com/documentation/declaredagerange/agerangeservice/requiredregulatoryfeatures (fetched 2026-12-26)

## Related

- [SwiftUI actions](./swiftui-actions.md)
- [Significant change](../permissionkit/significant-change.md)
