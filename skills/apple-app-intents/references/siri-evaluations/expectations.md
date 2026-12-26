---
source: https://developer.apple.com/documentation/sirievaluations/calls
---

# Expectations: Calls, Finds, OnScreen, Loads, SiriResponse

What Siri must do in a turn or a whole scenario.

## Signature / Usage

```swift
struct Calls
init(_ ordering: Calls.Ordering = .ordered, @IntentExpectationBuilder _ content: () -> [any AppIntentExpectationProviding])
enum Ordering   // Calls.Ordering: ordered, unordered, disallowed

struct Finds
init(@EntityFindExpectationBuilder _ content: () -> [any AppEntityExpectationProviding])

struct OnScreen
init(@OnScreenEntityExpectationBuilder _ content: () -> [any ResolvableAppEntityExpectation])

struct Loads
init(_ enforcement: Loads.Enforcement, @SkillExpectationBuilder _ content: () -> [SkillDefinition])
enum Enforcement   // Loads.Enforcement: required, preferred

struct SiriResponse
init(_ checks: SiriResponse.Text...)
static func contains(_ value: String, caseSensitive: Bool = true) -> SiriResponse.Text
```

```swift
let startQuizIntent = quizExampleIntents.intents["StartQuizIntent"]

UserTurn("In QuizExample, create a History quiz reminder for tomorrow at 7 PM.") {
    Calls {
        createQuizReminderIntent
            .expect(topic: .equals("History"))
    }
    Calls(.disallowed) {
        startQuizIntent
    }
}
```

```swift
let quizTopicEntity = quizExampleIntents.entities["QuizTopicEntity"]

UserTurn("In QuizExample, start the Ancient Rome quiz.") {
    Finds {
        quizTopicEntity
            .expect(title: .contains("Ancient Rome"))
    }
}
```

```swift
SiriScenario {
    UserTurn("In QuizExample, remind me to take a History quiz.")
    // A second utterance that answers a question about when, if Siri asks.
    UserTurn("Tomorrow at 7 p.m.")
} expectation: {
    Calls(.unordered) {
        createQuizReminderIntent
            .expect(topic: .equals("History"))
    }
    Calls(.disallowed) {
        startQuizIntent
    }
}
```

## Options / Props

| Expectation | Checks |
| --- | --- |
| `Calls` | Intents Siri runs, in order by default; `.unordered` accepts any order, `.disallowed` requires that none is called. |
| `Finds` | Entities Siri surfaces by search or resolution; constrain properties with `expect`. |
| `OnScreen` | Entities in the onscreen context Siri captures; identity only, no property constraints. |
| `Loads` | App skills Siri loads. Only `.required` counts toward `skillsLoadedAllPass`; `.preferred` is shown but not graded. |
| `SiriResponse` | Reply text contains every given value; plain text, case-sensitive unless `caseSensitive: false`. Turn level only. |

## Notes

- Minimum OS: iOS / iPadOS / macOS / visionOS 27.3.
- `.ordered` / `.unordered` don't catch extra calls; use `.disallowed` for actions Siri must not take.
- Only a call that runs satisfies `Calls`. A call that stops to ask for a value or confirmation, or fails, doesn't. `.disallowed` also fails if the call runs or fails, has no recorded outcome, or Siri asks to confirm it.
- Constrain arguments with `expect` using parameter names as labels; `.equals(_:)` / `.contains(_:)` compare strings, `.matches(_:requirement:)` with a predicate checks other types.
- `Finds` can reliably check only properties Siri sees; a property Siri doesn't read has no value. Match an instance with `expectIdentifier(_:)`; `id` can't be graded.
- For `OnScreen`, identify the entity in the view (for example with `appEntityIdentifier(_:)`) and make sure it is displayed before Siri runs.
- `Loads` shows that Siri loaded a skill, not that it followed it; pair it with `Calls`.
- Siri's wording varies between runs; check words the reply must contain.
- Source: https://developer.apple.com/documentation/sirievaluations/calls (fetched 2026-12-26)
- Source: https://developer.apple.com/documentation/sirievaluations/finds (fetched 2026-12-26)
- Source: https://developer.apple.com/documentation/sirievaluations/onscreen (fetched 2026-12-26)
- Source: https://developer.apple.com/documentation/sirievaluations/loads (fetched 2026-12-26)
- Source: https://developer.apple.com/documentation/sirievaluations/siriresponse (fetched 2026-12-26)
- Source: https://developer.apple.com/documentation/sirievaluations/evaluating-your-apps-integration-with-siri (fetched 2026-12-26)

## Related

- [Scenarios](./scenarios.md)
- [SiriTranscript](./siri-transcript.md)
- [AppIntentExpectation](../testing/appintentexpectation.md)
- [AppEntityExpectation](../testing/appentityexpectation.md)
