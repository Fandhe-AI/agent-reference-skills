# AgeRangeService

A request for the age range of a person logged onto the current device.

## Signature / Usage

```swift
struct AgeRangeService
static let shared: AgeRangeService

// iOS, iPadOS, Mac Catalyst
func requestAgeRange(ageGates threshold1: Int, _ threshold2: Int? = nil, _ threshold3: Int? = nil, in viewController: UIViewController) async throws -> AgeRangeService.Response

// macOS
func requestAgeRange(ageGates threshold1: Int, _ threshold2: Int? = nil, _ threshold3: Int? = nil, in window: NSWindow) async throws -> AgeRangeService.Response

enum Response {
    case declinedSharing
    case sharing(range: AgeRangeService.AgeRange)
}
```

```swift
import SwiftUI
import DeclaredAgeRange

@Environment(\.requestAgeRange) var requestAgeRange

func checkAgeRange() async {
    do {
        let response = try await requestAgeRange(ageGates: 13, 16)
        // Handle age range request response.
    } catch AgeRangeService.Error.invalidRequest {
        // Handle invalid request error.
    } catch AgeRangeService.Error.notAvailable {
        // Handle age range not available error.
    } catch {
        // Handle other errors.
    }
}
```

## Options / Props

| Member | Minimum OS | Description |
| --- | --- | --- |
| `shared` | iOS / iPadOS / Mac Catalyst / macOS 26.0 | Singleton instance. |
| `requestAgeRange(ageGates:_:_:in:)` (`UIViewController`) | iOS / iPadOS / Mac Catalyst 26.0 | Presents the system UI modally over the view controller. |
| `requestAgeRange(ageGates:_:_:in:)` (`NSWindow`) | macOS 26.0 | Presents the system UI attached to the window. |
| `Response.sharing(range:)` | 26.0 (iOS / iPadOS / Mac Catalyst / macOS) | The person shared their age range. |
| `Response.declinedSharing` | 26.0 | The person declined to share. |
| `Error.notAvailable` | 26.0 | The system was unable to share the age range. The case page says you receive it when the person is prompted and decides not to share. |
| `Error.invalidRequest` | 26.0 | The request contains invalid parameters or configuration. |
| `Error.declinedOnboarding` | 27.0 | The person dismissed or opted out of the system onboarding interface for age range sharing. |
| `Error.invalidAccount` | 27.0 | No Apple Account is signed in, or the account (for example managed or enterprise) isn't eligible. |
| `Error.network` | 27.0 | A network or server issue prevented the request; retry when conditions improve. |

## Notes

- Specify up to three age gates, which create up to four ranges. Each range must be at least two years in duration.
- The system may return age ranges that override your age gates based on the person's location and applicable regulations.
- Responses are cached. When a person crosses into a new range, the API keeps returning the previous range until the anniversary of their original declaration; the person can change this in Settings.
- Requires the Declared Age Range capability. See [Setup and testing](./setup-and-testing.md).
- Source: https://developer.apple.com/documentation/declaredagerange/agerangeservice (fetched 2026-12-26)
- Source: https://developer.apple.com/documentation/declaredagerange/requesting-people-share-their-age-range-with-your-app (fetched 2026-12-26)

## Related

- [AgeRange](./agerange.md)
- [SwiftUI actions](./swiftui-actions.md)
- [Regulatory features](./regulatory-features.md)
