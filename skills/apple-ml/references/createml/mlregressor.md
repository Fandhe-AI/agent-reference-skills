# MLRegressor

An enum representing a model trained to estimate continuous numerical values from tabular data.

## Signature / Usage

```swift
// Create ML auto-selects the best regressor type
let regressor = try MLRegressor(
    trainingData: dataFrame,
    targetColumn: "price",
    featureColumns: ["sqft", "bedrooms", "location"]
)

// Evaluate
print(regressor.trainingMetrics.rootMeanSquaredError)
print(regressor.validationMetrics.maximumError)

// Predict
let predictions = try regressor.predictions(from: testDataFrame)

// Export
try regressor.write(to: modelURL, metadata: nil)
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `targetColumn` | `String` | The column being predicted |
| `featureColumns` | `[String]` | Input columns used for training |
| `model` | `MLModel` | The underlying Core ML model |
| `trainingMetrics` | `MLRegressorMetrics` | Performance on training data |
| `validationMetrics` | `MLRegressorMetrics` | Performance on validation data |

## Notes

- macOS 10.14+ only
- The `MLDataTable` overloads of `init(trainingData:targetColumn:featureColumns:)` and `predictions(from:)` are deprecated (macOS 13.0); pass a `DataFrame`
- Enum cases represent the selected algorithm: `.linear`, `.decisionTree`, `.boostedTree`, `.randomForest`
- Create ML automatically selects the algorithm; to force a specific type, use the concrete model types (e.g., `MLBoostedTreeRegressor`)
- The `DataFrame` overloads of `init(trainingData:targetColumn:featureColumns:)` and `predictions(from:)` require macOS 12.0+ (checked against the Xcode 27.3 SDK)
- Source: https://developer.apple.com/documentation/createml/mlregressor (retrieved 2026-12-24)

## Related

- [MLRegressorMetrics](./mlregressormetrics.md)
- [MLDataTable](./mldatatable.md)
- [MLClassifier](./mlclassifier.md)
