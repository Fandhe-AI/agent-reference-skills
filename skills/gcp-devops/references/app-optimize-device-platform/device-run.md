---
source: https://docs.cloud.google.com/developer-device-platform/device-run
---

# Device Run overview

Device Run is the Developer Device Platform service that runs tests and executables on physical and virtual Android devices and physical iOS devices. It is driven by `gcloud beta device-run` or the Device Run REST API. This page summarizes capabilities and the settings shared by Android instrumentation tests, Android executables and iOS XCTests. Status: Preview.

## Signature / Usage

### Input validation error

A validation failure ends as `ERROR` instead of `PASSED` or `FAILED`:

```text
Session [session-94b57778] finished with result [ERROR].
JOB NAME  EXECUTION NAME  EXECUTION RESULT
job-000   execution-000   ERROR
```

Show the details with `--full`:

```bash
gcloud beta device-run sessions describe session-94b57778 --full
```

Output resembling:

```text
name: projects/user-test1/locations/global/sessions/session-94b57778
sessionConfig:
  displayName: instrumentation-session
  jobConfigs:
  -   action:
      androidInstrumentationTest:
        testInstallable:
          files:
          -   gcsInputFile:
              path: gs://user-test1-devicerun/automation/inputs/2026-09-16_18:55.17372947_EECF/my-test.apk
    allocationConfig:
      deviceConfigs:
      -   actions:
        -   androidLogcat: {}
        requirement:
          deviceId: mediumphone-arm-34
    displayName: job-000
  outputDirectoryConfig:
    gcsOutputDirectory:
      path: gs://user-test1-devicerun/automation/sessions
sessionReport:
  endTime: '2026-09-16T18:55:49.721Z'
  id: ed681f23-669b-4464-8a93-b28456e58136
  jobReports:
  -   displayName: job-000
    endTime: '2026-09-16T18:55:45.839Z'
    executionReports:
    -   displayName: execution-000
      endTime: '2026-09-16T18:55:46.694Z'
      id: ce370173-af94-4dd7-acc6-0863e4d2e9ec
      result:
        cause:
          summary:
            message: The instrumentation target package does not match any of the
              installable packages.
            reason: INSTRUMENTATION_TARGET_MISMATCH
            type: CUSTOMER
        resultType: ERROR
      startTime: '1970-01-01T00:00:00Z'
      status:
        statusType: PENDING
    id: 953b5106-3c20-40f0-aceb-18af89cd1b83
    result:
      cause:
        summary:
          message: The instrumentation target package does not match any of the installable
            packages.
          reason: INSTRUMENTATION_TARGET_MISMATCH
          type: CUSTOMER
      resultType: ERROR
    startTime: '2026-09-16T18:55:31.651Z'
    status:
      statusType: DONE
  result:
    resultType: ERROR
  startTime: '2026-09-16T18:55:24.442Z'
  status:
    statusType: DONE
```

## Options / Props

### Required flags

| Flag | Description |
|---|---|
| `--device` | The device, for example `--device shiba-35` or `--device iphonese3-18-4`. |
| `--test` | The test package for test runs, for example `--test /path/to/test.apk` or `--test /path/to/MyTests.zip`. |
| `--executable` | The executable binary or script for Android executable runs, for example `--executable /path/to/my_executable`. |

### Capabilities

| Area | Capability |
|---|---|
| Test types | Android instrumentation tests (`.apk`), Android executables (compiled binaries), iOS XCTests (`.zip` test archives, with optional helper `.ipa` packages). |
| Device targeting | `--device` with OS and model identifiers from the Device Catalog; comma-separated IDs or repeated `--device` flags run the same suite on multiple devices in parallel. |
| Execution mode | Synchronous by default (summary on completion); `--async` returns a session ID immediately, monitored with `gcloud beta device-run sessions wait`. |
| Timeouts | `--instrumentation-timeout`, `--executable-timeout` or `--xctest-timeout`; `1m` to `3h`, default `5m`. |
| Flaky tests | `--flaky-test-attempts` sets maximum attempts; Android instrumentation also takes `--flaky-test-retry-level` and `--[no-]flaky-test-parallel-retry`. `SKIPPED` executions are not retried. |
| Billing reports | `sessions describe --full`, the `v1alpha` REST API or `SESSION_ENDED` Pub/Sub notifications show `billingReport` (`physicalDeviceDuration`, `virtualDeviceDuration`). |
| Software versions | `gcloud beta device-run software-versions list` and `describe` show packages such as AndroidX Test Orchestrator and Apple Xcode, supported OS versions and defaults. |
| Android Test Orchestrator | Runs each test in its own `Instrumentation` instance to isolate shared state and crashes. |
| Sharding | `--sharding-option=uniform` (even split across a given number of shards) or `--sharding-option=smart` (historical durations, target total duration). |
| Session control | `sessions list`, `sessions describe`, `sessions cancel` to list, describe, filter or cancel runs. |
| Early validation | Submitted binaries and configuration are validated; errors state causes such as target package mismatches. |

### Cloud Storage paths

| Item | Behavior |
|---|---|
| Default bucket | `PROJECT_ID-devicerun`. |
| Custom bucket | `--bucket-name=my-custom-bucket`. |
| Input files | Local paths given to `--test`, `--executable`, `--target-app`, `--pre-target-apps`, `--post-target-apps` (or deprecated `--apps`), `--additional-apps`, `--other-files-to-push` or `--xctestrun-file` are copied to `gs://BUCKET_NAME/automation/inputs/DATE_TIME_FOUR_CHARS_SUFFIX/` on every run. |
| Direct `gs://` paths | Reference existing Cloud Storage paths to skip upload time for large files. |
| Result files | `gs://BUCKET_NAME/automation/sessions/SESSION_ID/` (`SESSION_ID` starts with `session-`). |

### Session status and result

| Status | Meaning |
|---|---|
| `PENDING` | Waiting for an available device allocation. |
| `RUNNING` | Actively executing on the allocated device. |
| `DONE` | Execution has finished; inspect the result. |
| `SUSPENDED` | Paused, typically while waiting on project or device quota. |

| Result | Meaning |
|---|---|
| `PASSED` | All test cases that ran passed, or the executable exited with code `0`. |
| `FAILED` | One or more test cases failed, or the executable exited non-zero. |
| `ERROR` | Input validation, setup or infrastructure error; inspect `result.cause`. |
| `TIMED_OUT` | Exceeded the configured timeout. |
| `CANCELLED` | Cancelled by the user or the system. |
| `SKIPPED` | Finished without running any test case (all filtered, ignored or skipped, or an empty uniform shard). The device is still allocated. |

## Notes

- Status: Preview.
- Poll `sessions describe` every 30 to 60 seconds, not in a tight loop, or use `sessions wait`.
- `--performance-metrics` samples CPU and memory of the app under test (2026-12-17 release note): https://docs.cloud.google.com/developer-device-platform/release-notes (retrieved 2026-12-24)
- Make sure the `beta` component is installed (`gcloud components install beta`); run `gcloud components update` if `device-run` subcommands are not found.
- You control the Cloud Storage bucket: DDP does not delete its contents. Remove them manually when no longer needed or configure lifecycle management on the bucket (see the Cloud Storage object deletion overview). Deleting objects is irreversible; try it on a disposable bucket first.
- To use the Google Cloud CLI, provide the project ID; append `--help` to any `gcloud` command for usage details. Command summary: https://docs.cloud.google.com/sdk/gcloud/reference/beta/device-run. REST reference: https://docs.cloud.google.com/developer-device-platform/reference/device-run/rest.
- The Android executable page is linked by the source but is not part of this category.
- The source also describes migrating from Firebase Test Lab (links to a migration guide, flag translation and migration skill).
- Source: https://docs.cloud.google.com/developer-device-platform/device-run (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)

## Related

- [android-instrument.md](./android-instrument.md)
- [ios.md](./ios.md)
- [share-storage.md](./share-storage.md)
- [quickstart.md](./quickstart.md)
- [smart-sharding.md](./smart-sharding.md)
- [billing-reports.md](./billing-reports.md)
