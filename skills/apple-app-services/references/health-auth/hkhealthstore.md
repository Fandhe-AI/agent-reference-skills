# HKHealthStore

The access point for all data managed by HealthKit. Manages authorization, queries, saves, and background delivery.

## Signature / Usage

```swift
let healthStore = HKHealthStore()

// Check availability
guard HKHealthStore.isHealthDataAvailable() else { return }

// Request authorization (async/await)
let typesToRead: Set<HKObjectType> = [HKQuantityType(.stepCount), HKQuantityType(.heartRate)]
let typesToShare: Set<HKSampleType> = [HKQuantityType(.stepCount)]
try await healthStore.requestAuthorization(toShare: typesToShare, read: typesToRead)

// Execute a query
healthStore.execute(query)

// Save a sample
healthStore.save(sample) { success, error in ... }
```

## Options / Props

| Method | Description |
|--------|-------------|
| `isHealthDataAvailable()` | Class method; returns `Bool` — `false` on iPadOS 16 and earlier and on macOS |
| `requestAuthorization(toShare:read:)` | Async throws; presents permission sheet |
| `requestAuthorization(toShare:read:completion:)` | Completion-based variant |
| `authorizationStatus(for:)` | Returns `HKAuthorizationStatus` for a write type |
| `getRequestStatusForAuthorization(toShare:read:completion:)` | Whether the permission sheet would be shown |
| `execute(_:)` | Starts any `HKQuery` subclass |
| `stop(_:)` | Stops a long-running query |
| `save(_:withCompletion:)` | Saves a single `HKObject` |
| `save(_:withCompletion:)` | Saves an array of `HKObject` |
| `delete(_:withCompletion:)` | Deletes a single or array of `HKObject` |
| `deleteObjects(of:predicate:withCompletion:)` | Deletes matching objects by type and predicate |
| `enableBackgroundDelivery(for:frequency:withCompletion:)` | Background update notifications; requires `com.apple.developer.healthkit.background-delivery` entitlement |
| `disableBackgroundDelivery(for:withCompletion:)` | Disables background delivery for a type |
| `preferredUnits(for:completion:)` | Returns user-preferred `HKUnit` per quantity type |
| `earliestPermittedSampleDate()` | Earliest date samples may be saved/read |
| `getEarliestAuthorizedSampleDate(for:completion:)` | Earliest date the person permits your app to read samples for the given types (27.0+) |
| `preferredWorkoutZoneConfiguration(for:)` | Async throws; the person's preferred zone configuration for a quantity type (27.0+) |
| `referenceSex` | Property (`get throws`): sex whose reference ranges classify a clinical measurement (27.3+) |

## Notes

iOS 8.0+, iPadOS 8.0+, macOS 13.0+, watchOS 2.0+, visionOS 1.0+. By default, HealthKit data is available on iOS, watchOS, visionOS, and iPadOS 17+. On iPadOS 16 and earlier and on macOS 13+, the framework is available, but your app can't read or write HealthKit data and `isHealthDataAvailable()` returns `false`; the macOS availability of the members above doesn't change this. Read authorization status is never exposed — HealthKit returns empty results rather than denying access.

- Source: <https://developer.apple.com/documentation/healthkit/hkhealthstore> (fetched 2026-12-23)
- Source: <https://developer.apple.com/documentation/healthkit/hkhealthstore/ishealthdataavailable()> (fetched 2026-12-23)
- Source: <https://developer.apple.com/documentation/healthkit/hkhealthstore/referencesex> (fetched 2026-12-23)
- Source: <https://developer.apple.com/documentation/healthkit/hkhealthstore/getearliestauthorizedsampledate(for:completion:)> (fetched 2026-12-23)
- Source: <https://developer.apple.com/documentation/healthkit/hkhealthstore/preferredworkoutzoneconfiguration(for:)> (fetched 2026-12-23)

## Related

- [HKAuthorizationStatus](./hkauthorizationstatus.md)
- [HKQuery](./hkquery.md)
- [HKObjectType](./hkobjecttype.md)
