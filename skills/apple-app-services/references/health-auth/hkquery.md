# HKQuery

Abstract base class for all HealthKit query objects. Never instantiated directly — use a concrete subclass and execute it via `HKHealthStore.execute(_:)`.

## Signature / Usage

```swift
// Queries are always executed through HKHealthStore
let query = HKSampleQuery(
    sampleType: HKQuantityType(.stepCount),
    predicate: HKQuery.predicateForSamples(withStart: startDate, end: endDate, options: .strictStartDate),
    limit: HKObjectQueryNoLimit,
    sortDescriptors: nil
) { _, samples, error in ... }

healthStore.execute(query)
```

## Options / Props

| Property | Type | Description |
|----------|------|-------------|
| `predicate` | `NSPredicate?` | Filters objects at the database level (converted to SQL) |
| `objectType` | `HKObjectType?` | The type of objects being queried |

**Common predicate factory methods:**

| Method | Description |
|--------|-------------|
| `predicateForSamples(withStart:end:options:)` | Filter by date range |
| `predicateForObject(with:)` | Filter by UUID |
| `predicateForObjects(from:)` | Filter by source app |
| `predicateForObjects(withMetadataKey:)` | Filter by metadata key |
| `predicateForQuantitySamples(with:quantity:)` | Filter by quantity comparison |
| `predicateForWorkouts(with:)` | Filter by workout activity type |

## Notes

iOS 8.0+, iPadOS 8.0+, macOS 13.0+, watchOS 2.0+, visionOS 1.0+. Only use HealthKit-provided predicate key paths — custom NSExpression or key paths not in the HealthKit predicate API are rejected. Queries are immutable once created. Concrete subclasses: `HKSampleQuery`, `HKStatisticsQuery`, `HKStatisticsCollectionQuery`, `HKObserverQuery`, `HKAnchoredObjectQuery`, `HKCorrelationQuery`, `HKSourceQuery`.

- `predicateForWorkouts(with:totalDistance:)` is deprecated in 27.3; the symbol page says to use `predicateForWorkoutsWithOperatorType:quantityType:sumQuantity:` with the `HKQuantityType` of the distance type. `predicateForWorkouts(with:)` (activity type) is not deprecated.
- Source: <https://developer.apple.com/documentation/healthkit/hkquery/predicateforworkouts(with:totaldistance:)> (fetched 2026-12-23)
- Source: <https://developer.apple.com/documentation/healthkit/hkquery/predicateforworkouts(with:)> (fetched 2026-12-23)

## Related

- [HKSampleQuery](./hksamplequery.md)
- [HKStatisticsQuery](./hkstatisticsquery.md)
- [HKStatisticsCollectionQuery](./hkstatisticscollectionquery.md)
- [HKObserverQuery](./hkobserverquery.md)
- [HKHealthStore](./hkhealthstore.md)
