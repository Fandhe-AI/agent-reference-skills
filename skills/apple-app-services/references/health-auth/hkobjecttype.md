# HKObjectType

Abstract superclass identifying a specific type of data in the HealthKit store. Never instantiated directly — use one of its concrete subclasses or the provided factory class methods.

## Signature / Usage

Adapted (not in the official docs): uses the `init(_:)` initializers instead of the factory methods deprecated in 27.3.

```swift
// Use the initializers of the concrete subclasses to get typed instances
let stepCountType = HKQuantityType(.stepCount)
let heartRateType = HKQuantityType(.heartRate)
let categoryType  = HKCategoryType(.sleepAnalysis)
```

## Options / Props

| Method / Property | Returns | Description |
|-------------------|---------|-------------|
| `identifier` | `String` | Unique string identifying the object type |
| `quantityType(forIdentifier:)` | `HKQuantityType?` | Numerical sample type (deprecated in 27.3, except macOS) |
| `categoryType(forIdentifier:)` | `HKCategoryType?` | Discrete-value sample type (deprecated in 27.3, except macOS) |
| `characteristicType(forIdentifier:)` | `HKCharacteristicType?` | Static user characteristic (deprecated in 27.3, except macOS) |
| `correlationType(forIdentifier:)` | `HKCorrelationType?` | Grouped subsamples (deprecated in 27.3, except macOS) |
| `workoutType()` | `HKWorkoutType` | Workout data |
| `activitySummaryType()` | `HKActivitySummaryType` | Daily activity ring summary |
| `electrocardiogramType()` | `HKElectrocardiogramType` | ECG data |
| `clinicalType(forIdentifier:)` | `HKClinicalType?` | Clinical record data (deprecated in 27.3, except macOS) |
| `requiresPerObjectAuthorization()` | `Bool` | Whether per-object authorization is needed (e.g. vision prescriptions) |

## Notes

iOS 8.0+, iPadOS 8.0+, macOS 13.0+, watchOS 2.0+, visionOS 1.0+. The framework returns shared (singleton) instances for the same identifier — do not subclass. Concrete subclasses: `HKQuantityType`, `HKCategoryType`, `HKCharacteristicType`, `HKCorrelationType`, `HKWorkoutType`, `HKActivitySummaryType`, `HKElectrocardiogramType`, `HKClinicalType`, `HKSeriesType`.

`quantityType(forIdentifier:)`, `categoryType(forIdentifier:)`, `characteristicType(forIdentifier:)`, `correlationType(forIdentifier:)`, and `clinicalType(forIdentifier:)` are deprecated in 27.3 on iOS, iPadOS, Mac Catalyst, visionOS, and watchOS; their symbol pages show no deprecation for macOS. `HKQuantityType(_:)` and `HKCategoryType(_:)` are available on iOS 15.0+, macOS 13.0+, and watchOS 8.0+.

- The usage example is adapted to use `init(_:)`.
- Source: <https://developer.apple.com/documentation/healthkit/hkobjecttype/quantitytype(foridentifier:)> (fetched 2026-12-23)
- Source: <https://developer.apple.com/documentation/healthkit/hkobjecttype/categorytype(foridentifier:)> (fetched 2026-12-23)
- Source: <https://developer.apple.com/documentation/healthkit/hkobjecttype/characteristictype(foridentifier:)> (fetched 2026-12-23)
- Source: <https://developer.apple.com/documentation/healthkit/hkobjecttype/correlationtype(foridentifier:)> (fetched 2026-12-23)
- Source: <https://developer.apple.com/documentation/healthkit/hkobjecttype/clinicaltype(foridentifier:)> (fetched 2026-12-23)
- Source: <https://developer.apple.com/documentation/healthkit/hkquantitytype/init(_:)> (fetched 2026-12-23)
- Source: <https://developer.apple.com/documentation/healthkit/hkcategorytype/init(_:)> (fetched 2026-12-23)

## Related

- [HKQuantityType](./hkquantitytype.md)
- [HKSampleType](./hksampletype.md)
- [HKHealthStore](./hkhealthstore.md)
