# AskCenter

A class that manages permission requests you send to parents or guardians for approval.

## Signature / Usage

```swift
final class AskCenter
static let shared: AskCenter

final func ask(_ question: PermissionQuestion<CommunicationTopic>, in viewController: UIViewController) async throws
final func ask(_ question: PermissionQuestion<SignificantAppUpdateTopic>, in viewController: UIViewController) async throws
final func ask(_ question: PermissionQuestion<CommunicationTopic>, in window: NSWindow) async throws      // macOS
final func ask(_ question: PermissionQuestion<SignificantAppUpdateTopic>, in window: NSWindow) async throws // macOS
final func responses<Topic>(for topicType: Topic.Type) -> some AsyncSequence<PermissionResponse<Topic>, Never> where Topic : QuestionTopic
```

```swift
for await response in AskCenter.shared.responses(for: SignificantAppUpdateTopic.self) {
    guard response.choice.answer == .approval else {
        return
    }
    versionManager.handleAllChanges()
}
```

## Options / Props

| Member | Minimum OS | Description |
| --- | --- | --- |
| `shared`, `responses(for:)` | iOS / iPadOS / Mac Catalyst / macOS / visionOS 26.2 | Shared instance; registers the topic type and returns responses. |
| `ask(_:in:)` (`UIViewController`) | iOS / iPadOS / visionOS 26.2 | Asks the person to send the question to a parent or guardian. |
| `ask(_:in:)` (`NSWindow`) | macOS 26.2 | Same on macOS. |
| `askSignificantChangePermission(for:permissionFlow:in:)` | iOS / iPadOS / visionOS 27.0 (`UIViewController`), macOS 27.0 (`NSWindow`) | Requests significant app update permission with a given flow and returns a `PermissionResult`. See [Significant change](./significant-change.md). |
| `AskError.unknown` / `communicationLimitsNotEnabled` / `contactSyncNotSetup` / `invalidQuestion` | 26.1 (iOS / iPadOS / Mac Catalyst / macOS / visionOS) | Errors when asking to send a question. |
| `AskError.notAvailable` | 26.2 | No description on the page. In the sandbox, thrown for adult users. |
| `AskError.systemError(underlyingError:)` | 26.1 | Deprecated: the underlying error is now propagated directly. The page gives no deprecation version. |
| `AskError.errorDescription` | 26.1 | Localized description. |

## Notes

- The declaration of the `UIViewController` overloads lists Mac Catalyst, but the page's availability list doesn't give a Mac Catalyst version.
- Listen for responses promptly after launch.
- The snippet above is from Apple's sample code; `versionManager` belongs to that sample.
- Source: https://developer.apple.com/documentation/permissionkit/askcenter (fetched 2026-12-26)
- Source: https://developer.apple.com/documentation/permissionkit/askerror (fetched 2026-12-26)
- Source: https://developer.apple.com/documentation/declaredagerange/implementing-age-assurance-and-permissions (fetched 2026-12-26)

## Related

- [PermissionQuestion](./permissionquestion.md)
- [Significant change](./significant-change.md)
