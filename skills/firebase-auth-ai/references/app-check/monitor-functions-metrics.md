---
source: https://firebase.google.com/docs/app-check/monitor-functions-metrics
---

# Monitor App Check metrics for Cloud Functions

Before enabling App Check enforcement, check from your functions' logs that doing so won't disrupt existing legitimate users.

## Signature / Usage

Every invocation of a callable function emits a structured log entry like this:

```json
{
  "severity": "INFO",    // INFO, WARNING, or ERROR
  "logging.googleapis.com/labels": {"firebase-log-type": "callable-request-verification"},
  "jsonPayload": {
    "message": "Callable header verifications passed.",
    "verifications": {
      // ...
      "app": "MISSING",  // VALID, INVALID, or MISSING
    }
  }
}
```

Create a [logs-based counter metric](https://cloud.google.com/logging/docs/logs-based-metrics/counter-metrics) in the Google Cloud console with the following filter:

```text
resource.type="cloud_function"
resource.labels.function_name="YOUR_CLOUD_FUNCTION"
resource.labels.region="us-central1"
labels.firebase-log-type="callable-request-verification"
```

Then [label the metric](https://cloud.google.com/logging/docs/logs-based-metrics/labels#create-label) using the field `jsonPayload.verifications.appCheck`.

## Options / Props

| Name | Description |
| --- | --- |
| `jsonPayload.verifications.app` | App Check verification result in the log entry: `VALID`, `INVALID`, or `MISSING` |
| `labels.firebase-log-type` | `callable-request-verification` for these entries |
| `resource.labels.function_name` / `resource.labels.region` | Replace with your function name and region |

## Notes

- Source: https://firebase.google.com/docs/app-check/monitor-functions-metrics (retrieved 2026-12-23)
- The official page is inconsistent: the log example has `verifications.app`, but the labeling instruction names `jsonPayload.verifications.appCheck`. `firebase-functions` 7.4.1 writes `verifications.app` (and `verifications.auth`) in `lib/common/providers/https.js`, so label the metric with `jsonPayload.verifications.app`.
- When you understand the impact, [enable enforcement](./cloud-functions.md).

## Related

- [Enforce App Check in Cloud Functions](./cloud-functions.md)
- [App Check overview](./overview.md)
