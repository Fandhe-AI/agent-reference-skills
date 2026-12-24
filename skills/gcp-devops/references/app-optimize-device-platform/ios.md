---
source: https://docs.cloud.google.com/developer-device-platform/device-run/ios
---

# Run an iOS XCTest with Device Run

Build and package XCTests into a ZIP, then run them on physical iOS devices with `gcloud beta device-run sessions submit xctest` and find results in Cloud Storage and the Google Cloud console. Status: Preview (`gcloud beta`).

## Signature / Usage

### Build for physical iOS devices

Workspace:

```bash
xcodebuild build-for-testing \
  -workspace YourProject.xcworkspace \
  -scheme YourScheme \
  -derivedDataPath ./build \
  -destination "generic/platform=iOS"
```

Standalone project:

```bash
xcodebuild build-for-testing \
  -project YourProject.xcodeproj \
  -scheme YourScheme \
  -derivedDataPath ./build \
  -destination "generic/platform=iOS"
```

Build products are under `./build/Build/Products`.

### Verify signatures

```bash
codesign --verify --deep --verbose ./build/Build/Products/Debug-iphoneos/YourApp.app
```

Expected output: `YourApp.app: valid on disk`. For an XCUITest, also verify the runner:

```bash
codesign --verify --deep --verbose ./build/Build/Products/Debug-iphoneos/YourApp-Runner.app
```

### Create the ZIP

`Debug-iphoneos/` and the `.xctestrun` file must be at the root of the ZIP; do not zip the outer `Products/` or `build/` folder.

```bash
cd ./build/Build/Products
zip -r MyTests.zip Debug-iphoneos *.xctestrun
```

### Run a test (required: `--device` and `--test`)

```bash
gcloud beta device-run sessions submit xctest \
  --device iphonese3-18-4 \
  --test ./MyTests.zip
```

```text
Creating session [session-ee78b0ed] in location [global].
Result files will be stored at [https://console.cloud.google.com/storage/browser/BUCKET_NAME/automation/sessions/session-ee78b0ed/].

Waiting for session [session-ee78b0ed] to complete....
```

### Asynchronous run

```bash
gcloud beta device-run sessions submit xctest \
  --device iphonese3-18-4 \
  --test ./IOS_TESTS.zip \
  --async
```

```bash
gcloud beta device-run sessions wait SESSION_ID
```

### Multiple devices

```bash
gcloud beta device-run sessions submit xctest \
  --device iphonese3-18-4,iphonese3-26-3 \
  --test ./IOS_TESTS.zip
```

```bash
gcloud beta device-run sessions submit xctest \
  --device iphonese3-18-4 \
  --device iphonese3-26-3 \
  --test ./IOS_TESTS.zip
```

### Test timeout

```bash
gcloud beta device-run sessions submit xctest \
  --device iphonese3-18-4 \
  --test ./IOS_TESTS.zip \
  --xctest-timeout=10m
```

### Xcode versions

```bash
gcloud beta device-run software-versions list
```

```bash
gcloud beta device-run software-versions describe xcode-26-2
```

```bash
gcloud beta device-run sessions submit xctest \
  --device iphonese3-18-4 \
  --test ./IOS_TESTS.zip \
  --xcode-version=26.2
```

### Choose devices

```bash
gcloud beta device-run devices list --filter="platform=IOS"
```

```text
ID                MAKE   NAME           STATE   HARDWARE_TYPE  OS_VERSION  CAPACITY  AVAILABILITY  PRODUCTS
iphone16pro-18-3  Apple  iPhone 16 Pro  ACTIVE  PHYSICAL       18.3        MEDIUM    MEDIUM        Automation
iphonese3-18-4    Apple  iPhone SE 3    ACTIVE  PHYSICAL       18.4        MEDIUM    MEDIUM        Automation
iphonese3-26-3    Apple  iPhone SE 3    ACTIVE  PHYSICAL       26.3        HIGH      MEDIUM        Automation
iphone17pro-26-5  Apple  iPhone 17 Pro  ACTIVE  PHYSICAL       26.5        HIGH      HIGH          Automation
iphone18pro-27-2  Apple  iPhone 18 Pro  ACTIVE  PHYSICAL       27.2        HIGH      HIGH          Automation
```

### Uniform sharding

```bash
gcloud beta device-run sessions submit xctest \
    --test ./MyTests.zip \
    --device iphonese3-18-4,iphone16pro-18-3 \
    --sharding-option=uniform \
    --uniform-sharding-count=2
```

### Smart sharding

```bash
gcloud beta device-run sessions submit xctest \
    --test ./MyTests.zip \
    --device iphonese3-18-4,iphonese3-26-3,iphone16pro-18-3 \
    --sharding-option=smart \
    --smart-sharding-max-shard-count=3 \
    --smart-sharding-target-duration=5m \
    --smart-sharding-record-name=xctest-suite
```

### Manage sessions

```bash
gcloud beta device-run sessions describe SESSION_ID
```

```bash
gcloud beta device-run sessions list --limit=10
```

```bash
gcloud beta device-run sessions cancel SESSION_ID
```

```bash
gcloud alpha device-run operations cancel OPERATION_ID
```

`sessions describe --full` adds device allocations, execution IDs, Cloud Storage artifact paths and per-run `billingReport` device durations.

## Options / Props

### xctest flags

| Flag | Description |
|---|---|
| `--device` | Required (at least one); repeat or comma-separate for multiple devices. |
| `--test` | Required; the ZIP (local or `gs://`). |
| `--additional-apps=/path/to/AdditionalApp.ipa` | Install extra `.ipa` packages before the test. |
| `--xctestrun-file=/path/to/CustomTests.xctestrun` | Custom `.xctestrun` configuration. |
| `--xcode-version=xcode-26-2` | Xcode version, as a catalog ID (`xcode-26-2`) or a version number (`26.2`), both used by the source. |
| `--xctest-timeout=10m` | Valid range `1m` to `3h`; default `5m`. |
| `--labels=env=staging,owner=my-team` | User-defined metadata on the session. |
| `--video=always` or `--video=on-failure` | One video per UI test case; requires iOS 17 or later; unit tests are not recorded. |
| `--other-files-to-push=/tmp/data.txt=com.example.app:/Documents/data.txt` | Push files to the app data container before the test. |
| `--paths-to-pull=com.example.app:/Documents/output.txt` | Pull files from the app data container afterwards. |
| `--flaky-test-attempts=3` | Maximum attempts; default `1`. |
| `--bucket-name=my-custom-bucket` | Custom bucket; default `PROJECT_ID-devicerun`. |
| `--async` | Return a session ID immediately. |
| `--sharding-option` | `uniform` or `smart`. |
| `--uniform-sharding-count=` | Shards for uniform sharding; valid range `1` to `20`. |
| `--smart-sharding-max-shard-count=` | Maximum shards; unset or `0` uses system-defined limits; valid range `0` to `20`. |
| `--smart-sharding-target-duration=` | Target time per shard; valid range `2m` to `1h`; required with `--sharding-option=smart`. |
| `--smart-sharding-record-name=` | Record file name without the YAML extension; required with `--sharding-option=smart`. |

## Notes

- Status: Preview. The 2026-12-15 release note announces `gcloud beta device-run sessions submit xctest`, a maximum test timeout of three hours, the iPhone 18 Pro device (`iphone18pro-27-2`) and Xcode 27.2 (`xcode-27-2`). gcloud 593.0.0 had `submit xctest` only under `gcloud alpha device-run`; update the CLI if the `beta` command is not found. The source still uses `gcloud alpha` for `operations cancel`.
- Test filtering uses `OnlyTestIdentifiers` and `SkipTestIdentifiers` in `.xctestrun` (or `--xctestrun-file`). Discovery does not find superclass-inherited test methods, and only XCTest `test*` methods are supported (not Swift Testing `@Test`).
- Do not overwrite a shared `gs://` input right after submitting a session that references it; Device Run stages `gs://` inputs asynchronously.
- Sharding can cost more. Each `--device` entry creates a job that runs the shards on that device pool.
- Signing: configure code signing for the app target and the test runner target in Xcode. You do not need to register Device Run device UDIDs in your Apple Developer account; DDP re-signs the app and test bundles with a lab provisioning profile, so a valid local development certificate and provisioning profile is enough. A `YourApp-Runner.app` exists only for XCUITest targets; application-hosted unit tests are embedded in the host app.
- Firebase Test Lab: Device Run accepts the same test package (the `Debug-iphoneos/` directory and the `.xctestrun` file from `Build/Products`), so an existing packaging pipeline can be reused unchanged.
- Large ZIP or IPA uploads are slow; reference existing `gs://` paths directly.
- Release notes: https://docs.cloud.google.com/developer-device-platform/release-notes (retrieved 2026-12-24)
- Source: https://docs.cloud.google.com/developer-device-platform/device-run/ios (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)

## Related

- [device-run.md](./device-run.md)
- [android-instrument.md](./android-instrument.md)
- [share-storage.md](./share-storage.md)
- [smart-sharding.md](./smart-sharding.md)
