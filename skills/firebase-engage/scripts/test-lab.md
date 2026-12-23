---
source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/firebase/test/ios/run
---

# Test Lab commands

Look up devices and run tests with the gcloud CLI. Test Lab shuts down on September 30, 2027.

## Signature / Usage

### Devices

Snippet taken from https://firebase.google.com/docs/test-lab/troubleshooting

```bash
gcloud firebase test android models describe MODEL
```

```bash
gcloud firebase test ios models describe MODEL
```

### Run

Android instrumentation test. Snippet taken from https://docs.cloud.google.com/developer-device-platform/device-run/migrate/flag-command-translation

```bash
gcloud firebase test android run \
  --app=app-debug.apk \
  --test=app-debug-androidTest.apk \
  --device model=shiba,version=36 \
  --timeout=5m \
  --num-flaky-test-attempts=2 \
  --directories-to-pull=/sdcard/screenshots \
  --environment-variables key=value
```

iOS XCTest on one device:

```bash
gcloud beta firebase test ios run --test=XCTEST_ZIP --device=model=ipad5,version=11.2
```

iOS game loop:

```bash
gcloud beta firebase test ios run --type=game-loop --app=app.ipa --scenario-numbers=1,2,3
```

### Successor: Developer Device Platform (preview)

Snippet taken from https://docs.cloud.google.com/developer-device-platform/device-run/migrate/flag-command-translation

```bash
gcloud beta device-run sessions submit instrumentation \
  --device=shiba-36 \
  --target-app=app-debug.apk \
  --test=app-debug-androidTest.apk \
  --instrumentation-timeout=5m \
  --flaky-test-attempts=3 \
  --paths-to-pull=/sdcard/screenshots \
  --additional-test-options=key=value
```

## Notes

- Runs count toward the daily quota or are billed. Repeated attempts count too.
- The device `ipad5` with version 11.2 is the example of the gcloud reference. Choose a current device from `gcloud firebase test ios models list`.
- The commands were not run.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/firebase/test/ios/run (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/developer-device-platform/device-run/migrate/flag-command-translation (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)
- Source: https://firebase.google.com/docs/test-lab/troubleshooting (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Test Lab overview](../references/test-lab/overview.md)
- [Migrate](../references/test-lab/migrate.md)
