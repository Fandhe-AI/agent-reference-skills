---
source: https://docs.cloud.google.com/api-gateway/docs/monitoring
---

# Monitoring your API Gateway API

API Gateway automatically maintains logs and metrics for your APIs. When you create an API, API Gateway creates a corresponding managed service. API Gateway logs information about requests and responses and tracks three of the four golden signals of monitoring: latency, traffic, and errors.

## Signature / Usage

### Find the managed service name

The name of your service is the value of the `managedService` field in the output.

```bash
gcloud api-gateway apis describe API_ID
```

## Options / Props

### Metric to chart in Metrics explorer

| Item | Value |
|---|---|
| Filter field entry | **API Gateway \> Proxy \> Request Count** |
| Scope of the query | All gateways in the current project |

### Group-by labels

| Label | Description |
|---|---|
| `location` | The region in which the Gateway is running. |
| `gateway_id` | The ID of the Gateway. |
| `response_code_class` | HTTP response code class (1xx, 2xx, 3xx, 4xx, 5xx). |
| `api_config` | The name of API Config resource hosted by the Gateway. |

## Notes

- To locate API Gateway logs in Logs Explorer: click **All resources**, select **API Gateway, `LOCATION`** and **`GATEWAY_ID`** (the region and name of your gateway), then click **Apply**. [platform-logging.md](./platform-logging.md) has the log queries.
- To generate logs and metrics, deploy an API to a gateway and send requests to it.
- The API **Overview** page (Console: API Gateway > APIs) shows graphs (choose graphs with **Select graphs**, adjust the time span) and a table of metrics for individual methods (filter table, column display options; add an `OR` between filter queries to search for multiple terms). Per-method logs open with **View logs**; all logs open with **View all logs**.
- To filter metrics for a specific consumer project, get the project number of the API consumer's project (ask someone with access if you don't have permission) and enter it in the **Filter by Project Number** field on the Overview page, then click **Filter**.
- You can configure and manage log sinks to stream logs to BigQuery, save raw logs to Cloud Storage, or send them to Pub/Sub topics. A Logs Explorer query can, for example, return all requests with a latency greater than 300 milliseconds.
- The source also shows the Console steps for the Overview page, Metrics explorer and Logs Explorer; they are summarized above and the click-paths are omitted. See also the Tracing your API page linked from the source.
- This source page has only one code block (`gcloud api-gateway apis describe API_ID`).
- Distance line: Cloud Logging and Cloud Monitoring in general (Metrics explorer, sinks) are covered by `gcp-observability`; the `managedService` field belongs to the managed service documented under Service Infrastructure (`gcp-foundation`).
- Source: https://docs.cloud.google.com/api-gateway/docs/monitoring (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [platform-logging.md](./platform-logging.md)
- [troubleshoot.md](./troubleshoot.md)
