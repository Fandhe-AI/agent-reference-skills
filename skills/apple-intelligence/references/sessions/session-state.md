---
source: https://developer.apple.com/documentation/foundationmodels/languagemodelsession/sessionstate, https://developer.apple.com/documentation/foundationmodels/languagemodelsession/sessionbinding
---

# LanguageModelSession.SessionState / SessionBinding

`SessionState` is a property wrapper type that stores session state. `SessionBinding` is a property wrapper type that provides a binding to session state from a parent scope.

## Signature / Usage

```swift
@propertyWrapper struct SessionState<Value>
```

```swift
@propertyWrapper struct SessionBinding<Value>
```

Store mutable state that persists across a session's lifetime:

```swift
@SessionState var counter: Int = 0
```

Receive a binding, as a property wrapper or as a type directly:

```swift
@SessionBinding var value: Int
```

```swift
var value: SessionBinding<Int>
```

Adapted (not in the official docs): the tool conforms to `@unchecked Sendable`, and `description` and the `Args` type are added so that the example compiles.

```swift
// Parent component owns the state
struct BudgetWorkflow: DynamicInstructions {
    @SessionState var budget = 100

    var body: some DynamicInstructions {
      IncrementBudget(value: $budget)
    }
}

// Child component receives binding
struct IncrementBudget: Tool, @unchecked Sendable {
    let description = "Adds an amount to the budget"

    @Generable
    struct Args {
        let amount: Int
    }

    @SessionBinding var value: Int

    init(value: SessionBinding<Int>) {
        self._value = value
    }

    func call(arguments: Args) -> String {
        value += arguments.amount
        return "Budget is now \(value)"
    }
}
```

## Options / Props

### SessionState

| Name | Declaration | Description |
|------|-------------|-------------|
| `init(wrappedValue:)` | `init(wrappedValue value: @autoclosure @escaping () -> Value)` | Creates a session state with a closure providing the initial value. |
| `wrappedValue` | `var wrappedValue: Value { get nonmutating set }` | The underlying value. |
| `projectedValue` | `var projectedValue: LanguageModelSession.SessionBinding<Value> { get }` | A binding to this state for passing to child components. |

### SessionBinding

| Name | Declaration | Description |
|------|-------------|-------------|
| `wrappedValue` | `var wrappedValue: Value { get nonmutating set }` | No description on the official page. |
| `projectedValue` | `var projectedValue: LanguageModelSession.SessionBinding<Value> { get }` | No description on the official page. |

### Type Aliases

| Scope | Aliases |
|-------|---------|
| `DynamicInstructions` | `DynamicInstructions.SessionState`, `DynamicInstructions.SessionBinding` |
| `LanguageModelSession.DynamicProfile` | `LanguageModelSession.DynamicProfile.SessionState`, `LanguageModelSession.DynamicProfile.SessionBinding` |
| `Tool` | `Tool.SessionState`, `Tool.SessionBinding` |

## Notes

- Availability: iOS 27.0+, iPadOS 27.0+, Mac Catalyst 27.0+, macOS 27.0+, tvOS 27.0+, visionOS 27.0+, watchOS 27.0+ (both types and all of the type aliases).
- `SessionState` owns and initializes its value. `SessionBinding` receives its value from an external source, typically `$parentState`, and must be provided via an initializer.
- `SessionState` conforms to `Sendable` when `Value` does. `SessionBinding` doesn't conform to `Sendable`, while `Tool` requires it.
- Adapted: the official example declares `struct IncrementBudget: Tool` without `description` and without defining `Args`. With those added, Swift 6.4.4 and the macOS 27.3 SDK still report "stored property '_value' of 'Sendable'-conforming struct 'IncrementBudget' has non-Sendable type" (an error in the Swift 6 language mode, a warning in Swift 5). `@unchecked Sendable` turns that check off, so you must make sure that concurrent tool calls don't race on the value.
- Source fetched 2026-12-23 (DocC JSON; no version in URL).

## Related

- [LanguageModelSession.SessionProperty](./session-property.md)
- [LanguageModelSession](./languagemodelsession.md)
- [DynamicInstructions](../dynamic-profiles/dynamic-instructions.md)
- [LanguageModelSession.DynamicProfile](../dynamic-profiles/dynamic-profile.md)
- [Tool](../tools/tool.md)
