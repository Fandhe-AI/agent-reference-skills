# Communication permissions

Topics and limits for asking a parent or guardian about a child's communication.

## Signature / Usage

```swift
struct CommunicationTopic
init(personInformation: [CommunicationTopic.PersonInformation])
init(personInformation: [CommunicationTopic.PersonInformation], actions: Set<CommunicationTopic.Action>)

struct CommunicationHandle
init(value: String, kind: CommunicationHandle.Kind)

final class CommunicationLimits
static let current: CommunicationLimits
final func isKnownHandle(_ handle: CommunicationHandle) async -> Bool
final func knownHandles(in handles: Set<CommunicationHandle>) async -> Set<CommunicationHandle>
```

```swift
let question = PermissionQuestion<CommunicationTopic>
(handle: .init(value: "dragonslayer42", kind: .custom))
```

## Options / Props

| Member | Type | Description |
| --- | --- | --- |
| `CommunicationTopic.actions` | `Set<CommunicationTopic.Action>` | `audioCall`, `beFollowed`, `call`, `chat`, `communicate`, `connect`, `follow`, `friend`, `message`, `videoCall`. |
| `CommunicationTopic.personInformation` | `[CommunicationTopic.PersonInformation]` | People concerned. |
| `PersonInformation.init(handle:nameComponents:avatarImage:)` | | `nameComponents: PersonNameComponents? = nil`, `avatarImage: CGImage? = nil`. |
| `CommunicationHandle.value` / `kind` | `String` / `Kind` (`phoneNumber`, `emailAddress`, `custom`) | Contact identifier. |
| `CommunicationLimits.updates` | `some AsyncSequence<PermissionResponse<CommunicationTopic>, Never>` | Deprecated: use `AskCenter.responses(for:)`. |
| `CommunicationLimits.ask(_:in:)` | | Deprecated: use `AskCenter.ask(_:in:)`. |

## Notes

- Minimum OS: iOS / iPadOS / Mac Catalyst / macOS / visionOS 26.0. The deprecated `CommunicationLimits.ask(_:in:)` is iOS / iPadOS / visionOS 26.0 (`UIViewController`) and macOS 26.0 (`NSWindow`). The pages give no deprecation versions.
- Communication experiences with PermissionKit are only available using iMessage.
- `knownHandles(in:)` requires a non-empty bundle identifier.
- The snippet above is from Apple's "Creating a communication experience" article. Other snippets in that article use names that don't match the symbol pages (`permissionResponses`, a `PermissionChoice(id:title:answer:)` initializer not listed in the topics, `.decline` as an answer), so follow the symbol pages.
- Source: https://developer.apple.com/documentation/permissionkit/creating-a-communication-experience (fetched 2026-12-26)
- Source: https://developer.apple.com/documentation/permissionkit/communicationtopic (fetched 2026-12-26)
- Source: https://developer.apple.com/documentation/permissionkit/communicationhandle (fetched 2026-12-26)
- Source: https://developer.apple.com/documentation/permissionkit/communicationlimits (fetched 2026-12-26)

## Related

- [PermissionQuestion](./permissionquestion.md)
- [AskCenter](./askcenter.md)
