# SwiftUI actions

Environment actions that request an age range or present a significant update acknowledgment.

## Signature / Usage

```swift
var requestAgeRange: DeclaredAgeRangeAction { get }                         // EnvironmentValues
func callAsFunction(ageGates threshold1: Int, _ threshold2: Int? = nil, _ threshold3: Int? = nil) async throws -> AgeRangeService.Response

var showSignificantUpdateAcknowledgment: SignificantUpdateAction { get }    // EnvironmentValues
func callAsFunction(updateDescription: String) async throws

// AgeRangeService (UIKit)
@MainActor func showSignificantUpdateAcknowledgment(in windowScene: UIWindowScene, updateDescription: String) async throws
```

```swift
import SwiftUI
import DeclaredAgeRange

@Environment(\.requestAgeRange) var requestAgeRange

func checkAgeRange() async {
    do {
        let response = try await requestAgeRange(ageGates: 18)

        guard case let .sharing(ageRange) = response else {
            // Person declined sharing.
            return
        }

        if let upperBound = ageRange.upperBound, upperBound < 18 {
            // Person is under 18; enable age-appropriate experience.
            // Notify parents or guardians of significant changes.
        } else {
            // Person is over 18; grant full access.
        }
    } catch {
        // Handle error.
    }
}
```

## Options / Props

| Member | Minimum OS | Description |
| --- | --- | --- |
| `EnvironmentValues.requestAgeRange` / `DeclaredAgeRangeAction` | iOS / iPadOS / Mac Catalyst / macOS 26.0 | Requests an age range without managing the presentation context. |
| `EnvironmentValues.showSignificantUpdateAcknowledgment` / `SignificantUpdateAction` | iOS / iPadOS / Mac Catalyst 26.4 | Presents the system acknowledgment sheet. |
| `AgeRangeService.showSignificantUpdateAcknowledgment(in:updateDescription:)` | iOS / iPadOS / Mac Catalyst 26.4 | UIKit form; `updateDescription` should explain what changed and why acknowledgment is required. Throws if the feature isn't available. |

## Notes

- Check `requiredRegulatoryFeatures` for `significantAppChangeRequiresAdultNotification` before showing the acknowledgment.
- The acknowledgment APIs aren't listed for macOS. Apple's article shows a "UIKit and AppKit" example that mentions `NSWindow`, but the published declaration takes only `UIWindowScene`.
- Source: https://developer.apple.com/documentation/swiftui/environmentvalues/requestagerange (fetched 2026-12-26)
- Source: https://developer.apple.com/documentation/declaredagerange/declaredagerangeaction (fetched 2026-12-26)
- Source: https://developer.apple.com/documentation/swiftui/environmentvalues/showsignificantupdateacknowledgment (fetched 2026-12-26)
- Source: https://developer.apple.com/documentation/declaredagerange/agerangeservice/showsignificantupdateacknowledgment(in:updatedescription:) (fetched 2026-12-26)

## Related

- [AgeRangeService](./agerangeservice.md)
- [Regulatory features](./regulatory-features.md)
