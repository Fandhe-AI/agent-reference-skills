---
source: https://docs.cloud.google.com/service-infrastructure/docs/reporting-billing-metrics
---

# Reporting billing metrics

How a managed service sends billing usage data through the Service Control API (`services.report`) so that Cloud Billing can charge service consumers. The Service Control API batches, aggregates and forwards the metrics to Cloud Billing, which generates bills from a predefined price model.

## Signature / Usage

### Configure billing

For example, define a metric `library.appspot.com/books/borrowed` to measure books borrowed by a customer, with a stock keeping unit (SKU) and price. Before sending billing data, specify three things in the service configuration (`google.api.Service`): monitored resources, metrics, and the billing configuration (`billing.proto`).

```yaml
# library
monitored_resources:
 - type: library.appspot.com/branch
   labels:
   - key: cloud.googleapis.com/location
     description: The cloud location.
   - key: library.appspot.com/city
     description: The city where the library branch is located in.

# The metrics to be used.
metrics:
- name: library.appspot.com/books/borrowed
  metric_kind: DELTA
  value_type: INT64
  unit: '1'

# The billing configuration.
billing:
  consumer_destinations:
  - monitored_resource: library.appspot.com/branch
    metrics:
    - library.appspot.com/books/borrowed
```

### Report billing metrics

After the service configuration is pushed with the Service Management API, a client calls `services.report` to report values on the metric. The example uses `gcurl` (see the Service Control getting-started page).

Adapted (not in the official docs): valid double-quoted JSON, with `$(date ...)` replacing the backticks inside single-quoted values and the trailing comma after the `'library.appspot.com/city'` label removed. The `$ ` shell prompt is also removed from the command lines so the block can be pasted into a shell as is.

```bash
gcurl -d "{
  \"operations\": [ {
    \"operationId\": \"8356d3c5-f9b5-4274-b4f9-079a3731e6e5\",
    \"consumerId\": \"project:library-consumer\",
    \"startTime\": \"$(date +%FT%T%:z)\",
    \"endTime\": \"$(date +%FT%T%:z)\",
    \"labels\": {
      \"cloud.googleapis.com/location\": \"us-west1\",
      \"library.appspot.com/city\": \"Kirkland\"
    },
    \"metricValueSets\": [ {
      \"metricName\": \"library.appspot.com/books/borrowed\",
      \"metricValues\": [ { \"int64Value\": \"10\" } ]
    } ]
  } ]
}" https://servicecontrol.googleapis.com/v1/services/library.appspot.com:report
```

## Options / Props

### Billing configuration requirements

| Item | Requirement |
|---|---|
| Monitored resources | At least one label key `cloud.googleapis.com/location` to indicate the location of the billing usage |
| Metrics | Only DELTA metrics with INT64 values are supported for billing |
| Billing configuration | Lists the metrics sent to Cloud Billing (`billing.consumer_destinations`) |

## Notes

- Corrected from the official docs: the call used single-quoted JSON keys and values, backtick command substitutions inside a double-quoted string, and a trailing comma after the last label, which is not valid JSON.
- If there is no predefined price model, Cloud Billing simply disregards the billing metrics. To define the price model, contact your Google Cloud partner account manager.
- `consumerId` is written `project:library-consumer` here and `projects/library-consumer` in the metrics and logs pages, as in the source.
- Boundary: the generated Service Control REST / IAM pages are covered by `gcp-foundation`; Cloud Billing product documentation is outside this skill.
- File name: `billing-metrics-reporting.md` corresponds to the twin `reporting-billing-metrics`.
- `date +%FT%T%:z` uses GNU `date` syntax (`%:z`); the macOS `date` prints a literal `:z` instead of the UTC offset, so the timestamp is invalid there; use GNU `date` (for example `gdate`).
- Source: https://docs.cloud.google.com/service-infrastructure/docs/reporting-billing-metrics (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: the source writes the shell commands with a leading `$ ` prompt; the prompt is removed so each block can be copied and run as is (no output lines are mixed into these blocks).

## Related

- [metrics-reporting.md](./metrics-reporting.md)
- [logs-reporting.md](./logs-reporting.md)
- [telemetry-reporting.md](./telemetry-reporting.md)
