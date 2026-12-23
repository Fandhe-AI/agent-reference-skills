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

Then [label the metric](https://cloud.google.com/logging/docs/logs-based-metrics/labels#create-label) using the field `jsonPayload.verifications.app`.

Adapted (not in the official docs): the official page names `jsonPayload.verifications.appCheck` here, which the log entry does not contain (see Notes).

## Options / Props

| Name | Description |
| --- | --- |
| `jsonPayload.verifications.app` | App Check verification result in the log entry: `VALID`, `INVALID`, or `MISSING` |
| `labels.firebase-log-type` | `callable-request-verification` for these entries |
| `resource.labels.function_name` / `resource.labels.region` | 1st gen only: replace with your function name and region. For 2nd gen, use `resource.labels.service_name` / `resource.labels.location` (see Notes) |

## Notes

- Source: https://firebase.google.com/docs/app-check/monitor-functions-metrics (retrieved 2026-12-23)
- The filter above is the official one and matches only 1st gen function logs. 2nd gen functions run as Cloud Run services: replace `resource.type="cloud_function"` with `resource.type="cloud_run_revision"`, `resource.labels.function_name` with `resource.labels.service_name` (the name of the function's Cloud Run service), and `resource.labels.region` with `resource.labels.location`. Otherwise the metric counts nothing for a 2nd gen function, which does not mean there are no unverified requests. Resource types and labels: https://docs.cloud.google.com/run/docs/logging and https://docs.cloud.google.com/monitoring/api/resources (retrieved 2026-12-23).
- The official page is inconsistent: the log example has `verifications.app`, but the labeling instruction names `jsonPayload.verifications.appCheck`. `firebase-functions` 7.4.1 writes `verifications.app` (and `verifications.auth`) in `lib/common/providers/https.js`, so this page names `jsonPayload.verifications.app` instead.
- The `severity` and `message` values in the log example are the official ones. `firebase-functions` 7.4.1 logs a successful verification with `logger.debug("Callable request verification passed", ...)` (`lib/common/providers/https.js`), so a filter on that `severity` or `message` does not match; filter on the `firebase-log-type` label as above.
- When you understand the impact, [enable enforcement](./cloud-functions.md).

## Related

- [Enforce App Check in Cloud Functions](./cloud-functions.md)
- [App Check overview](./overview.md)
