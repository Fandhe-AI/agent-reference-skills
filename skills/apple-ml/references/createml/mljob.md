# MLJob

A generic class representing an asynchronous model training session. Provides Combine publishers for monitoring progress, checkpoints, and the final result.

## Signature / Usage

```swift
let job = try MLImageClassifier.train(
    trainingData: .labeledDirectories(at: url),
    sessionParameters: .init()
)

// Observe result with Combine
job.result
    .sink(
        receiveCompletion: { print($0) },
        receiveValue: { classifier in
            try? classifier.write(to: modelURL, metadata: nil)
        }
    )
    .store(in: &cancellables)

// Monitor progress
job.checkpoints
    .sink { checkpoint in print("Iteration:", checkpoint.iteration) }
    .store(in: &cancellables)

// Cancel if needed
job.cancel()
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `result` | `AnyPublisher<Result, any Error>` | Publishes the trained model on completion; `Result` is the generic parameter of `MLJob<Result>` (`MLImageClassifier` for `MLImageClassifier.train`) |
| `progress` | `Progress` | Current training progress (for UI binding) |
| `checkpoints` | `AnyPublisher<MLCheckpoint, Never>` | Publishes a checkpoint at each checkpoint interval |
| `phase` | `AnyPublisher<MLPhase, Never>` | Publishes training phase transitions |
| `startDate` | `Date` | When the training session began |
| `isCanceled` | `Bool` | Whether the job has been canceled |

## Notes

- macOS 11.0+, iOS 15.0+, iPadOS 15.0+, Mac Catalyst 15.0+, tvOS 16.0+, visionOS 1.0+
- Conforms to `Cancellable`; calling `cancel()` stops training immediately
- `result` is a Combine publisher (`AnyPublisher<Result, any Error>`); in an async context, iterate `job.result.values`, or subscribe with `sink`
- `job.result.values` requires macOS 12.0+ / iOS 15.0+ (checked against the Xcode 27.3 SDK); on earlier versions, subscribe with `sink`
- The examples omit `parameters:` because it has a default value in the SDK declarations (checked against the Xcode 27.3 SDK)
- Source: https://developer.apple.com/documentation/createml/mljob (retrieved 2026-12-24)

## Related

- [MLTrainingSession](./mltrainingsession.md)
- [MLTrainingSessionParameters](./mltrainingsessionparameters.md)
- [MLCheckpoint](./mlcheckpoint.md)
