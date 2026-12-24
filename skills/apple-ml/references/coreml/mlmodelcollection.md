# MLModelCollection

**Deprecated.** A set of Core ML models received from a model deployment (Core ML Model Deployment service). Use Background Assets or URLSession for new projects.

## Signature / Usage

```swift
class MLModelCollection: NSObject  // Deprecated iOS 17.4+

// Read a model collection instance
func observe(_ collection: MLModelCollection) {
    let entries = collection.entries   // [String: MLModelCollection.Entry]

    // Observe updates
    NotificationCenter.default.addObserver(
        forName: MLModelCollection.didChangeNotification,
        object: collection,
        queue: .main
    ) { _ in /* reload models */ }
}

// End access when done
func finish() async throws {
    _ = try await MLModelCollection.endAccessing(identifier: "MyCollection")
}
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `identifier` | `String` | Unique collection name for your development team (deprecated) |
| `deploymentID` | `String` | Identifier of the active deployment (deprecated) |
| `entries` | `[String: MLModelCollection.Entry]` | Models in the collection, keyed by model identifier (deprecated) |

## Notes

iOS 14.0–17.4 (deprecated), Mac Catalyst 14.0–17.4, visionOS 1.0–1.1. Replacement: use [Background Assets](https://developer.apple.com/documentation/BackgroundAssets) to download model files and `URLSession` for network transfers, then load with `MLModel`.

The official page describes access through `beginAccessingModelCollectionWithIdentifier:completionHandler:`. In the iOS 27.3 SDK, `CoreML.swiftinterface` marks the Swift `beginAccessing(identifier:completionHandler:)` unavailable, and `MLModelCollection` itself is unavailable when the deployment target is iOS 18 or later. The example therefore starts from an existing instance and shows no acquisition step.

- Source: https://developer.apple.com/documentation/coreml/mlmodelcollection (retrieved 2026-12-24)

## Related

- [MLModel](./mlmodel.md)
- [MLModelAsset](./mlmodelasset.md)
