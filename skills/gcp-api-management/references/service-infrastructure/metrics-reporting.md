---
source: https://docs.cloud.google.com/service-infrastructure/docs/reporting-metrics
---

# Reporting monitoring metrics

How a managed service sends monitoring metrics to service producer and service consumer projects through the Service Control API (v1 `services.report`), which batches the metrics and forwards them to Cloud Monitoring for dashboards, charts and alerts.

## Signature / Usage

### Configure monitoring

Before sending data, specify three things in the service configuration (`google.api.Service`): monitored resources (`monitored_resource.proto`; use the same monitored resource for monitoring and logging), metrics (`metric.proto`), and the monitoring configuration (`monitoring.proto`) that maps metrics to monitored resources and to the producer or consumer project each metric is sent to.

Adapted (not in the official docs): the wrapped `description` continuation lines ("the branch.") are indented further than their `description` key so the YAML parses.

```yaml
# The definition of the monitored resource to be used.
monitored_resources:
- type: library.appspot.com/Branch
  description: A library branch.
  display_name: Library Branch
  launch_stage: ALPHA
  labels:
  - key: resource_container
    description: The Google Cloud resource container (ie. project id) for
      the branch.
  - key: location
    description: The Google Cloud region the branch is located.
  - key: branch_id
    description: The ID of the branch.

# The definition of the metrics to be used.
metrics:
- name: library.appspot.com/book/num_overdue
  display_name: Books Overdue
  description: The current number of overdue books.
  launch_stage: ALPHA
  metric_kind: GAUGE
  value_type: INT64
  unit: 1
- name: library.googleapis.com/book/returned_count
  display_name: Books Returned
  description: The count of books that have been returned.
  launch_stage: ALPHA
  metric_kind: DELTA
  value_type: INT64
  unit: 1

# The monitoring configuration.
monitoring:
  producer_destinations:
  - monitored_resource: library.appspot.com/Branch
    metrics:
    - library.googleapis.com/book/returned_count
  consumer_destinations:
  - monitored_resource: library.appspot.com/Branch
    metrics:
    - library.appspot.com/book/num_overdue
```

Push the configuration with the manage-config and rollout steps; this configures the monitored resource and metric definitions in Cloud Monitoring.

### Report metrics

After the configuration push finishes, call `services.report`. The example uses `gcurl` (see the Service Control getting-started page). Send the call to the service whose configuration you pushed: replace `endpointsapis.appspot.com` in the URL and the `library.appspot.com` names in the configuration with your own service name (see the Notes).

Adapted (not in the official docs): valid double-quoted JSON, with `$(date ...)` replacing the backticks inside single-quoted values.

```bash
gcurl -d "{
  \"operations\": [ {
    \"operationId\": \"8356d3c5-f9b5-4274-b4f9-079a3731e6e5\",
    \"operationName\": \"Return books\",
    \"consumerId\": \"projects/library-consumer\",
    \"startTime\": \"$(date +%FT%T%:z)\",
    \"endTime\": \"$(date +%FT%T%:z --date="5 seconds")\",
    \"labels\": {
      \"location\": \"us-east1\",
      \"branch_id\": \"my-test-library-branch\"
    },
    \"metricValueSets\": [ {
      \"metricName\": \"library.googleapis.com/book/returned_count\",
      \"metricValues\": [ { \"int64Value\": \"23\" } ]
    } ]
  } ]
}" https://servicecontrol.googleapis.com/v1/services/endpointsapis.appspot.com:report
```

## Options / Props

### Service configuration sections used

| Section | Purpose |
|---|---|
| `monitored_resources` | Cloud entity that produces monitoring data (type, labels, launch stage) |
| `metrics` | Metric definitions (`metric_kind`, `value_type`, `unit`) |
| `monitoring.producer_destinations` | Metrics sent to the service producer project |
| `monitoring.consumer_destinations` | Metrics sent to the service consumer project |

## Notes

- Corrected from the official docs: in the YAML the `description` value was wrapped onto a line (`the branch.`) at the same indentation as the `description` key, which parses as a new key; the call used single-quoted JSON keys and values and backtick command substitutions inside a double-quoted string, which is not valid JSON.
- This guide is for metrics defined by managed services; Monitoring custom metrics cannot be reported through the Service Control API (use the Cloud Monitoring custom metrics guide).
- Unlike Cloud Monitoring alone, the Service Control API also lets you generate monitoring data intended for your users so they can understand and diagnose their use of your managed service.
- `date +%FT%T%:z --date="5 seconds"` uses GNU `date` syntax.
- Source inconsistency: the configuration defines `library.appspot.com/Branch` and `library.appspot.com/book/num_overdue` next to `library.googleapis.com/book/returned_count`, and the `services.report` call goes to `services/endpointsapis.appspot.com`; the billing-metrics page (https://docs.cloud.google.com/service-infrastructure/docs/reporting-billing-metrics, see [billing-metrics-reporting.md](./billing-metrics-reporting.md)) uses `library.appspot.com` for the resource, the metric and `services/library.appspot.com:report`. Not verified: whether the Service Control API accepts the mixed names.
- File name: `metrics-reporting.md` corresponds to the twin `reporting-metrics`.
- Boundary: Cloud Monitoring itself is covered by `gcp-observability`; the generated Service Control pages are covered by `gcp-foundation`.
- Source: https://docs.cloud.google.com/service-infrastructure/docs/reporting-metrics (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [logs-reporting.md](./logs-reporting.md)
- [billing-metrics-reporting.md](./billing-metrics-reporting.md)
- [telemetry-reporting.md](./telemetry-reporting.md)
- [manage-config.md](./manage-config.md)
- [rollout.md](./rollout.md)
