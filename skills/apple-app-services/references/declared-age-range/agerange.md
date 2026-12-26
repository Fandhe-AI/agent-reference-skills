# AgeRangeService.AgeRange

Information about a person's age range based on their response to an age range request.

## Signature / Usage

```swift
struct AgeRange {
    var lowerBound: Int?
    var upperBound: Int?
    var ageRangeDeclaration: AgeRangeService.AgeRangeDeclaration?
    var activeParentalControls: AgeRangeService.ParentalControls
}
```

```swift
import SwiftUI
import DeclaredAgeRange

@Environment(\.requestAgeRange) var requestAgeRange

func checkCommunicationLimits() async {
    do {
        let response = try await requestAgeRange(ageGates: 13)

        guard case let .sharing(ageRange) = response else {
            // Person declined sharing.
            return
        }

        if ageRange.activeParentalControls.contains(.communicationLimits) {
            // Child has communication limits turned on.
            // Use PermissionKit to request messaging permissions.
        }
    } catch {
        // Handle error.
    }
}
```

## Options / Props

| Member | Minimum OS (iOS / iPadOS / Mac Catalyst / macOS) | Description |
| --- | --- | --- |
| `lowerBound` | 26.0 | Highest of your age gates that the person meets or exceeds. `nil` means below the lowest gate. |
| `upperBound` | 26.0 | Upper bound of the range. `nil` means the person meets or exceeds the highest gate. |
| `ageRangeDeclaration` | 26.0 | How the age range was set. |
| `activeParentalControls` | 26.0 | Parental controls active on the device. |
| `AgeRangeDeclaration.selfDeclared` | 26.0 | The person signed in to iCloud set their own age range. |
| `AgeRangeDeclaration.guardianDeclared` | 26.0 | A parent, guardian, or Family Organizer set the range. |
| `AgeRangeDeclaration.confirmed` | 26.5 | The declaration was confirmed (selfie, credit card, or government ID). |
| `AgeRangeDeclaration.paymentChecked` / `governmentIDChecked` / `checkedByOtherMethod` | 26.2 | Self-set, checked by the named method. Listed under "Deprecated" in the enum's topics. |
| `AgeRangeDeclaration.guardianPaymentChecked` / `guardianGovernmentIDChecked` / `guardianCheckedByOtherMethod` | 26.2 | Set by a parent or guardian, checked by the named method. Listed under "Deprecated" in the enum's topics. |
| `ParentalControls.communicationLimits` | 26.0 | Communication restrictions are enabled in Screen Time. |
| `ParentalControls.significantAppChangeApprovalRequired` | 26.2, deprecated 26.4 | Use `requiredRegulatoryFeatures` and check for `significantAppChangeRequiresParentalConsent` instead. |

## Notes

- `ParentalControls` is an `OptionSet` (`init(rawValue: Int)`, `rawValue`, and `description` for debugging).
- If `activeParentalControls` is empty, either parental controls aren't enabled as part of the response or the person's age doesn't fall into the reporting range for the region. The age of legal adulthood varies by region.
- Treat the response as a range; don't infer an exact age.
- Apple's age assurance support page says that on iOS / iPadOS 26.5 and later, a confirmed age returns the single `confirmed` value, and `paymentChecked` and `governmentIDChecked` aren't returned for these people. Handle the new value and rebuild against the 26.5 SDKs or later.
- Declaration data is based on information declared by the person or a parent or guardian, possibly confirmed by another method. Apple states that you are solely responsible for compliance with applicable laws.
- Source: https://developer.apple.com/documentation/declaredagerange/agerangeservice/agerange (fetched 2026-12-26)
- Source: https://developer.apple.com/documentation/declaredagerange/agerangeservice/agerangedeclaration (fetched 2026-12-26)
- Source: https://developer.apple.com/documentation/declaredagerange/agerangeservice/parentalcontrols (fetched 2026-12-26)
- Source: https://developer.apple.com/support/age-assurance/ (fetched 2026-12-26)

## Related

- [AgeRangeService](./agerangeservice.md)
- [Regulatory features](./regulatory-features.md)
