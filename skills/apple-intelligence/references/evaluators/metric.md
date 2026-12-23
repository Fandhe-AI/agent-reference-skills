---
source: https://developer.apple.com/documentation/evaluations/metric, https://developer.apple.com/documentation/evaluations/metric/init(_:description:), https://developer.apple.com/documentation/evaluations/metric/intentspercentagepass
---

# Metric

A named metric that carries a result value.

## Signature / Usage

```swift
struct Metric
```

Use `Metric` to define a named measurement. The factory methods (`passing`, `failing`, `scoring`, `ignore`) return a new `Metric` with the result stored inside.

```swift
let metric = Metric("Accuracy")
let result = metric.passing(rationale: "Exact match")
```

```swift
let metric = Metric("Accuracy", description: "Share of answers that matched.")
```

Read the share of intent expectations per scenario (27.3+):

```swift
let shares =
    result.detailed.containsColumn(Metric.intentsPercentagePass.name)
    ? result.detailed[metric: .intentsPercentagePass].compactMap { $0?.doubleValue } : []
#expect(result.aggregateValue(.mean(of: .intentsAllPass)) == 1, "Correct Intents: \(shares)")
```

## Options / Props

| Name | Kind | Description |
|------|------|-------------|
| init(_:description:) | initializer | Creates a metric with a name and an optional description. Declared as `init(_ name: String, description: String? = nil)`. |
| passing(rationale:) | method | Returns a metric with a passing result. |
| failing(rationale:) | method | Returns a metric with a failing result. |
| scoring(_:rationale:) | method | Returns a metric with a numeric result. |
| ignore(rationale:) | method | Returns a metric with an ignored result, excluded from aggregation. |
| name | property | The name of the metric, used as the DataFrame column name. |
| value | property | The result value of this metric. |
| doubleValue | property | The numeric value of this metric. |
| rationale | property | An optional rationale describing the result. |
| metricDescription | property | An optional description of the associated metric. |
| description | property | A human-readable string representation of the metric, including its name, value, and optional rationale. |
| toolsAllPass | type property | A convenience metric for the strict pass or fail result of a `ToolCallEvaluator`. |
| toolsPercentagePass | type property | A convenience metric for the partial score result of a `ToolCallEvaluator`. |
| intentsAllPass | type property | A metric that passes when every intent expectation in the scenario holds. (27.3+) |
| intentsPercentagePass | type property | The fraction of intent expectations that held, for one scenario. (27.3+) |
| foundEntitiesAllPass | type property | A metric that passes when every finds expectation in the scenario holds. (27.3+) |
| foundEntitiesPercentagePass | type property | The fraction of finds expectations that held, for one scenario. (27.3+) |
| onScreenEntitiesAllPass | type property | A metric that passes when every onscreen expectation in the scenario holds. (27.3+) |
| onScreenEntitiesPercentagePass | type property | The fraction of onscreen expectations that held, for one scenario. (27.3+) |
| siriResponseAllPass | type property | A metric that passes when every Siri response check in the scenario holds. (27.3+) |
| siriResponsePercentagePass | type property | The fraction of reply checks that held, for one scenario. (27.3+) |
| skillsLoadedAllPass | type property | A metric that passes when Siri loaded every required skill. (27.3+) |
| intentsPass | type property | The name intentsAllPass shipped with. Listed as deprecated on the `Metric` page. (27.3+) |
| foundEntitiesPass | type property | The name foundEntitiesAllPass shipped with. Listed as deprecated on the `Metric` page. (27.3+) |
| onScreenEntitiesPass | type property | The name onScreenEntitiesAllPass shipped with. Listed as deprecated on the `Metric` page. (27.3+) |
| siriResponsePass | type property | The name siriResponseAllPass shipped with. Listed as deprecated on the `Metric` page. (27.3+) |
| skillsLoadedPass | type property | The name skillsLoadedAllPass shipped with. Listed as deprecated on the `Metric` page. (27.3+) |

### Metric.Value

```swift
enum Value
```

A metric result value.

| Case | Description |
|------|-------------|
| failing | A failing result. |
| ignore | The metric doesn't apply to this sample and aggregators skip it. |
| passing | A passing result. |
| scoring(_:) | A numeric result. |

## Notes

- Availability: iOS 27.0+, iPadOS 27.0+, Mac Catalyst 27.0+, macOS 27.0+, visionOS 27.0+, watchOS 27.0+, Xcode 27.0+.
- An evaluator returns an array of `Metric` values, one for each DataFrame column.
- `CustomStringConvertible` implementations are provided.
- The Siri type properties require iOS 27.3+, iPadOS 27.3+, Mac Catalyst 27.3+, macOS 27.3+, visionOS 27.3+ (their pages list no watchOS).
- The five `...Pass` names are marked deprecated in the topic list of the `Metric` page; their own symbol pages carry no `deprecatedAt`. Prefer the `...AllPass` names.
- The percentage metrics are shown per scenario and left out of the summary, so `aggregateValue(.mean(of:))` returns -1 for `intentsPercentagePass`. Every `Calls` check counts once, so gate a test on `intentsAllPass` and read the share as a diagnostic.
- `Loads(.preferred)` is not graded by `skillsLoadedAllPass`.
- Source fetched 2026-12-23 (DocC JSON; no version in URL).

## Related

- [Evaluator](./evaluator.md)
- [MetricsAggregator](./metrics-aggregator.md)
- [ToolCallEvaluator](./tool-call-evaluator.md)
