# MLState

A handle to the state buffers for stateful machine learning models. Used with models that maintain state between predictions.

## Signature / Usage

Adapted (not in the official docs): `newState()` in the official example is replaced with `makeState()`.

```swift
class MLState

let modelAsset = try MLModelAsset(url: modelURL)
let model = try await MLModel.load(asset: modelAsset, configuration: MLModelConfiguration())

let state = model.makeState()

for _ in 0 ..< 42 {
    _ = try await model.prediction(from: inputFeatures, using: state)
}

state.withMultiArray(for: "accumulator") { stateMultiArray in
    // read/inspect the state buffer
}
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `withMultiArray(for:_:)` | method, `rethrows` | Access a named state buffer via a closure |
| `withMultiArray(_:)` | method, `throws` | Deprecated method to access the state buffer |

## Notes

- In Swift, create the state with `MLModel.makeState()`. The official `MLState` page example still calls `newState()`, which the iOS 27.3 / macOS 27.3 SDK `CoreML.swiftinterface` marks unavailable on every platform. See https://developer.apple.com/documentation/coreml/mlmodel/makestate()
- iOS 18.0+, iPadOS 18.0+, macOS 15.0+, tvOS 18.0+, visionOS 2.0+, watchOS 11.0+, Mac Catalyst 18.0+
- Inherits from `NSObject`
- Obtained via `model.makeState()`; the client must not read/write buffers during in-flight predictions
- Each stateful prediction using the same `MLState` must be serialized — concurrent predictions using the same state result in undefined behavior
- Source: https://developer.apple.com/documentation/coreml/mlstate (retrieved 2026-12-24)

## Related

- [MLStateConstraint](./mlstateconstraint.md)
- [MLModel](./mlmodel.md)
