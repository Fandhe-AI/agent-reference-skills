---
source: https://developer.apple.com/documentation/foundationmodels/anydynamicinstructions, https://developer.apple.com/documentation/foundationmodels/conditionaldynamicinstructions, https://developer.apple.com/documentation/foundationmodels/emptydynamicinstructions, https://developer.apple.com/documentation/foundationmodels/tupledynamicinstructions, https://developer.apple.com/documentation/foundationmodels/dynamicinstructionsgroup
---

# AnyDynamicInstructions / ConditionalDynamicInstructions / EmptyDynamicInstructions / TupleDynamicInstructions / DynamicInstructionsGroup

Supporting types that `DynamicInstructionsBuilder` produces when combining dynamic instructions.

## Signature / Usage

### AnyDynamicInstructions

A dynamic instructions type that's type-erased.

```swift
struct AnyDynamicInstructions
```

### ConditionalDynamicInstructions

A dynamic instructions type that conditionally selects between two conditions.

```swift
struct ConditionalDynamicInstructions<TrueContent, FalseContent> where TrueContent : DynamicInstructions, FalseContent : DynamicInstructions
```

### EmptyDynamicInstructions

An empty dynamic instructions type.

```swift
struct EmptyDynamicInstructions
```

### TupleDynamicInstructions

A dynamic instructions type that represents a tuple.

```swift
struct TupleDynamicInstructions<each Content> where repeat each Content : DynamicInstructions
```

### DynamicInstructionsGroup

A dynamic instructions type that groups its content so a single modifier can apply to the whole group.

```swift
struct DynamicInstructionsGroup<Content> where Content : DynamicInstructions
```

Use `Group` to gather several instructions and tools under one lifecycle:

```swift
struct MyInstructions: DynamicInstructions {
  var body: some DynamicInstructions {
    Group {
      Instructions("You are a helpful assistant.")
      SomeTool()
    }
    .onActivate {
      activeInstructions = "assistant"
    }
  }
}
```

## Options / Props

### AnyDynamicInstructions

| Member | Description |
| --- | --- |
| `init(_:)` | Creates an instance from the dynamic instructions you specify. |
| `init(erasing:)` | Creates an instance from the dynamic instructions you specify. |

### ConditionalDynamicInstructions

| Member | Description |
| --- | --- |
| `init(_:)` | Creates a dynamic instructions instance that selects between two conditions. |
| `ConditionalDynamicInstructions.Branch` | An enumeration that represents a condition to evaluate. |

### EmptyDynamicInstructions

| Member | Description |
| --- | --- |
| `init()` | Creates an empty instance. |

### TupleDynamicInstructions

| Member | Description |
| --- | --- |
| `init(_:)` | Creates a dynamic instructions instance that represents a tuple. |

### DynamicInstructionsGroup

| Member | Description |
| --- | --- |
| `init(content:)` | Creates a group from the content you specify. Declared as `init(@DynamicInstructionsBuilder content: () -> Content)`. |

## Notes

- Availability: iOS 27.0+, iPadOS 27.0+, Mac Catalyst 27.0+, macOS 27.0+, tvOS 27.0+, visionOS 27.0+, watchOS 27.0+ (the first four types). `DynamicInstructionsGroup` requires iOS 27.2+, iPadOS 27.2+, Mac Catalyst 27.2+, macOS 27.2+, tvOS 27.2+, visionOS 27.2+, watchOS 27.2+.
- The official pages of the first four types carry no prose overview; they are listed under "Building dynamic instructions" alongside `DynamicInstructionsBuilder`.
- Source fetched 2026-12-23 (DocC JSON; no version in URL).

## Related

- [DynamicInstructions](./dynamic-instructions.md)
- [DynamicInstructionsForEach](./dynamic-instructions-for-each.md)
- [Dynamic profile types](./dynamic-profile-types.md)
