---
source: https://docs.cloud.google.com/developer-device-platform/device-run/smart-sharding
---

# Device Run smart sharding

Smart sharding distributes Android instrumentation tests and iOS XCTests across parallel shards by expected duration, using historical test timings stored in Cloud Storage, so that the shards finish around the same target time. Uniform sharding divides test cases by count, regardless of how long each test runs. This page covers the algorithm, the YAML timing record, Android Test Orchestrator overhead, and the 30-day window. For the full commands and flags, see `android-instrument.md` and `ios.md`.

## Signature / Usage

The timing record is a YAML file in the session's bucket. `--smart-sharding-record-name` gives its base name:

```text
gs://BUCKET_NAME/automation/smart-sharding/RECORD_NAME.yaml
```

`BUCKET_NAME` is the value of `--bucket-name`, or `PROJECT_ID-devicerun` by default. `RECORD_NAME` excludes the extension (`checkout-suite` maps to `automation/smart-sharding/checkout-suite.yaml`). In the REST API, configure `smartSharding` and give the full `gs://` URI in `smartSharding.timingRecord.gcsInputFile.path`.

Example record with two device contexts, an Android device running with Android Test Orchestrator and an iOS device:

```yaml
records:
- shardingContext:
    deviceModel: shiba
    osVersion: '34'
  testCaseTimingRecords:
  - testCaseName: com.example.shop.CheckoutTest#testCompletePurchase
    timingSamples:
    - duration: 42.180s
      recordTime: '2026-11-08T14:20:11Z'
    - duration: 44.050s
      recordTime: '2026-11-09T16:45:03Z'
  - testCaseName: com.example.shop.CartTest#testApplyPromoCode
    timingSamples:
    - duration: 8.600s
      recordTime: '2026-11-08T14:20:11Z'
    - duration: 9.120s
      recordTime: '2026-11-09T16:45:03Z'
  conditionalOverheads:
  - condition: ANDROID_TEST_ORCHESTRATOR
    timingSamples:
    - duration: 2.850s
      recordTime: '2026-11-08T14:20:11Z'
    - duration: 3.150s
      recordTime: '2026-11-09T16:45:03Z'
- shardingContext:
    deviceModel: iphonese3
    osVersion: '18.4'
  testCaseTimingRecords:
  - testCaseName: ShopTests.CheckoutTests#testApplePaySheet
    timingSamples:
    - duration: 19.340s
      recordTime: '2026-11-09T17:10:29Z'
```

## Options / Props

### Algorithm

| Stage | Behavior |
|---|---|
| 1. Read history | The Device Run service agent reads the YAML file and looks in `records` for a `shardingContext` that matches the job's `deviceModel` and `osVersion` (case-insensitive). Without an exact match, it uses the first `records` entry. If the file doesn't exist, the session is a cold start. |
| 2. Filter samples | Keeps samples whose `recordTime` is within the past 30 days and computes the mean duration of each test case. With `--orchestrator-version`, adds the 30-day mean orchestrator overhead to every test case. |
| 3. Discover tests | Statically inspects the test package, applies `--test-targets`, excludes ignored or suppressed tests, and gives each runnable test unit an expected duration (see the next table). |
| 4. Calculate the shard count | `optimal_shards = max(1, ceil(total_expected_duration / target_duration))`, where `target_duration` is your `--smart-sharding-target-duration` (valid from `2m` to `1h`). The result is then limited to between 1 and the lowest of: the number of runnable test units, `--smart-sharding-max-shard-count` if greater than `0`, and the platform limit (20 shards for physical devices, 200 for Android virtual devices). |
| 5. Assign tests | Sorts test units from slowest to fastest and gives each one to the shard with the smallest accumulated duration (longest-processing-time-first bin packing). |
| 6. Record timings | After all shards finish, collects the durations of passing test cases, removes samples older than 30 days and contexts without valid samples, and writes the file back to Cloud Storage. |

| Test unit | Expected duration |
|---|---|
| Recorded test case | Its 30-day mean (plus the mean orchestrator overhead when Android Test Orchestrator is enabled). On Android, a parameterized JUnit class is one unit: the sum of the recorded durations of its methods. |
| Unrecorded test case in an existing suite | Mean expected duration of all recorded non-zero test cases in the matched record |
| Cold start (no recorded history) | 30 seconds per test unit |

The number of shards is not the number of tests that run concurrently: fewer devices may be available than the number of shards.

### YAML fields

| Field | Type | Description |
|---|---|---|
| `metadata` | Map (`string` to `string`) | Optional suite-level key-value metadata preserved across aggregation updates. |
| `records` | List of objects | Per-device timing entries (`SuiteTimingWithContext`), partitioned by hardware model and OS version. |
| `records[].shardingContext` | Object | Hardware and OS dimensions that scope a set of timing measurements. |
| `records[].shardingContext.deviceModel` | `string` | Model identifier of the device where timings were recorded (for example, `shiba` on Android or `iphonese3` on iOS). |
| `records[].shardingContext.osVersion` | `string` | OS or SDK version of the device (for example, Android API level `'34'` or iOS version `'18.4'`). |
| `records[].testCaseTimingRecords` | List of objects | Historical execution durations for individual passing test cases in this context. |
| `records[].testCaseTimingRecords[].testCaseName` | `string` | Fully qualified test identifier in `package.ClassName#methodName` format (or `package.ClassName` if method metadata is absent). |
| `records[].testCaseTimingRecords[].timingSamples` | List of objects | Rolling 30-day list of measured durations for the test case, appended after passing runs. |
| `timingSamples[].duration` | Duration string | Measured duration formatted in seconds with optional fractional precision (for example, `10s` or `42.180s`). |
| `timingSamples[].recordTime` | Timestamp string | RFC 3339 UTC timestamp indicating when Developer Device Platform recorded the sample (for example, `'2026-11-09T16:45:03Z'`). |
| `records[].conditionalOverheads` | List of objects | Optional execution overheads measured under specific runner modes, scoped to `shardingContext`. Omitted when no conditional overheads apply. |
| `records[].conditionalOverheads[].condition` | `string` | Identifier for the execution condition. Supported value: `ANDROID_TEST_ORCHESTRATOR`. |
| `records[].conditionalOverheads[].timingSamples` | List of objects | Rolling 30-day list of per-transition overhead samples recorded from qualifying shards. |

### Android Test Orchestrator overhead

With `--orchestrator-version`, each test method runs in its own `Instrumentation` process, and the time between tests isn't part of any test's own duration. Each passing shard that runs two or more test cases (`N > 1`) adds one sample to `ANDROID_TEST_ORCHESTRATOR`:

```text
overhead_sample = max(0, total_span - total_test_duration) / (N - 1)
```

On a session with `--orchestrator-version`, the 30-day average of these samples (`avg_overhead`) is added to every test case:

```text
expected_test_duration = avg_test_duration + avg_overhead
```

`total_span` is the time from the earliest test `startTime` to the latest test `endTime` in the shard. Samples are stored for each `shardingContext`, not for each test or shard. If `--orchestrator-version` isn't set on a session, `avg_overhead` is `0s` and existing entries are ignored for that run.

Example from the source: 60 tests of `1s` each, a `3s` average overhead, and a `2m` target give `ceil(240s / 120s)` = 2 shards. Without the overhead, all 60 tests would go into 1 shard that takes nearly four minutes.

### 30-day window and first runs

| Run | Behavior |
|---|---|
| First run (cold start) | Uses the 30-second estimate, so it can allocate more shards than needed or put two slow tests in the same shard. Creates the YAML file when it finishes. |
| Second run | Already uses the durations recorded by the first run. 30 days of history isn't required; a single recorded sample is enough. |
| Later runs | More samples smooth out variance. New test cases use the suite's mean instead of 30 seconds. A device model added with the same record name first uses the existing device's timings, then gets its own `shardingContext`. |

### Incompatible options

| Option | Reason |
|---|---|
| `numShards` or `shardIndex` in `--additional-test-options` | Conflicts with `--sharding-option=smart`; rejected at session submission |
| Bracketed parameterized targets on Android, such as `class com.example.MyTest#myMethod[param1, param2]` | Parameterized classes are scheduled at the class level; target the class (`class com.example.MyTest`) instead |

## Notes

- Status: Preview.
- Size limit: the YAML file can be up to 32 MB, and at most the 20 most recent samples per test and conditional overhead are stored within the 30-day window. If you still exceed the limit, rotate `--smart-sharding-record-name` weekly or delete YAML files over the limit.
- Failed tests aren't recorded. On Android, timings are recorded only from shards whose overall suite result is `PASSED`; on iOS, for individual `PASSED` test cases even if another test case in the shard failed. Skipped test cases and `SKIPPED` shards are excluded.
- Parallel sessions that run the same test suite can share a record file; updates use Cloud Storage object-generation preconditions with retries. Use a distinct record name for each test APK or XCTest bundle.
- A smart shard finishes with `SKIPPED` if all of its assigned tests are skipped or filtered out on the device (for example JUnit `Assume`, `XCTSkip`, `@SdkSuppress`, or `--additional-test-options` filters). `SKIPPED` shards aren't retried with `--flaky-test-attempts`. A job is `SKIPPED` only if all of its shards are, and a session only if all of its jobs are.
- On Android, if `--test-targets` matches no runnable tests during host-side discovery, smart sharding returns an input error instead of running empty shards.
- Source: https://docs.cloud.google.com/developer-device-platform/device-run/smart-sharding (last updated 2026-12-16, retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)

## Related

- [android-instrument.md](./android-instrument.md)
- [ios.md](./ios.md)
- [device-run.md](./device-run.md)
- [share-storage.md](./share-storage.md)
