---
source: https://developer.apple.com/documentation/sirievaluations/siriscenarioloader
---

# SiriScenario, UserTurn, and SiriScenarioLoader

Scripted, multiturn conversations that form the dataset of a Siri evaluation.

## Signature / Usage

```swift
struct SiriScenarioLoader
init(@SiriScenarioLoaderBuilder _ content: () -> SiriScenarioLoader)

struct SiriScenario
init(@SiriScenarioBuilder _ content: () -> [UserTurn])
init(@SiriScenarioBuilder _ content: () -> [UserTurn], @SiriScenarioExpectationBuilder expectation: () -> SiriScenarioExpectationBuilder.Component)

struct UserTurn
init(_ utterance: String)
init(_ utterance: String, @SiriTurnExpectationBuilder _ content: () -> SiriTurnExpectationBuilder.Component)
```

```swift
let dataset = SiriScenarioLoader {
    SiriScenario {
        UserTurn("In QuizExample, create a History quiz reminder for tomorrow at 7 PM.") {
            Calls {
                createQuizReminderIntent
                    .expect(topic: .equals("History"))
            }
        }
    }
}
```

Load scenarios from a JSON file:

```swift
func makeDataset(from scenariosURL: URL) throws -> SiriScenarioLoader {
    let data = try Data(contentsOf: scenariosURL)
    let scenarios = try JSONDecoder().decode([SiriScenario].self, from: data)
    return SiriScenarioLoader { scenarios }
}
```

## Options / Props

| Member | Declaration | Description |
| --- | --- | --- |
| `SiriScenarioLoader.scenarios` | `let scenarios: [SiriScenario]` | Scenarios in order; empty when a file couldn't be read (the run then fails). |
| `SiriScenarioLoader.stream` | `var stream: any AsyncSequence<SiriScenario, any Error> { get }` | Delivers scenarios in order. |
| `SiriScenario.turns` | `let turns: [UserTurn]` | Turns in order. |
| `SiriScenario.input` | `var input: String { get }` | Utterances joined into one line for the report. |
| `SiriScenario.expected` | `var expected: SiriScenarioSubject.ScenarioReport? { get }` | Expected column of the report. |
| `UserTurn.id` | `let id: UUID` | Matches a transcript turn to the turn that produced it. |
| `UserTurn.utterance` | `let utterance: String` | What the person says. |

## Notes

- Minimum OS: iOS / iPadOS / macOS / visionOS 27.3.
- A turn's expectations apply only to that turn; a scenario's expectations apply to all turns together. Scenario expectations accept `Calls`, `Finds`, `OnScreen`, and `Loads`, but not `SiriResponse`.
- Make each turn its own `UserTurn` value: turns that share an identifier are all checked against the first one's run.
- `SiriScenario` conforms to `Codable`, so scenarios can be stored as JSON.
- The loader doesn't set up your app; do that in `subject(from:)`, not in the test function body.
- Source: https://developer.apple.com/documentation/sirievaluations/siriscenarioloader (fetched 2026-12-26)
- Source: https://developer.apple.com/documentation/sirievaluations/siriscenario (fetched 2026-12-26)
- Source: https://developer.apple.com/documentation/sirievaluations/userturn (fetched 2026-12-26)
- Source: https://developer.apple.com/documentation/sirievaluations/evaluating-your-apps-integration-with-siri (fetched 2026-12-26)

## Related

- [Expectations](./expectations.md)
- [Running and grading](./running-and-grading.md)
