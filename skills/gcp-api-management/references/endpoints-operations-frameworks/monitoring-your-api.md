---
source: https://docs.cloud.google.com/endpoints/docs/openapi/monitoring-your-api
---

# Monitoring your Cloud Endpoints API

Cloud Endpoints automatically maintains logs and metrics for the APIs you own. Endpoints logs request and response information and tracks three of the four golden signals of monitoring: latency, traffic, and errors. The Endpoints Services page in the Google Cloud console shows graphs and a per-method table; metrics are also available in Cloud Monitoring for alerting.

## Signature / Usage

### Log entry structure

Log entries for your API appear in the Logs Explorer under **Produced API, `SERVICE_NAME`**. A log entry is a structured JSON message of this shape (field meanings are in the Endpoints logs reference page):

```text
{
  insertId: "..."
  jsonPayload: {...}
  resource: {
    type: "api"
    labels: {...}
  }
  timestamp: "2017-05-08T15:00:02.804424422Z"
  severity: "INFO"
  logName: "..."
}
```

### Alerting policy settings (Beta)

Create an alerting policy in Cloud Monitoring with **Condition Type** `Metric Threshold` and **Resource Type** `Produced API`:

| Signal | Metric | Extra setting |
|---|---|---|
| Latency | `Request latencies` | none |
| Traffic | `Request count` | none |
| Errors | `Request count` | response-code-class `5xx` |

## Options / Props

| Console area | What it provides |
|---|---|
| Overview graphs | Metric graphs; **Select graphs** drop-down chooses metrics; time-span picker changes the range and point granularity |
| Methods table | Per-method metrics; **Select columns** drop-down chooses columns; the time-span picker applies to both graphs and table |
| Logs | **View logs** (per method) and **View all logs** open the Logs Explorer |
| Filter by Project Number | Alpha: filters metrics to one consumer project |

## Notes

- You must deploy your API and send requests to it before logs and metrics exist.
- Filtering for a specific consumer project is marked **Alpha** in the source ("subject to the \"Pre-GA Offerings Terms\"... Pre-GA features are available \"as is\" and might have limited support."). It requires consumers to send an API key created in the consumer's own Google Cloud project, because Endpoints uses the key to identify the calling project. Enter the consumer's project number in **Filter by Project Number** on the **Overview** page and click **Filter**.
- Alerting is marked **Beta** in the source (same Pre-GA terms). Saturation is the only golden signal you cannot alert on using Endpoints metrics; use other Cloud Monitoring metrics.
- If your API hasn't logged a 5xx response yet, the alerting policy form doesn't offer it as a response-code-class. All Endpoints logs are under the **Resource Type** `Produced API`.
- You can query Endpoints logs in the Logs Explorer (for example, requests with latency greater than 300 milliseconds) and route them with sinks to BigQuery, Cloud Storage or Pub/Sub. Distance line: Cloud Logging and Cloud Monitoring are covered by the `gcp-observability` skill.
- The source also shows the Console steps for the graphs, table and filter.
- Snippet taken from https://docs.cloud.google.com/endpoints/docs/openapi/ref-endpoints-logs
- Source: https://docs.cloud.google.com/endpoints/docs/openapi/monitoring-your-api (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [ref-endpoints-logs.md](./ref-endpoints-logs.md)
- [tracing.md](./tracing.md)
- [troubleshoot.md](./troubleshoot.md)
