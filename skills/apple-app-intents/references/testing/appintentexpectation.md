---
source: https://developer.apple.com/documentation/appintentstesting/appintentexpectation
---

# AppIntentExpectation

An expectation that checks an app intent's parameters and, optionally, the result the intent returns.

## Signature / Usage

You don't create an app intent expectation directly. Call `expect` or `result(_:)` on an intent definition:

```swift
let expectation = createEventIntentDefinition
    .expect(title: .contains("NASA"))
    .result(eventEntityDefinition)

let result = try await intent.run()
let isSatisfied = try await expectation.isSatisfied(
    by: intent,
    result: result
)
```

Label each `expect` argument with a parameter name:

```swift
let createEventIntentDefinition = definitions.intents["CreateEventIntent"]
let expectation = createEventIntentDefinition.expect(
    title: .contains("NASA")
)
```

Check only the result the intent returns:

```swift
let createEventIntentDefinition = definitions.intents["CreateEventIntent"]
let intent = createEventIntentDefinition.makeIntent(title: "NASA launch")
let result = try await intent.run()

let expectation = createEventIntentDefinition.result(.notNil)
let isSatisfied = try await expectation.isSatisfied(
    by: intent,
    result: result
)
```

## Options / Props

| Member | Declaration | Description |
| --- | --- | --- |
| `AppIntentDefinition.expect` | `var expect: IntentValueExpectationCallable<any ResolvableIntentValueExpectation, AppIntentExpectation> { get }` | A callable that creates an intent expectation from value expectations for the intent's parameters. |
| `AppIntentDefinition.result(_:)` | `func result(_ resultExpectation: any IntentValueExpectation) -> AppIntentExpectation` | Creates an intent expectation that checks the result the intent returns, but none of its parameters. |
| `AppIntentExpectation.result(_:)` | `func result(_ resultExpectation: (any IntentValueExpectation)?) -> AppIntentExpectation` | Also requires the result to satisfy the value expectation, replacing any earlier result expectation. `nil` leaves the result unchecked. |
| `AppIntentExpectationProviding` | `protocol AppIntentExpectationProviding : Sendable` | A type that describes the app intent you expect; `AppIntentDefinition` and `AppIntentExpectation` conform. Don't declare new conformances. |
| `isSatisfied(by:result:)` | `func isSatisfied(by intent: AnyAppIntent, result: ResolvedIntentResult? = nil) async throws -> Bool` | Returns whether the intent and its optional result meet the expectation. An omitted result is treated as absent. |

## Notes

- iOS 27.3+, iPadOS 27.3+, Mac Catalyst 27.3+, macOS 27.3+, tvOS 27.3+, visionOS 27.3+, watchOS 27.3+
- Checking an expectation doesn't perform the intent.
- The expectation checks only the parameters you specify (omitted or `nil` labels are unchecked; pass `isNil` to expect absence), and checks the result only when you add a result expectation. The order of the labels doesn't matter.
- The framework matches labels to parameter names when it evaluates the expectation, not when the code compiles, so a misspelled label reads as a missing parameter.
- Parameters are checked as the caller passed them, before any entity query runs. An entity parameter accepts an entity definition or an `AppEntityIdentifierExpectation`, but not an `AppEntityExpectation`.
- A parameter that can't be evaluated, such as a value of the wrong type, isn't satisfied and doesn't stop the other parameters from being checked.
- An intent definition on its own expects any intent of its type, whatever its parameters are.
- Source: https://developer.apple.com/documentation/appintentstesting/appintentexpectation, https://developer.apple.com/documentation/appintentstesting/appintentexpectationproviding, https://developer.apple.com/documentation/appintentstesting/appintentexpectationproviding/issatisfied(by:result:), https://developer.apple.com/documentation/appintentstesting/appintentdefinition/expect, https://developer.apple.com/documentation/appintentstesting/appintentdefinition/result(_:) and https://developer.apple.com/documentation/appintentstesting/appintentexpectation/result(_:) (fetched 2026-12-23)

## Related

- [AppEntityExpectation](./appentityexpectation.md)
- [IntentValueExpectation](./intentvalueexpectation.md)
- [IntentDefinitions](./intentdefinitions.md)
- [AnyAppIntent](./anyappintent.md)
- [ResolvedIntentResult](./resolvedintentresult.md)
