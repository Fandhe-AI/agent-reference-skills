---
source: https://firebase.google.com/docs/test-lab/troubleshooting
---

# Test Lab troubleshooting and FAQ

Slow, inconclusive, or incomplete test runs, and answers for CI pipelines.

## Signature / Usage

Coverage reports are turned on with environment variables. With Android Test Orchestrator, give a directory:

```text
--environment-variables coverage=true,coverageFilePath=/sdcard/Download/
```

Without it, give a file:

```text
--environment-variables coverage=true,coverageFile=/sdcard/Download/coverage.ec
```

Show the details of a device, such as resolution and ABIs:

```bash
gcloud firebase test android models describe MODEL
```

```bash
gcloud firebase test ios models describe MODEL
```

## Options / Props

| Symptom | Cause and action |
| --- | --- |
| Long wait or run time | Low device capacity, traffic, or failures. Choose a device with high capacity; check the [status dashboard](https://status.firebase.google.com/summary) |
| Slower with sharding | More shards than available devices. Use fewer, larger shards |
| Inconclusive result | Canceled run or infrastructure error. Retry, or use another device |
| `Expected x tests, received y` | Timeout, crash, stuck test, custom runner, or too much `logcat` output |
| No screenshots or data | Missing project role, Cloud Audit Logging enabled on the project or organization, or results older than 90 days |
| No video on iOS | Not supported from iOS 18 |
| Robo test stops at the first screen | CAPTCHA, or a UI framework such as Unity |

| gcloud option | Use |
| --- | --- |
| `--num-flaky-test-attempts` | Repeats the whole execution after a failure; repeats are billed |
| `--results-bucket` | Own bucket, to keep results longer than 90 days |
| `--async` | Does not wait for the result |

## Notes

- Waiting for a device counts neither for billing nor for `--timeout`. Set a limit in the CI runner as well. The page also names `--fail-fast` to skip infrastructure retries, but the gcloud beta references for `android run` and `ios run` do not list it; the REST field is `failFast`.
- Infrastructure errors are not charged.
- `coverageFilePath` and `coverageFile` are different keys: a directory in `coverageFilePath` with Android Test Orchestrator, a file path in `coverageFile` without it.
- This page still describes API quotas per 100 seconds; the quota page lists them per minute. See [Overview](./overview.md).
- Test Lab does not work with VPC Service Controls. To recognize its traffic in your backend, compare the source address with the [published IP ranges](https://firebase.google.com/docs/test-lab/android/get-started#ip-blocks).
- iOS has no built-in sharding; the [Flank](https://flank.github.io/flank/) client can shard iOS tests. There is no commitment to support Appium, Flutter, React Native/Jest, or Cucumber. On Android, an Espresso instrumentation test works for frameworks that support Espresso, such as Flutter.
- An Android app can detect Test Lab with the system property `firebase.test.lab`.
- Source: https://firebase.google.com/docs/test-lab/troubleshooting (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Overview](./overview.md)
- [Game Loop tests](./game-loop.md)
