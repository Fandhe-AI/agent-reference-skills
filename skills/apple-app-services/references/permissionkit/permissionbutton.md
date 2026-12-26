# PermissionButton

A button that presents a system UI to a parent or guardian to ask for an exception to a child's communication limits.

## Signature / Usage

```swift
@MainActor @preconcurrency struct PermissionButton<Topic, Label> where Topic : QuestionTopic, Label : View

init(question: PermissionQuestion<Topic>, @ViewBuilder label: @escaping () -> Label) where Topic == CommunicationTopic
init(question: PermissionQuestion<Topic>, @ViewBuilder label: @escaping () -> Label) where Topic == SignificantAppUpdateTopic
init(question: PermissionQuestion<Topic>, permissionFlow: PermissionFlow, onPermissionResult: @escaping (Result<PermissionResult, any Error>) -> Void, @ViewBuilder label: @escaping () -> Label) where Topic == SignificantAppUpdateTopic

// EnvironmentValues
var askPermission: AskPermissionAction { get }
@MainActor func callAsFunction<Topic>(_ question: PermissionQuestion<Topic>) async throws where Topic : QuestionTopic
```

## Options / Props

| Member | Minimum OS (iOS / iPadOS / Mac Catalyst / macOS / visionOS) | Description |
| --- | --- | --- |
| `PermissionButton` with `init(question:label:)` | 26.2 | Communication or significant update question. |
| `init(question:permissionFlow:onPermissionResult:label:)` | 27.0 | Presents a given flow and reports the result. |
| `askPermission` / `AskPermissionAction` | 26.5 | Sends a question; throws if it can't be sent. |
| `CommunicationLimitsButton` | 26.0 | `init(question:label:)` for a `CommunicationTopic` question. Listed under "Deprecated APIs" in the framework index; its page shows no deprecation version. |

## Notes

- Apple's `AskPermissionAction` overview shows `try await askPermission(question)` directly inside a `Button` closure. Because the call is asynchronous and throwing, wrap it in a `Task` and handle the error.
- Source: https://developer.apple.com/documentation/permissionkit/permissionbutton (fetched 2026-12-26)
- Source: https://developer.apple.com/documentation/permissionkit/askpermissionaction (fetched 2026-12-26)
- Source: https://developer.apple.com/documentation/swiftui/environmentvalues/askpermission (fetched 2026-12-26)

## Related

- [Significant change](./significant-change.md)
- [AskCenter](./askcenter.md)
