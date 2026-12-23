---
source: https://developer.apple.com/documentation/appintentstesting/appentityexpectation
---

# AppEntityExpectation

An expectation that checks an app entity's type, its property values, and, optionally, its instance identifier.

## Signature / Usage

You don't create an entity expectation directly. Call `expect` on an `AppEntityDefinition` to check an entity's properties:

```swift
let expectation = createEventIntentDefinition.result(
    eventEntityDefinition.expect(
        title: .contains("NASA"),
        endDate: .isNil
    )
)
```

Expect a specific instance with `expectIdentifier(_:)`:

```swift
let workCalendarExpectation = createEventIntentDefinition.expect(
    calendar: calendarEntityDefinition.expectIdentifier(
        "edea53fb-90b7-4481-afc7-d86e2dd0d27d"
    )
)
```

Call `expect` on the identifier expectation to also check the instance's properties:

```swift
let expectation = calendarEntityDefinition
    .expectIdentifier("edea53fb-90b7-4481-afc7-d86e2dd0d27d")
    .expect(title: .equals("Work"))
```

## Options / Props

| Member | Declaration | Description |
| --- | --- | --- |
| `AppEntityDefinition.expect` | `var expect: IntentValueExpectationCallable<any IntentValueExpectation, AppEntityExpectation> { get }` | Creates an entity expectation from value expectations for the entity's properties. |
| `AppEntityDefinition.expectIdentifier(_:)` | `func expectIdentifier(_ identifier: String) -> AppEntityIdentifierExpectation` | Expects the instance with the identifier. Use it for an intent parameter, an intent result, or a property that holds an entity. |
| `AppEntityIdentifierExpectation.expect` | `var expect: IntentValueExpectationCallable<any IntentValueExpectation, AppEntityExpectation> { get }` | Creates an entity expectation for the current instance from property expectations. |
| `AppEntityExpectationProviding` | `protocol AppEntityExpectationProviding : IntentValueExpectation` | Checks an entity's type and, optionally, its identifier or property values. |
| `ResolvableAppEntityExpectation` | `protocol ResolvableAppEntityExpectation : AppEntityExpectationProviding, ResolvableIntentValueExpectation` | Checks an entity as the caller passed it, before any query runs; `AppEntityDefinition` and `AppEntityIdentifierExpectation` conform. |
| `TransientAppEntityDefinition.expect` | `var expect: TransientAppEntityExpectationCallable { get }` | Creates a transient app entity expectation from labeled property expectations. |
| `ResolvableTransientAppEntityExpectation` | `struct ResolvableTransientAppEntityExpectation` | Returned when every property expectation is resolvable; also accepted as an intent parameter expectation. |
| `TransientAppEntityExpectation` | `struct TransientAppEntityExpectation` | Returned when any property expectation isn't resolvable, such as an `AppEntityExpectation`; an intent parameter doesn't accept it. |
| `TransientAppEntityExpectationProviding` | `protocol TransientAppEntityExpectationProviding : IntentValueExpectation` | Checks a transient entity's type and, optionally, its property values. |

## Notes

- iOS 27.3+, iPadOS 27.3+, Mac Catalyst 27.3+, macOS 27.3+, tvOS 27.3+, visionOS 27.3+, watchOS 27.3+
- An entity expectation checks each property independently and doesn't check properties that have no expectation. An entity definition on its own expects any entity of its type.
- Intent parameters don't accept entity expectations (`AppEntityExpectation`), because parameters hold entities as the caller passed them, before any entity query runs, so their properties aren't available.
- An `AppEntityIdentifierExpectation` compares the type and identifier, and can be an intent parameter expectation, an intent result expectation, or a property expectation.
- To check an entity on its own, call `isSatisfied(by:)`.
- The framework provides these conformances; don't declare new ones.
- Source: https://developer.apple.com/documentation/appintentstesting/appentityexpectation, https://developer.apple.com/documentation/appintentstesting/appentityexpectationproviding, https://developer.apple.com/documentation/appintentstesting/appentityidentifierexpectation, https://developer.apple.com/documentation/appintentstesting/appentitydefinition/expect, https://developer.apple.com/documentation/appintentstesting/appentitydefinition/expectidentifier(_:), https://developer.apple.com/documentation/appintentstesting/appentityidentifierexpectation/expect, https://developer.apple.com/documentation/appintentstesting/resolvableappentityexpectation, https://developer.apple.com/documentation/appintentstesting/transientappentitydefinition/expect, https://developer.apple.com/documentation/appintentstesting/transientappentityexpectationcallable, https://developer.apple.com/documentation/appintentstesting/resolvabletransientappentityexpectation, https://developer.apple.com/documentation/appintentstesting/transientappentityexpectation and https://developer.apple.com/documentation/appintentstesting/transientappentityexpectationproviding (fetched 2026-12-23)

## Related

- [AppIntentExpectation](./appintentexpectation.md)
- [IntentValueExpectation](./intentvalueexpectation.md)
- [IntentDefinitions](./intentdefinitions.md)
- [AnyAppEntity](./anyappentity.md)
- [AnyTransientAppEntity](./anytransientappentity.md)
