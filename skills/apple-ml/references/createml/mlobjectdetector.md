# MLObjectDetector

A struct for training a machine learning model that identifies and locates one or more objects within an image.

## Signature / Usage

```swift
// Synchronous training
let detector = try MLObjectDetector(
    trainingData: .directoryWithImagesAndJsonAnnotation(at: imagesURL),
    parameters: MLObjectDetector.ModelParameters(),
    annotationType: .boundingBox(units: .pixel, origin: .topLeft, anchor: .center)
)

// Async training
let job = try MLObjectDetector.train(
    trainingData: .directoryWithImagesAndJsonAnnotation(at: imagesURL),
    annotationType: .boundingBox(units: .pixel, origin: .topLeft, anchor: .center),
    parameters: .init(),
    sessionParameters: MLTrainingSessionParameters()
)

// Predict
let detections = try detector.prediction(from: imageURL)
// detections: [ObjectAnnotation] with label, boundingBox, confidence

// Export
try detector.write(to: modelURL, metadata: nil)
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `model` | `MLModel` | The underlying Core ML model |
| `modelParameters` | `ModelParameters` | Training configuration used |
| `trainingMetrics` | `MLObjectDetectorMetrics` | Performance on training data |
| `validationMetrics` | `MLObjectDetectorMetrics` | Performance on validation data |

## Notes

- macOS 10.15+ only (not available on iOS/iPadOS directly)
- `annotationType` describes how to read the annotations; `MLObjectDetector.AnnotationType` has one case, `.boundingBox(units:origin:anchor:)`
- `MLObjectDetector.DataSource` cases: `.directoryWithImagesAndJsonAnnotation(at:)`, `.directoryWithImages(at:annotationFile:)`, `.table(_:imageColumn:annotationColumn:)` (deprecated in macOS 14.0), `.frame(_:imageColumn:annotationColumn:)`
- Use `makeTrainingSession` + `resume` for interruptible async training across app launches
- Source: https://developer.apple.com/documentation/createml/mlobjectdetector (retrieved 2026-12-24)

## Related

- [MLObjectDetectorMetrics](./mlobjectdetectormetrics.md)
- [MLTrainingSession](./mltrainingsession.md)
- [MLJob](./mljob.md)
