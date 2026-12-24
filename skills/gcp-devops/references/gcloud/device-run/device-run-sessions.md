---
source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/device-run/sessions
---

# gcloud device-run sessions

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud beta device-run sessions cancel

Adapted (not in the official docs): in this help text, the `cancel` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`SESSION_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta device-run sessions cancel - cancel a Device Run session

SYNOPSIS
    gcloud beta device-run sessions cancel (SESSION : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To cancel a running Device Run session in location us-central1, run:

        $ gcloud beta device-run sessions cancel SESSION_ID \
            --location=us-central1 \
            --project=PROJECT_ID
```

### gcloud beta device-run sessions describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`SESSION_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta device-run sessions describe - describe a Device Run session

SYNOPSIS
    gcloud beta device-run sessions describe (SESSION : --location=LOCATION)
        [--full] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To describe a session named SESSION_ID in location us-central1, run:

        $ gcloud beta device-run sessions describe SESSION_ID \
            --location=us-central1 \
            --project=PROJECT_ID

    To display full details of a session, run:

        $ gcloud beta device-run sessions describe SESSION_ID \
            --location=us-central1 --full \
            --project=PROJECT_ID
```

### gcloud beta device-run sessions list

```text
NAME
    gcloud beta device-run sessions list - list all Device Run sessions

SYNOPSIS
    gcloud beta device-run sessions list [--location=LOCATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    The following command lists all Device Run sessions in location
    us-central1:

        $ gcloud beta device-run sessions list --location=us-central1
```

### gcloud beta device-run sessions submit android-executable

Adapted (not in the official docs): in this help text, the `android-executable` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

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

EXAMPLES
    To submit an Android executable session on a device with ID my-device-id,
    run:

        $ gcloud beta device-run sessions submit android-executable \
            --device=my-device-id \
            --executable=gs://my-bucket/my_executable \
            --executable-args="--flag1=value1,--flag2=value2" \
            --bucket-name=my-bucket \
            --project=PROJECT_ID

    To submit an Android executable session asynchronously without waiting for
    it to complete, run:

        $ gcloud beta device-run sessions submit android-executable \
            --device=my-device-id \
            --executable=gs://my-bucket/my_executable \
            --bucket-name=my-bucket --async \
            --project=PROJECT_ID
```

### gcloud beta device-run sessions submit instrumentation

Adapted (not in the official docs): in this help text, the `instrumentation` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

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
        [--paths-to-pull=[DEVICE_PATH,...]] [--[no-]performance-metrics]
        [--performance-metrics-target-package=PACKAGE]
        [--sharding-option=SHARDING_OPTION]
        [--smart-sharding-max-shard-count=SMART_SHARDING_MAX_SHARD_COUNT]
        [--smart-sharding-record-name=SMART_SHARDING_RECORD_NAME]
        [--smart-sharding-target-duration=SMART_SHARDING_TARGET_DURATION]
        [--test-runner-class=TEST_RUNNER_CLASS]
        [--test-targets=[KEY=VALUE,...]]
        [--uniform-sharding-count=UNIFORM_SHARDING_COUNT] [--video=VIDEO]
        [--apps=[APP_PATH,...] | --pre-target-apps=[APP_PATH,...]
          --target-app=APP_PATH --post-target-apps=[APP_PATH,...]]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To submit an instrumentation session in location us-central1 on a device
    with ID my-device-id, run:

        $ gcloud beta device-run sessions submit instrumentation \
            --location=us-central1 --device=my-device-id \
            --target-app=gs://my-bucket/app.apk \
            --test=gs://my-bucket/test.apk --bucket-name=my-bucket \
            --project=PROJECT_ID

    To submit an instrumentation session that installs helper.apk before and
    plugin.apk after the target application app.apk, run:

        $ gcloud beta device-run sessions submit instrumentation \
            --location=us-central1 --device=my-device-id \
            --pre-target-apps=gs://my-bucket/helper.apk \
            --target-app=gs://my-bucket/app.apk \
            --post-target-apps=gs://my-bucket/plugin.apk \
            --test=gs://my-bucket/test.apk --bucket-name=my-bucket \
            --project=PROJECT_ID

    To submit an instrumentation session asynchronously without waiting for it
    to complete, run:

        $ gcloud beta device-run sessions submit instrumentation \
            --location=us-central1 --device=my-device-id \
            --target-app=gs://my-bucket/app.apk \
            --test=gs://my-bucket/test.apk --bucket-name=my-bucket --async \
            --project=PROJECT_ID
```

### gcloud beta device-run sessions submit xctest

Adapted (not in the official docs): in this help text, the `xctest` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta device-run sessions submit xctest - submit a Device Run session
        with an iOS XCTest job

SYNOPSIS
    gcloud beta device-run sessions submit xctest --device=[DEVICE,...]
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

EXAMPLES
    To submit an XCTest session on an iPhone 16 Pro, run:

        $ gcloud beta device-run sessions submit xctest \
            --device=iphone16pro-18-3 --test=gs://my-bucket/SmokeTests.zip \
            --bucket-name=my-bucket \
            --project=PROJECT_ID

    To submit an XCTest session asynchronously without waiting for it to
    complete, run:

        $ gcloud beta device-run sessions submit xctest \
            --device=iphone16pro-18-3 --test=gs://my-bucket/SmokeTests.zip \
            --bucket-name=my-bucket --async \
            --project=PROJECT_ID
```

### gcloud beta device-run sessions wait

```text
NAME
    gcloud beta device-run sessions wait - wait for a Device Run session to
        complete

SYNOPSIS
    gcloud beta device-run sessions wait (SESSION : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To wait for a session named my-session in location us-central1 to complete,
    run:

        $ gcloud beta device-run sessions wait my-session \
            --location=us-central1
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
        [--paths-to-pull=[DEVICE_PATH,...]] [--[no-]performance-metrics]
        [--performance-metrics-target-package=PACKAGE]
        [--sharding-option=SHARDING_OPTION]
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

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud beta device-run sessions cancel` | `SESSION` | POSITIONAL ARGUMENTS | ID of the session or fully qualified identifier for the session. |
| `gcloud beta device-run sessions cancel` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Cloud location for the session. |
| `gcloud beta device-run sessions describe` | `SESSION` | POSITIONAL ARGUMENTS | ID of the session or fully qualified identifier for the session. |
| `gcloud beta device-run sessions describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Cloud location for the session. |
| `gcloud beta device-run sessions describe` | `--full` | FLAGS | Display full session details instead of the simplified summary. |
| `gcloud beta device-run sessions list` | `--location=LOCATION` | FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud beta device-run sessions list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud beta device-run sessions list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud beta device-run sessions list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud beta device-run sessions list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud beta device-run sessions list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud beta device-run sessions submit android-executable` | `--device=[DEVICE,...]` | REQUIRED FLAGS | Id of the device type to run the executable on. |
| `gcloud beta device-run sessions submit android-executable` | `--executable=EXECUTABLE_PATH` | REQUIRED FLAGS | The path to the Android executable to run. |
| `gcloud beta device-run sessions submit android-executable` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud beta device-run sessions submit android-executable` | `--bucket-name=BUCKET_NAME` | OPTIONAL FLAGS | The name of a Google Cloud Storage bucket to store artifacts, including local input files and output files. |
| `gcloud beta device-run sessions submit android-executable` | `--bugreport=BUGREPORT` | OPTIONAL FLAGS | Specify when to collect bugreport from the device. |
| `gcloud beta device-run sessions submit android-executable` | `--coordinates=LATITUDE,LONGITUDE` | OPTIONAL FLAGS | Specify the mock location coordinates (latitude and longitude) to set on the device before running the test. |
| `gcloud beta device-run sessions submit android-executable` | `--dumpsys=DUMPSYS` | OPTIONAL FLAGS | Specify when to collect dumpsys logs from the device. |
| `gcloud beta device-run sessions submit android-executable` | `--executable-args=[ARG,...]` | OPTIONAL FLAGS | Arguments to pass to the executable when executing on the device. |
| `gcloud beta device-run sessions submit android-executable` | `--executable-env-vars=[KEY=VALUE,...]` | OPTIONAL FLAGS | A dictionary of environment variables to set for the executable process on the device. |
| `gcloud beta device-run sessions submit android-executable` | `--executable-timeout=EXECUTABLE_TIMEOUT` | OPTIONAL FLAGS | Specify the maximum duration allowed for the executable to run (e.g., 10m, 15m, 1h). |
| `gcloud beta device-run sessions submit android-executable` | `--flaky-test-attempts=FLAKY_TEST_ATTEMPTS` | OPTIONAL FLAGS | Specify the maximum number of execution attempts per job to handle flakiness. |
| `gcloud beta device-run sessions submit android-executable` | `--labels=[KEY=VALUE,...]` | OPTIONAL FLAGS | A dictionary of user-defined key-value labels to attach to the session. |
| `gcloud beta device-run sessions submit android-executable` | `--locale=LOCALE` | OPTIONAL FLAGS | Locale code to set on the device for the execution. |
| `gcloud beta device-run sessions submit android-executable` | `--location=LOCATION` | OPTIONAL FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud beta device-run sessions submit android-executable` | `--orientation=ORIENTATION` | OPTIONAL FLAGS | Orientation of the device for the execution. |
| `gcloud beta device-run sessions submit android-executable` | `--other-files-to-push=[SOURCE=DEST,...]` | OPTIONAL FLAGS | A dictionary of additional files to be pushed to the device before running the executable. |
| `gcloud beta device-run sessions submit android-executable` | `--paths-to-pull=[DEVICE_PATH,...]` | OPTIONAL FLAGS | A list of file or directory paths to pull from the device following execution completion. |
| `gcloud beta device-run sessions submit android-executable` | `--video=VIDEO` | OPTIONAL FLAGS | Specify when to record video of the device screen during the run. |
| `gcloud beta device-run sessions submit instrumentation` | `--device=[DEVICE,...]` | REQUIRED FLAGS | Id of the device type to run the test on. |
| `gcloud beta device-run sessions submit instrumentation` | `--test=TEST_PATH` | REQUIRED FLAGS | The path to the APK file containing instrumentation tests. |
| `gcloud beta device-run sessions submit instrumentation` | `--additional-test-options=[KEY=VALUE,...]` | OPTIONAL FLAGS | A dictionary of additional options to pass to the instrumentation test. |
| `gcloud beta device-run sessions submit instrumentation` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud beta device-run sessions submit instrumentation` | `--bucket-name=BUCKET_NAME` | OPTIONAL FLAGS | The name of a Google Cloud Storage bucket to store test artifacts, including local input files, test output files, and smart sharding timing records. |
| `gcloud beta device-run sessions submit instrumentation` | `--bugreport=BUGREPORT` | OPTIONAL FLAGS | Specify when to collect bugreport from the device. |
| `gcloud beta device-run sessions submit instrumentation` | `--coordinates=LATITUDE,LONGITUDE` | OPTIONAL FLAGS | Specify the mock location coordinates (latitude and longitude) to set on the device before running the test. |
| `gcloud beta device-run sessions submit instrumentation` | `--dumpsys=DUMPSYS` | OPTIONAL FLAGS | Specify when to collect dumpsys from the device. |
| `gcloud beta device-run sessions submit instrumentation` | `--flaky-test-attempts=FLAKY_TEST_ATTEMPTS` | OPTIONAL FLAGS | Specify the maximum number of execution attempts per test shard to handle flakiness or infrastructure errors. |
| `gcloud beta device-run sessions submit instrumentation` | `--[no-]flaky-test-parallel-retry` | OPTIONAL FLAGS | Whether to retry the test failures in parallel. |
| `gcloud beta device-run sessions submit instrumentation` | `--flaky-test-retry-level=FLAKY_TEST_RETRY_LEVEL` | OPTIONAL FLAGS | Specify the level to retry the test failures. |
| `gcloud beta device-run sessions submit instrumentation` | `--instrumentation-timeout=INSTRUMENTATION_TIMEOUT` | OPTIONAL FLAGS | Specify the maximum duration allowed for the instrumentation test run (e.g., 10m, 20s, 1h). |
| `gcloud beta device-run sessions submit instrumentation` | `--labels=[KEY=VALUE,...]` | OPTIONAL FLAGS | A dictionary of user-defined key-value labels to attach to the session. |
| `gcloud beta device-run sessions submit instrumentation` | `--locale=LOCALE` | OPTIONAL FLAGS | Specify the locale (language and region) to switch the device to before running the test. |
| `gcloud beta device-run sessions submit instrumentation` | `--location=LOCATION` | OPTIONAL FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud beta device-run sessions submit instrumentation` | `--orchestrator-version=ORCHESTRATOR_VERSION` | OPTIONAL FLAGS | Specify the version of the Android Test Orchestrator to use during test execution. |
| `gcloud beta device-run sessions submit instrumentation` | `--orientation=ORIENTATION` | OPTIONAL FLAGS | Specify the orientation to set the device to before running the test. |
| `gcloud beta device-run sessions submit instrumentation` | `--other-files-to-push=[SOURCE=DEST,...]` | OPTIONAL FLAGS | A dictionary of additional files to be pushed to the device before running the test. |
| `gcloud beta device-run sessions submit instrumentation` | `--paths-to-pull=[DEVICE_PATH,...]` | OPTIONAL FLAGS | A list of file or directory paths to pull from the device following test completion. |
| `gcloud beta device-run sessions submit instrumentation` | `--[no-]performance-metrics` | OPTIONAL FLAGS | Whether to collect performance metrics (CPU usage and memory usage) of an Android application during the test run. |
| `gcloud beta device-run sessions submit instrumentation` | `--performance-metrics-target-package=PACKAGE` | OPTIONAL FLAGS | Android package name (e.g., com.example.app) to collect performance metrics for when --performance-metrics is enabled. |
| `gcloud beta device-run sessions submit instrumentation` | `--sharding-option=SHARDING_OPTION` | OPTIONAL FLAGS | Specify the sharding strategy to partition the test execution across multiple device allocations. |
| `gcloud beta device-run sessions submit instrumentation` | `--smart-sharding-max-shard-count=SMART_SHARDING_MAX_SHARD_COUNT` | OPTIONAL FLAGS | Specify the maximum number of shards to create for smart sharding. |
| `gcloud beta device-run sessions submit instrumentation` | `--smart-sharding-record-name=SMART_SHARDING_RECORD_NAME` | OPTIONAL FLAGS | Specify the name of the smart sharding record file, excluding the file extension. |
| `gcloud beta device-run sessions submit instrumentation` | `--smart-sharding-target-duration=SMART_SHARDING_TARGET_DURATION` | OPTIONAL FLAGS | Specify the targeted execution time (e.g., 2m, 10m, 1h) per shard for smart sharding. |
| `gcloud beta device-run sessions submit instrumentation` | `--test-runner-class=TEST_RUNNER_CLASS` | OPTIONAL FLAGS | The instrumentation test runner class to use. |
| `gcloud beta device-run sessions submit instrumentation` | `--test-targets=[KEY=VALUE,...]` | OPTIONAL FLAGS | A list of test targets or target filters to run. |
| `gcloud beta device-run sessions submit instrumentation` | `--uniform-sharding-count=UNIFORM_SHARDING_COUNT` | OPTIONAL FLAGS | Specify the total number of shards to create for uniform sharding. |
| `gcloud beta device-run sessions submit instrumentation` | `--video=VIDEO` | OPTIONAL FLAGS | Specify when to record video of the device screen during the test run. |
| `gcloud beta device-run sessions submit instrumentation` | `--apps=[APP_PATH,...]` | OPTIONAL FLAGS | (DEPRECATED) A list of application binary files (.apk, .aab, or .apks) to install before running the test. |
| `gcloud beta device-run sessions submit instrumentation` | `--pre-target-apps=[APP_PATH,...]` | OPTIONAL FLAGS | A list of application binary files (.apk, .aab, or .apks) to install before the application specified by --target-app (if any). |
| `gcloud beta device-run sessions submit instrumentation` | `--target-app=APP_PATH` | OPTIONAL FLAGS | The application binary file (.apk, .aab, or .apks) of the primary Android package to install, i.e., the application under test. |
| `gcloud beta device-run sessions submit instrumentation` | `--post-target-apps=[APP_PATH,...]` | OPTIONAL FLAGS | A list of application binary files (.apk, .aab, or .apks) to install after the application specified by --target-app (if any). |
| `gcloud beta device-run sessions submit xctest` | `--device=[DEVICE,...]` | REQUIRED FLAGS | Id of the device type to run the test on. |
| `gcloud beta device-run sessions submit xctest` | `--test=TEST_PATH` | REQUIRED FLAGS | The path to the .zip file containing the iOS app and XCTest files. |
| `gcloud beta device-run sessions submit xctest` | `--additional-apps=[APP_PATH,...]` | OPTIONAL FLAGS | A list of additional application binary files (.ipa) to install before running the test. |
| `gcloud beta device-run sessions submit xctest` | `--[no-]app-privacy-report` | OPTIONAL FLAGS | Whether to collect Apple's App Privacy Report during the test run. |
| `gcloud beta device-run sessions submit xctest` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud beta device-run sessions submit xctest` | `--bucket-name=BUCKET_NAME` | OPTIONAL FLAGS | The name of a Google Cloud Storage bucket to store test artifacts, including local input files, test output files, and smart sharding timing records. |
| `gcloud beta device-run sessions submit xctest` | `--flaky-test-attempts=FLAKY_TEST_ATTEMPTS` | OPTIONAL FLAGS | Specify the maximum number of execution attempts per test shard to handle flakiness or infrastructure errors. |
| `gcloud beta device-run sessions submit xctest` | `--labels=[KEY=VALUE,...]` | OPTIONAL FLAGS | A dictionary of user-defined key-value labels to attach to the session. |
| `gcloud beta device-run sessions submit xctest` | `--locale=LOCALE` | OPTIONAL FLAGS | Specify the locale (language and region) to switch the iOS application to before running the test. |
| `gcloud beta device-run sessions submit xctest` | `--location=LOCATION` | OPTIONAL FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud beta device-run sessions submit xctest` | `--other-files-to-push=[SOURCE=BUNDLE_ID:DEST,...]` | OPTIONAL FLAGS | A dictionary of additional files to be pushed to the device before running the test. |
| `gcloud beta device-run sessions submit xctest` | `--paths-to-pull=[BUNDLE_ID:DEVICE_PATH,...]` | OPTIONAL FLAGS | A list of file or directory paths to pull from the device following test completion, in the format BUNDLE\_ID:DEVICE\_PATH. |
| `gcloud beta device-run sessions submit xctest` | `--sharding-option=SHARDING_OPTION` | OPTIONAL FLAGS | Specify the sharding strategy to partition the test execution across multiple device allocations. |
| `gcloud beta device-run sessions submit xctest` | `--smart-sharding-max-shard-count=SMART_SHARDING_MAX_SHARD_COUNT` | OPTIONAL FLAGS | Specify the maximum number of shards to create for smart sharding. |
| `gcloud beta device-run sessions submit xctest` | `--smart-sharding-record-name=SMART_SHARDING_RECORD_NAME` | OPTIONAL FLAGS | Specify the name of the smart sharding record file, excluding the file extension. |
| `gcloud beta device-run sessions submit xctest` | `--smart-sharding-target-duration=SMART_SHARDING_TARGET_DURATION` | OPTIONAL FLAGS | Specify the targeted execution time (e.g., 2m, 10m, 1h) per shard for smart sharding. |
| `gcloud beta device-run sessions submit xctest` | `--uniform-sharding-count=UNIFORM_SHARDING_COUNT` | OPTIONAL FLAGS | Specify the total number of shards to create for uniform sharding. |
| `gcloud beta device-run sessions submit xctest` | `--video=VIDEO` | OPTIONAL FLAGS | Specify when to record video of the device screen during the test run. |
| `gcloud beta device-run sessions submit xctest` | `--xcode-version=XCODE_VERSION` | OPTIONAL FLAGS | The catalog ID or version string of the Xcode version to use for the test run (e.g. xcode-26-2 or 26.2). |
| `gcloud beta device-run sessions submit xctest` | `--xctest-timeout=XCTEST_TIMEOUT` | OPTIONAL FLAGS | Specify the maximum duration allowed for the XCTest run (e.g., 10m, 15m, 1h). |
| `gcloud beta device-run sessions submit xctest` | `--xctestrun-file=XCTESTRUN_FILE` | OPTIONAL FLAGS | The path to the custom .xctestrun file. |
| `gcloud beta device-run sessions wait` | `SESSION` | POSITIONAL ARGUMENTS | ID of the session or fully qualified identifier for the session. |
| `gcloud beta device-run sessions wait` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Cloud location for the session. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `android-executable` / `cancel` / `instrumentation` / `xctest` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`SESSION_ID`), also in their descriptions.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Deprecated flag: the help text of `gcloud alpha device-run sessions submit instrumentation` and `gcloud beta device-run sessions submit instrumentation` marks `--apps` as deprecated ("The --apps flag is deprecated and will be removed in an upcoming release. Use --target-app, --pre-target-apps and --post-target-apps instead."); the examples on this page do not use `--apps`.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/device-run/sessions (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
