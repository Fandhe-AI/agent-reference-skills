# MLModelAsset

An abstraction over a compiled Core ML model, whether it lives on disk (`.mlmodelc`) or entirely in memory as a specification `Data` blob. Use with `MLModel.load(asset:configuration:)` (`async throws`) or `MLModel.load(_:configuration:completionHandler:)`.

## Signature / Usage

```swift
class MLModelAsset: NSObject

// From compiled file on disk
let asset = try MLModelAsset(url: compiledModelURL)

// From in-memory specification
let asset = try MLModelAsset(specification: specData)

// From specification with blob overrides
let asset = try MLModelAsset(specification: specData, blobMapping: [blobURL: blobData])

// Load the model
let model = try await MLModel.load(asset: asset, configuration: config)
```

## Notes

iOS 16.0+, macOS 13.0+, tvOS 16.0+, watchOS 9.0+, visionOS 1.0+. Designed for dynamic/downloaded model workflows. Use `functionNames(completionHandler:)` and `modelDescription(completionHandler:)` to inspect the asset before loading.

- Source: https://developer.apple.com/documentation/coreml/mlmodelasset (retrieved 2026-12-24)

## Related

- [MLModel](./mlmodel.md)
- [MLModelDescription](./mlmodeldescription.md)
