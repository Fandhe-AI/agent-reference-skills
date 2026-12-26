# PermissionQuestion

A class that captures a permission question posed by a person.

## Signature / Usage

```swift
final class PermissionQuestion<Topic> where Topic : QuestionTopic

convenience init(handle: CommunicationHandle)
convenience init(handles: [CommunicationHandle])
convenience init(communicationTopic: Topic)
convenience init(significantAppUpdateTopic: Topic)

struct PermissionChoice
struct PermissionResponse<Topic> where Topic : QuestionTopic
protocol QuestionTopic : Decodable, Encodable
```

```swift
let topic = SignificantAppUpdateTopic(description: versionManager.changesDescription)
parentalQuestion = PermissionQuestion(significantAppUpdateTopic: topic)
```

## Options / Props

| Member | Type | Description |
| --- | --- | --- |
| `id` / `topic` | `UUID` / `Topic` | Identifier and topic. |
| `choices` | `[PermissionChoice]` | Possible answers. |
| `defaultChoice` | `PermissionChoice` | Defaults to the most restrictive choice; must be one of `choices`. |
| `expirationDate` | `Date?` | After this date the recipient can no longer respond. |
| `PermissionChoice.answer` | `PermissionChoice.Answer` (`approval`, `denial`) | Used by the system to style the choice. |
| `PermissionChoice.approve` / `decline` | `PermissionChoice` | System-preferred choices. |
| `PermissionChoice.id` / `title` | `String` | Identifier and displayed title. |
| `PermissionResponse.question` / `choice` | | The original question and the chosen answer. |

## Notes

- Minimum OS: `PermissionQuestion`, `PermissionChoice`, `PermissionResponse`, and `QuestionTopic` are iOS / iPadOS / Mac Catalyst / macOS / visionOS 26.0; `init(significantAppUpdateTopic:)` is 26.2.
- The snippet above is from Apple's sample code.
- Source: https://developer.apple.com/documentation/permissionkit/permissionquestion (fetched 2026-12-26)
- Source: https://developer.apple.com/documentation/permissionkit/permissionchoice (fetched 2026-12-26)
- Source: https://developer.apple.com/documentation/permissionkit/permissionresponse (fetched 2026-12-26)
- Source: https://developer.apple.com/documentation/declaredagerange/implementing-age-assurance-and-permissions (fetched 2026-12-26)

## Related

- [AskCenter](./askcenter.md)
- [Communication permissions](./communication.md)
