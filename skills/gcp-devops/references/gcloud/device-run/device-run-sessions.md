---
source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/device-run/sessions
---

# gcloud device-run sessions

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud beta device-run sessions cancel

```text
NAME
    gcloud beta device-run sessions cancel - cancel a Device Run session

SYNOPSIS
    gcloud beta device-run sessions cancel (SESSION : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta device-run sessions describe

```text
NAME
    gcloud beta device-run sessions describe - describe a Device Run session

SYNOPSIS
    gcloud beta device-run sessions describe (SESSION : --location=LOCATION)
        [--full] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta device-run sessions list

```text
NAME
    gcloud beta device-run sessions list - list all Device Run sessions

SYNOPSIS
    gcloud beta device-run sessions list [--location=LOCATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta device-run sessions submit android-executable

```text
NAME
    gcloud beta device-run sessions submit android-executable - submit a Device
        Run session with an Android executable job

SYNOPSIS
    gcloud beta device-run sessions submit android-executable
        --device=[DEVICE,...] --executable=EXECUTABLE_PATH [--async]
        [--bucket-name=BUCKET_NAME] [--bugreport=BUGREPORT]
        [--coordinates=LATITUDE,LONGITUDE] [--dumpsys=DUMPSYS]
        [--executable-args=[ARG,...]] [--executable-env-vars=[KEY=VALUE,...]]
        [--executable-timeout=EXECUTABLE_TIMEOUT]
        [--flaky-test-attempts=FLAKY_TEST_ATTEMPTS] [--labels=[KEY=VALUE,...]]
        [--locale=LOCALE] [--location=LOCATION] [--orientation=ORIENTATION]
        [--other-files-to-push=[SOURCE=DEST,...]]
        [--paths-to-pull=[DEVICE_PATH,...]] [--video=VIDEO]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta device-run sessions submit instrumentation

```text
NAME
    gcloud beta device-run sessions submit instrumentation - submit a Device
        Run session with an instrumentation job

SYNOPSIS
    gcloud beta device-run sessions submit instrumentation
        --device=[DEVICE,...] --test=TEST_PATH
        [--additional-test-options=[KEY=VALUE,...]] [--async]
        [--bucket-name=BUCKET_NAME] [--bugreport=BUGREPORT]
        [--coordinates=LATITUDE,LONGITUDE] [--dumpsys=DUMPSYS]
        [--flaky-test-attempts=FLAKY_TEST_ATTEMPTS]
        [--[no-]flaky-test-parallel-retry]
        [--flaky-test-retry-level=FLAKY_TEST_RETRY_LEVEL]
        [--instrumentation-timeout=INSTRUMENTATION_TIMEOUT]
        [--labels=[KEY=VALUE,...]] [--locale=LOCALE] [--location=LOCATION]
        [--orchestrator-version=ORCHESTRATOR_VERSION]
        [--orientation=ORIENTATION] [--other-files-to-push=[SOURCE=DEST,...]]
        [--paths-to-pull=[DEVICE_PATH,...]] [--sharding-option=SHARDING_OPTION]
        [--smart-sharding-max-shard-count=SMART_SHARDING_MAX_SHARD_COUNT]
        [--smart-sharding-record-name=SMART_SHARDING_RECORD_NAME]
        [--smart-sharding-target-duration=SMART_SHARDING_TARGET_DURATION]
        [--test-runner-class=TEST_RUNNER_CLASS]
        [--test-targets=[KEY=VALUE,...]]
        [--uniform-sharding-count=UNIFORM_SHARDING_COUNT] [--video=VIDEO]
        [--apps=[APP_PATH,...] | --pre-target-apps=[APP_PATH,...]
          --target-app=APP_PATH --post-target-apps=[APP_PATH,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta device-run sessions wait

```text
NAME
    gcloud beta device-run sessions wait - wait for a Device Run session to
        complete

SYNOPSIS
    gcloud beta device-run sessions wait (SESSION : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha device-run sessions cancel

```text
NAME
    gcloud alpha device-run sessions cancel - cancel a Device Run session

SYNOPSIS
    gcloud alpha device-run sessions cancel (SESSION : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha device-run sessions describe

```text
NAME
    gcloud alpha device-run sessions describe - describe a Device Run session

SYNOPSIS
    gcloud alpha device-run sessions describe (SESSION : --location=LOCATION)
        [--full] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha device-run sessions list

```text
NAME
    gcloud alpha device-run sessions list - list all Device Run sessions

SYNOPSIS
    gcloud alpha device-run sessions list [--location=LOCATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha device-run sessions submit android-executable

```text
NAME
    gcloud alpha device-run sessions submit android-executable - submit a
        Device Run session with an Android executable job

SYNOPSIS
    gcloud alpha device-run sessions submit android-executable
        --device=[DEVICE,...] --executable=EXECUTABLE_PATH [--async]
        [--bucket-name=BUCKET_NAME] [--bugreport=BUGREPORT]
        [--coordinates=LATITUDE,LONGITUDE] [--dumpsys=DUMPSYS]
        [--executable-args=[ARG,...]] [--executable-env-vars=[KEY=VALUE,...]]
        [--executable-timeout=EXECUTABLE_TIMEOUT]
        [--flaky-test-attempts=FLAKY_TEST_ATTEMPTS] [--labels=[KEY=VALUE,...]]
        [--locale=LOCALE] [--location=LOCATION] [--orientation=ORIENTATION]
        [--other-files-to-push=[SOURCE=DEST,...]]
        [--paths-to-pull=[DEVICE_PATH,...]] [--video=VIDEO]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha device-run sessions submit instrumentation

```text
NAME
    gcloud alpha device-run sessions submit instrumentation - submit a Device
        Run session with an instrumentation job

SYNOPSIS
    gcloud alpha device-run sessions submit instrumentation
        --device=[DEVICE,...] --test=TEST_PATH
        [--additional-test-options=[KEY=VALUE,...]] [--async]
        [--bucket-name=BUCKET_NAME] [--bugreport=BUGREPORT]
        [--coordinates=LATITUDE,LONGITUDE] [--dumpsys=DUMPSYS]
        [--flaky-test-attempts=FLAKY_TEST_ATTEMPTS]
        [--[no-]flaky-test-parallel-retry]
        [--flaky-test-retry-level=FLAKY_TEST_RETRY_LEVEL]
        [--instrumentation-timeout=INSTRUMENTATION_TIMEOUT]
        [--labels=[KEY=VALUE,...]] [--locale=LOCALE] [--location=LOCATION]
        [--orchestrator-version=ORCHESTRATOR_VERSION]
        [--orientation=ORIENTATION] [--other-files-to-push=[SOURCE=DEST,...]]
        [--paths-to-pull=[DEVICE_PATH,...]] [--sharding-option=SHARDING_OPTION]
        [--smart-sharding-max-shard-count=SMART_SHARDING_MAX_SHARD_COUNT]
        [--smart-sharding-record-name=SMART_SHARDING_RECORD_NAME]
        [--smart-sharding-target-duration=SMART_SHARDING_TARGET_DURATION]
        [--test-runner-class=TEST_RUNNER_CLASS]
        [--test-targets=[KEY=VALUE,...]]
        [--uniform-sharding-count=UNIFORM_SHARDING_COUNT] [--video=VIDEO]
        [--apps=[APP_PATH,...] | --pre-target-apps=[APP_PATH,...]
          --target-app=APP_PATH --post-target-apps=[APP_PATH,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha device-run sessions submit xctest

```text
NAME
    gcloud alpha device-run sessions submit xctest - submit a Device Run
        session with an iOS XCTest job

SYNOPSIS
    gcloud alpha device-run sessions submit xctest --device=[DEVICE,...]
        --test=TEST_PATH [--additional-apps=[APP_PATH,...]]
        [--[no-]app-privacy-report] [--async] [--bucket-name=BUCKET_NAME]
        [--flaky-test-attempts=FLAKY_TEST_ATTEMPTS] [--labels=[KEY=VALUE,...]]
        [--locale=LOCALE] [--location=LOCATION]
        [--other-files-to-push=[SOURCE=BUNDLE_ID:DEST,...]]
        [--paths-to-pull=[BUNDLE_ID:DEVICE_PATH,...]]
        [--sharding-option=SHARDING_OPTION]
        [--smart-sharding-max-shard-count=SMART_SHARDING_MAX_SHARD_COUNT]
        [--smart-sharding-record-name=SMART_SHARDING_RECORD_NAME]
        [--smart-sharding-target-duration=SMART_SHARDING_TARGET_DURATION]
        [--uniform-sharding-count=UNIFORM_SHARDING_COUNT] [--video=VIDEO]
        [--xcode-version=XCODE_VERSION] [--xctest-timeout=XCTEST_TIMEOUT]
        [--xctestrun-file=XCTESTRUN_FILE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha device-run sessions wait

```text
NAME
    gcloud alpha device-run sessions wait - wait for a Device Run session to
        complete

SYNOPSIS
    gcloud alpha device-run sessions wait (SESSION : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]
```

## Notes

- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-30). Release tracks on this page: alpha, beta.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/device-run/sessions (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
