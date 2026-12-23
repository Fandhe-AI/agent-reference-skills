# MLRegressorMetrics

A struct providing metrics to evaluate a regressor model's prediction accuracy.

## Signature / Usage

```swift
let regressor = try MLRegressor(trainingData: dataFrame, targetColumn: "price")

// Check worst-case error first
print(regressor.validationMetrics.maximumError)

// Then average error
print(regressor.validationMetrics.rootMeanSquaredError)
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `maximumError` | `Double` | Largest absolute difference between expected and predicted values |
| `rootMeanSquaredError` | `Double` | Root mean squared error — typical deviation between actual and predicted |
| `isValid` | `Bool` | Whether metrics were successfully computed |
| `error` | `(any Error)?` | Underlying error if metrics are invalid |

## Notes

- macOS 10.14+, iOS 15.0+, iPadOS 15.0+, Mac Catalyst 15.0+, tvOS 16.0+, visionOS 1.0+
- Lower values indicate better performance for both metrics
- Examine `maximumError` first to understand worst-case behavior, then `rootMeanSquaredError` for average behavior
- The example's `MLRegressor(trainingData:targetColumn:)` with a `DataFrame` requires macOS 12.0+; `MLRegressor` is not available on iOS (checked against the Xcode 27.3 SDK)
- Source: https://developer.apple.com/documentation/createml/mlregressormetrics (retrieved 2026-12-24)

## Related

- [MLRegressor](./mlregressor.md)
