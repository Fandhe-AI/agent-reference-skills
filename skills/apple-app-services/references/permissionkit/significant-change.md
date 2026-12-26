# Significant Change API

Requests parental or guardian consent for a child to continue using an app after a significant update.

## Signature / Usage

```swift
struct SignificantAppUpdateTopic
init(description: String)

// AskCenter
@MainActor final func askSignificantChangePermission(for question: PermissionQuestion<SignificantAppUpdateTopic>, permissionFlow: PermissionFlow, in viewController: UIViewController) async throws -> PermissionResult
@MainActor final func askSignificantChangePermission(for question: PermissionQuestion<SignificantAppUpdateTopic>, permissionFlow: PermissionFlow, in window: NSWindow) async throws -> PermissionResult

enum PermissionFlow { case acknowledgmentAlert, approveInPerson, askToApprove }
enum PermissionResult {
    case approveInPerson(approved: Bool)
    case askToApprove(didSend: Bool)
    case cancel
}
```

```swift
// Specific
let topic = SignificantAppUpdateTopic(
     description: "This update adds video calling and location sharing features."
)

// Vague
let topic = SignificantAppUpdateTopic(
    description: "We've made improvements to the app."
)
```

## Options / Props

| Member | Minimum OS | Description |
| --- | --- | --- |
| `SignificantAppUpdateTopic` (`init(description:)`, `description`, `id`) | iOS / iPadOS / Mac Catalyst / macOS / visionOS 26.2 | Topic describing the change. |
| `PermissionQuestion(significantAppUpdateTopic:)` | 26.2 | Builds the question. |
| `AskCenter.askSignificantChangePermission(for:permissionFlow:in:)` (`UIViewController`) | iOS / iPadOS / visionOS 27.0 | Requests that the child send the question, using the given flow. |
| `AskCenter.askSignificantChangePermission(for:permissionFlow:in:)` (`NSWindow`) | macOS 27.0 | Same on macOS. |
| `PermissionFlow.acknowledgmentAlert` | 27.0 | Shows the "Ask to Approve / Approve in Person / Cancel" alert first, then routes into the chosen path. |
| `PermissionFlow.approveInPerson` | 27.0 | Goes to Approve-in-Person, prompting for the Screen Time passcode. |
| `PermissionFlow.askToApprove` | 27.0 | Goes to the Messages compose sheet. |
| `PermissionResult.approveInPerson(approved:)` / `askToApprove(didSend:)` / `cancel` | 27.0 | The person's resolved action. |

## Notes

- Use concise, understandable language; parents and guardians see the description when deciding. You determine what constitutes a significant update based on applicable regulations.
- Check `requiredRegulatoryFeatures` for `significantAppChangeRequiresParentalConsent` first. See [Regulatory features](../declared-age-range/regulatory-features.md).
- Until the parent or guardian consents, the app must keep the child from accessing the significant update (Apple's age assurance FAQ).
- Apple's page says the Significant Change API for Texas requires iOS or iPadOS 26.2 or later and applies to new Apple Accounts created on or after June 4, 2026.
- Source: https://developer.apple.com/documentation/permissionkit/significantappupdatetopic (fetched 2026-12-26)
- Source: https://developer.apple.com/documentation/permissionkit/askcenter/asksignificantchangepermission(for:permissionflow:in:)-nm9w (fetched 2026-12-26)
- Source: https://developer.apple.com/documentation/permissionkit/permissionflow (fetched 2026-12-26)
- Source: https://developer.apple.com/documentation/permissionkit/permissionresult (fetched 2026-12-26)
- Source: https://developer.apple.com/support/age-assurance/ (fetched 2026-12-26)

## Related

- [AskCenter](./askcenter.md)
- [PermissionButton](./permissionbutton.md)
