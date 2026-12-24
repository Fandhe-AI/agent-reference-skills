# MLImageClassifier

A struct for training machine learning models that classify images into discrete categories using labeled image datasets.

## Signature / Usage

```swift
// Synchronous training
let classifier = try MLImageClassifier(
    trainingData: .labeledDirectories(at: trainingURL)
)

// Asynchronous training
let job = try MLImageClassifier.train(
    trainingData: .labeledDirectories(at: trainingURL),
    sessionParameters: MLTrainingSessionParameters()
)
// `result` is a Combine publisher that delivers the trained model once, so the loop body runs once
for try await trained in job.result.values {
    try trained.write(to: modelURL, metadata: nil)
}

// Export the synchronously trained model
try classifier.write(to: modelURL, metadata: nil)
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `model` | `MLModel` | The underlying Core ML model |
| `modelParameters` | `ModelParameters` | Training configuration used |
| `trainingMetrics` | `MLClassifierMetrics` | Performance on training data |
| `validationMetrics` | `MLClassifierMetrics` | Performance on validation data |

## Notes

- macOS 10.14+, iOS 15.0+, iPadOS 15.0+, Mac Catalyst 15.0+, visionOS 1.0+
- Use `train(trainingData:parameters:sessionParameters:)` for async training with progress and checkpointing
- Use `makeTrainingSession` + `resume` for full session control (pause/resume across launches)
- `prediction(from:)` returns the predicted label string; `predictionWithConfidence(from:)` is not available on this type — use `evaluation(on:)` for metrics
- `job.result.values` requires macOS 12.0+ / iOS 15.0+ (checked against the Xcode 27.3 SDK); on earlier versions, subscribe with `sink`
- The examples omit `parameters:` because it has a default value in the SDK declarations (checked against the Xcode 27.3 SDK)
- Source: https://developer.apple.com/documentation/createml/mlimageclassifier (retrieved 2026-12-24)

## Related

- [MLImageClassifier.ModelParameters](./mlimageclassifier-modelparameters.md)
- [MLClassifierMetrics](./mlclassifiermetrics.md)
- [MLTrainingSession](./mltrainingsession.md)
- [MLJob](./mljob.md)
