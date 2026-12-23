---
source: https://developer.apple.com/documentation/appintentstesting/intentvalueexpectation
---

# IntentValueExpectation

A type that describes the value you expect for an intent parameter, an app entity property, or an intent result.

## Signature / Usage

```swift
protocol IntentValueExpectation : Sendable
```

```swift
let event: AnyAppEntity = try result.value
let expectation = eventEntityDefinition.expect(title: .contains("NASA"))
let isSatisfied = try await expectation.isSatisfied(by: event)
```

Require a value, no value, or string content:

```swift
let createEventIntentDefinition = definitions.intents["CreateEventIntent"]
let expectation = createEventIntentDefinition.expect(
    title: .contains("NASA"),
    location: .notNil,
    endDate: .isNil
)
```

Check values that aren't strings with a predicate:

```swift
let createEventIntentDefinition = definitions.intents["CreateEventIntent"]
let expectation = createEventIntentDefinition.expect(
    attendeeCount: .matches(#Predicate<Int> { $0 >= 3 }),
    endDate: .matches(#Predicate<Date?> { $0 == nil || $0! > deadline })
)
```

## Options / Props

| Member | Declaration | Description |
| --- | --- | --- |
| `contains(_:)` | `static func contains(_ substring: String) -> Self` | The value is a string that contains a substring. |
| `contains(regex:)` | `static func contains(regex: String) -> Self` | The value is a string that contains a match for a regular expression; anchor with `^` and `$` to match the whole string. |
| `equals(_:)` | `static func equals(_ value: String) -> Self` | The value is a string equal to the given string. |
| `matches(_:requirement:)` | `static func matches<Input>(_ predicate: Predicate<Input>, requirement: String? = nil) -> PredicateExpectation where Input : IntentValueConvertible` | The value satisfies a predicate; `requirement` is a readable description of the check. |
| `isNil` | `static var isNil: PrimitiveExpectation { get }` | Requires no value. |
| `notNil` | `static var notNil: PrimitiveExpectation { get }` | Requires a value, without checking its content. |
| `isSatisfied(by:)` | `func isSatisfied(by value: (any IntentValueExpressing)?) async throws -> Bool` | Checks a parameter value, property value, result value or entity; `nil` means an absent value. |
| `ResolvableIntentValueExpectation` | `protocol ResolvableIntentValueExpectation : IntentValueExpectation` | Checks a value as the caller passed it, before any query runs; intent parameters accept only these. |
| `IntentValueExpectationCallable` | `@dynamicCallable struct IntentValueExpectationCallable<Argument, Expectation> where Argument : Sendable` | Called with labeled value expectations; each label names a parameter or property. |
| `PredicateExpectation` | `struct PredicateExpectation` | Checks a value of any convertible type against a predicate. |
| `PrimitiveExpectation` | `struct PrimitiveExpectation` | Checks whether a value is present or whether its string content matches. |

## Notes

- iOS 27.3+, iPadOS 27.3+, Mac Catalyst 27.3+, macOS 27.3+, tvOS 27.3+, visionOS 27.3+, watchOS 27.3+
- String comparisons are exact and case-sensitive; a string expectation on a non-string value isn't satisfied.
- A predicate on a non-optional type isn't satisfied when the value is missing; a predicate on an optional type receives `nil` and decides for itself. A predicate whose input type doesn't match the value's type isn't satisfied.
- Passing `nil` as an `expect` argument is the same as leaving out its label: the value isn't checked.
- Give every argument of an `IntentValueExpectationCallable` a label and use each label only once; otherwise the call stops with a precondition failure.
- Get value expectations from the framework's static members, entity definitions and entity expectations; don't declare new conformances.
- Source: https://developer.apple.com/documentation/appintentstesting/intentvalueexpectation, https://developer.apple.com/documentation/appintentstesting/intentvalueexpectation/contains(_:), https://developer.apple.com/documentation/appintentstesting/intentvalueexpectation/contains(regex:), https://developer.apple.com/documentation/appintentstesting/intentvalueexpectation/equals(_:), https://developer.apple.com/documentation/appintentstesting/intentvalueexpectation/matches(_:requirement:), https://developer.apple.com/documentation/appintentstesting/intentvalueexpectation/isnil, https://developer.apple.com/documentation/appintentstesting/intentvalueexpectation/notnil, https://developer.apple.com/documentation/appintentstesting/intentvalueexpectation/issatisfied(by:), https://developer.apple.com/documentation/appintentstesting/resolvableintentvalueexpectation, https://developer.apple.com/documentation/appintentstesting/intentvalueexpectationcallable, https://developer.apple.com/documentation/appintentstesting/predicateexpectation and https://developer.apple.com/documentation/appintentstesting/primitiveexpectation (fetched 2026-12-23)

## Related

- [AppIntentExpectation](./appintentexpectation.md)
- [AppEntityExpectation](./appentityexpectation.md)
- [IntentDefinitions](./intentdefinitions.md)
