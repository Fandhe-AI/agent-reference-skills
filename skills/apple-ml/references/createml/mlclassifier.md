# MLClassifier

An enum representing a model trained to classify tabular data into discrete categories. Create ML automatically selects the best classifier algorithm for your data.

## Signature / Usage

```swift
// Create ML auto-selects the algorithm
let classifier = try MLClassifier(
    trainingData: dataFrame,
    targetColumn: "species",
    featureColumns: ["petalLength", "petalWidth", "sepalLength"]
)

// Evaluate
print(classifier.trainingMetrics.classificationError)

// Predict
let predictions = try classifier.predictions(from: testDataFrame)

// Export
try classifier.write(to: modelURL, metadata: nil)
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `targetColumn` | `String` | The column defining categories to predict |
| `featureColumns` | `[String]` | Columns used as input features |
| `model` | `MLModel` | The underlying Core ML model |
| `trainingMetrics` | `MLClassifierMetrics` | Performance on training data |
| `validationMetrics` | `MLClassifierMetrics` | Performance on validation data |

## Notes

- macOS 10.14+ only
- The `MLDataTable` overloads of `init(trainingData:targetColumn:featureColumns:)` and `predictions(from:)` are deprecated (macOS 13.0); pass a `DataFrame`
- Enum cases: `.decisionTree`, `.randomForest`, `.boostedTree`, `.logisticRegression`, `.supportVector` (deprecated)
- Do not use for image data (use `MLImageClassifier`) or natural language text (use `MLTextClassifier`)
- To force a specific algorithm, use the concrete model type directly (e.g., `MLRandomForestClassifier`)
- The `DataFrame` overloads of `init(trainingData:targetColumn:featureColumns:)` and `predictions(from:)` require macOS 12.0+ (checked against the Xcode 27.3 SDK)
- Source: https://developer.apple.com/documentation/createml/mlclassifier (retrieved 2026-12-24)

## Related

- [MLClassifierMetrics](./mlclassifiermetrics.md)
- [MLDataTable](./mldatatable.md)
- [MLRegressor](./mlregressor.md)
