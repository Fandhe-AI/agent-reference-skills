---
source: https://docs.cloud.google.com/service-infrastructure/docs/reporting-logs
---

# Reporting logs

How a managed service sends structured or unstructured log data to service producer and service consumer projects through the Service Control API (v1 `services.report`), which batches the data and forwards it to Cloud Logging. Producers and users can view the logs in the Google Cloud console and Google API Console, or through the Cloud Logging API.

## Signature / Usage

### Configure logs

Before sending logs, specify three things in the service configuration (`google.api.Service`): log names (one or more distinct logs, each with a unique name), monitored resources (`monitored_resource.proto`; use the same monitored resource for monitoring and logging), and the log configuration (`logging.proto`) that associates a monitored resource with each log stream and sets the producer or consumer project each log is sent to. In the example the log `activity_log` is sent to the service consumer.

Adapted (not in the official docs): the wrapped `description` continuation line ("the branch.") is indented further than its `description` key so the YAML parses.

```yaml
# The definition of the monitored resource to be used.
monitored_resources:
- type: library.appspot.com/Branch
  description: A library branch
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

# The log name to be used.
logs:
- name: activity_log

# The logging configuration.
logging:
  consumer_destinations:
  - monitored_resource: library.appspot.com/Branch
    logs:
    - activity_log
```

Push the configuration with the manage-config and rollout steps; this configures the monitored resource in Cloud Logging.

### Report log entries

After the configuration push finishes, call `services.report`. The example uses `gcurl` (see the Service Control getting-started page). Send the call to the service whose configuration you pushed: replace `endpointsapis.appspot.com` in the URL and the `library.appspot.com` names in the configuration with your own service name (see the Notes).

Adapted (not in the official docs): valid double-quoted JSON, with `$(date ...)` replacing the backticks inside single-quoted values.

```bash
gcurl -d "{
  \"operations\": [ {
    \"operationId\": \"e8bf36ef-f9b5-4274-b4f9-079a3731e6e5\",
    \"operationName\": \"New book arrived\",
    \"consumerId\": \"projects/library-consumer\",
    \"startTime\": \"$(date +%FT%T%:z)\",
    \"endTime\": \"$(date +%FT%T%:z)\",
    \"labels\": {
      \"location\": \"us-east1\",
      \"branch_id\": \"my-test-library-branch\"
    },
    \"logEntries\": [ {
      \"severity\": \"INFO\",
      \"textPayload\": \"new book arrived\",
      \"name\": \"activity_log\"
    } ]
  } ]
}" https://servicecontrol.googleapis.com/v1/services/endpointsapis.appspot.com:report
```

## Options / Props

### Service configuration sections used

| Section | Purpose |
|---|---|
| `monitored_resources` | Cloud entity that produces logging data |
| `logs` | Log names |
| `logging.consumer_destinations` | Logs sent to the service consumer project |
| `logging.producer_destinations` | Logs sent to the service producer project (the log configuration can name the producer or the consumer project; the source's example uses the consumer) |

## Notes

- Corrected from the official docs: in the YAML the `description` value was wrapped onto a line (`the branch.`) at the same indentation as the `description` key, which parses as a new key; the call used single-quoted JSON keys and values and backtick command substitutions inside a double-quoted string, which is not valid JSON.
- Unlike Cloud Logging alone, the Service Control API also lets you generate logs intended for your users so they can understand and diagnose their use of your managed service.
- Source inconsistency: the configuration defines the monitored resource `library.appspot.com/Branch`, while the `services.report` call goes to `services/endpointsapis.appspot.com`; the billing-metrics page (https://docs.cloud.google.com/service-infrastructure/docs/reporting-billing-metrics, see [billing-metrics-reporting.md](./billing-metrics-reporting.md)) uses `library.appspot.com` for the resource and `services/library.appspot.com:report`. Not verified: whether the Service Control API accepts the mixed names.
- File name: `logs-reporting.md` corresponds to the twin `reporting-logs`.
- Boundary: Cloud Logging itself is covered by `gcp-observability`; the generated Service Control pages are covered by `gcp-foundation`.
- `date +%FT%T%:z` uses GNU `date` syntax (`%:z`); the macOS `date` prints a literal `:z` instead of the UTC offset, so the timestamp is invalid there; use GNU `date` (for example `gdate`).
- Source: https://docs.cloud.google.com/service-infrastructure/docs/reporting-logs (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [metrics-reporting.md](./metrics-reporting.md)
- [billing-metrics-reporting.md](./billing-metrics-reporting.md)
- [telemetry-reporting.md](./telemetry-reporting.md)
