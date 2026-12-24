---
source: https://firebase.google.com/docs/test-lab/migrate
---

# Migrate to the Developer Device Platform

Replace `gcloud firebase test` with `gcloud beta device-run` before Test Lab shuts down on September 30, 2027.

## Signature / Usage

Instrumentation test in Test Lab. Snippet taken from https://docs.cloud.google.com/developer-device-platform/device-run/migrate/flag-command-translation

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

The same test on the new platform. Snippet taken from https://docs.cloud.google.com/developer-device-platform/device-run/migrate/flag-command-translation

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

Inspect the results. Snippet taken from https://docs.cloud.google.com/developer-device-platform/device-run/migrate/flag-command-translation

```bash
# 1. List active and completed test sessions
gcloud beta device-run sessions list

# 2. Get a summary and direct Cloud Storage bucket link of a session's results
gcloud beta device-run sessions describe session-number

# 3. Get detailed metadata and print full results
gcloud beta device-run sessions describe session-number --full

# 4. Cancel a running session (replaces console cancellation)
gcloud beta device-run sessions cancel session-number
```

## Options / Props

| Test Lab | Developer Device Platform |
| --- | --- |
| `--app`, `--additional-apks` | `--target-app`, `--pre-target-apps` / `--post-target-apps` |
| `--device model=M,version=V` | `--device=M-V` |
| `--num-flaky-test-attempts R` | `--flaky-test-attempts A`, with A = R + 1 |
| `--client-details` | `--labels` |
| `--results-bucket` | `--bucket-name` |
| `--results-dir` | Not supported; paths are managed automatically |
| `--directories-to-pull` | `--paths-to-pull` |
| `--other-files DEST=SOURCE` | `--other-files-to-push SOURCE=DEST` (reversed) |
| `--num-uniform-shards N` | `--sharding-option=uniform --uniform-sharding-count=N` |

| Date | Event |
| --- | --- |
| April 30, 2027 | Last day of prices that match Test Lab |
| September 30, 2027 | Test Lab console and API shut down |

## Notes

- The new platform is a preview (Pre-GA terms) and requires billing. There is no usage without billing as in Test Lab.
- The preview supports Android instrumentation tests and iOS XCTest. Robo and Game Loop tests are not named.
- The official pages disagree on a graphical results page: the translation guide says that there is none and points to the CLI and the REST API, but the [migration FAQ](https://firebase.google.com/docs/test-lab/migrate-faq) says that results are shown in the Google Cloud console.
- Android Device Streaming is not deprecated.
- Enable the APIs with `gcloud services enable devicestreaming.googleapis.com testing.googleapis.com`.
- The commands were not run. The full mapping, including Flank and iOS, is in the [translation guide](https://docs.cloud.google.com/developer-device-platform/device-run/migrate/flag-command-translation).
- Source: https://firebase.google.com/docs/test-lab/migrate (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)
- Source: https://firebase.google.com/docs/test-lab/migrate-faq (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/developer-device-platform/device-run/migrate (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/developer-device-platform/device-run/migrate/flag-command-translation (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Overview](./overview.md)
