---
source: https://developer.apple.com/documentation/sirievaluations/siritranscript
---

# SiriTranscript

The immutable record of one scenario’s execution, for custom evaluators.

## Signature / Usage

```swift
struct SiriTranscript
let turns: [SiriTranscript.Turn]
func turn(for id: UUID) -> SiriTranscript.Turn?
```

```swift
func ranIntentCount(for turn: UserTurn, in subject: SiriScenarioSubject) -> Int? {
    // Look up the recorded turn by the identifier. A turn the run
    // never reaches has no record.
    guard let recorded = subject.siriTranscript.turn(for: turn.id) else {
        return nil
    }

    // Count the calls that run, not the ones that stop to ask a
    // question or fail.
    return recorded.intentInvocations
        .filter { $0.value.outcome.ran }
        .count
}
```

## Options / Props

| Member | Declaration | Description |
| --- | --- | --- |
| `Turn.id` | `let id: UUID` | ID of the user turn that produced it. |
| `Turn.intentInvocations` | `let intentInvocations: [SiriTranscript.Observation<SiriTranscript.IntentInvocation>]` | Intents Siri invoked, with bound arguments. |
| `Turn.foundEntities` | `let foundEntities: [SiriTranscript.Observation<AnyAppEntity>]` | Entities surfaced by search or resolution. |
| `Turn.onScreenEntities` | `let onScreenEntities: [SiriTranscript.Observation<AnyAppEntity>]` | Onscreen context. |
| `Turn.loadedSkills` | `let loadedSkills: [SiriTranscript.Observation<SkillDefinition>]` | App skills loaded. |
| `Turn.response` | `let response: SiriTranscript.Observation<String>` | Siri's concluding reply. |
| `IntentInvocation.intent` | `let intent: AnyAppIntent` | The invoked intent. |
| `IntentInvocation.arguments` | `let arguments: [String : String]` | Arguments as report text; grading doesn't read it. |
| `IntentInvocation.result` | `let result: SiriTranscript.Observation<any IntentValueExpressing>?` | Returned value, or `nil`. |
| `IntentInvocation.outcome` | `let outcome: SiriTranscript.IntentInvocation.Outcome` | `succeeded`, `failed`, `needsInput`, `awaitingConfirmation`, `unknown`, `unreported`; `ran` and `committed` are Boolean helpers. |
| `Observation.value` / `timestamp` | `let value: Value` / `let timestamp: Date` | All observations share one timestamp. |

## Notes

- Minimum OS: iOS / iPadOS / macOS / visionOS 27.3.
- Look turns up by identifier, not position. An unreached turn is absent.
- Calls, entities, and skills are recorded only for apps your expectations name, never Apple's apps; a missing call or skill isn't proof Siri didn't use it. Replies, arguments, and nested values aren't filtered by app.
- Grading treats `unknown` as having run; `unreported` satisfies no `Calls` and counts as committed for `.disallowed`.
- Source: https://developer.apple.com/documentation/sirievaluations/siritranscript (fetched 2026-12-26)
- Source: https://developer.apple.com/documentation/sirievaluations/siritranscript/turn (fetched 2026-12-26)
- Source: https://developer.apple.com/documentation/sirievaluations/siritranscript/intentinvocation (fetched 2026-12-26)

## Related

- [Running and grading](./running-and-grading.md)
- [AnyAppIntent](../testing/anyappintent.md)
- [AnyAppEntity](../testing/anyappentity.md)
