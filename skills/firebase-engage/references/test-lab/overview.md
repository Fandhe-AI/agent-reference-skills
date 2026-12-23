---
source: https://firebase.google.com/docs/test-lab
---

# Test Lab overview

Run Android and iOS tests on devices in a Google data center. Test Lab is deprecated and shuts down on September 30, 2027.

## Signature / Usage

Run an Android test and attach details that a function can read later.

Adapted (not in the official docs): the value of `--client-details` is quoted, because the shell treats the `<` of the placeholder as a redirection. Snippet taken from https://firebase.google.com/docs/test-lab/extend-with-functions

```bash
gcloud beta firebase test android run \
    --app=path/to/app.apk \
    --client-details "testType=pr,link=<path/to/pull-request>"
```

## Options / Props

| Test | Android | iOS |
| --- | --- | --- |
| Instrumentation or XCTest | Yes | Yes |
| Robo test, without test code | Yes | Yes (beta) |
| [Game Loop](./game-loop.md) | Yes | Yes (beta) |

| Quota | Spark | Blaze |
| --- | --- | --- |
| Virtual devices | 10 test runs per day | 60 minutes per day, then $1 per device hour |
| Physical devices | 5 test runs per day | 30 minutes per day, then $5 per device hour |
| Android Device Streaming | 30 minutes per month | 30 minutes per month, then $0.15 per minute |
| Cloud Testing API | 10,000,000 calls per day, 120,000 per minute | Same |
| Cloud Tool Results API | 200,000 calls per day, 2,400 per minute | Same |

## Notes

- Plan the move to the Developer Device Platform now; see [Migrate](./migrate.md).
- Billing counts test time per device and rounds up to full minutes. Installation and result collection are free.
- Quotas apply to the whole project. Budget alerts do not cap the costs.
- Do not use Test Lab for load tests of your backend.
- Tests can be started from the Firebase console, Android Studio, the gcloud CLI, and CI systems. The page names a Robo test only for Android; the FAQ and the gcloud reference also list it for iOS.
- Prices and quotas are those of the retrieval date.
- Source: https://firebase.google.com/docs/test-lab (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)
- Source: https://firebase.google.com/docs/test-lab/usage-quotas-pricing (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Migrate](./migrate.md)
- [Extend with Cloud Functions](./extend-with-functions.md)
- [Troubleshooting](./troubleshooting.md)
