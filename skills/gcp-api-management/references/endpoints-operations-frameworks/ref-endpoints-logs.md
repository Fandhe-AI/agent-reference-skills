---
source: https://docs.cloud.google.com/endpoints/docs/openapi/ref-endpoints-logs
---

# Endpoints logs reference

When users make requests to your API, the Extensible Service Proxy (ESP) uses Cloud Logging to log information about the requests and responses. This page lists the fields of the `jsonPayload` object of each log entry.

## Signature / Usage

To find the logs, open the Logs Explorer in the Google Cloud console and select **Produced API, `SERVICE_NAME`**, where `SERVICE_NAME` is the name of the Endpoints service. Click a log to see a structured JSON message such as:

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

## Options / Props

`jsonPayload` contains all the information reported by ESP:

| Field | Description |
|---|---|
| `url` | URL path of the request. |
| `producer_project_id` | Google Cloud project ID that owns the API. |
| `api_name` | Name of the API invoked. |
| `api_version` | Version of the named API invoked. |
| `api_method` | Method of the named API invoked. |
| `api_key` | API key used by the calling consumer, if present. |
| `http_method` | HTTP method of the request such as `GET` and `POST`. |
| `request_size_in_bytes` | Size of request body in bytes. |
| `http_response_code` | HTTP status code of the response such as `200`, `404`, and `500`. |
| `response_size_in_bytes` | Size of the response body in bytes. |
| `request_latency_in_ms` | Time it took to respond to the request in milliseconds, including the time taken by ESP and its backend. Not present for streaming methods. |
| `timestamp` | Timestamp for when the request came in. |
| `location` | Google Cloud zone that serviced the request. |
| `log_message` | Short message about the called method and its status if it is rejected. No API information fields are logged for rejected calls. |
| `error_cause` | Error message if the response was an error. |
| `labels` | The `labels` section contains information that identifies that source of the log, such as the Google Cloud project ID, the Endpoints service name, the API version number, and the method name. |

## Notes

- You can select **Produced API** from the resource menu only if a recent log message contains the **API** resource type.
- The `api_key` field records the consumer's API key when one is sent; treat exported logs accordingly.
- Distance line: Logs Explorer and log sinks are covered by the `gcp-observability` skill.
- Source: https://docs.cloud.google.com/endpoints/docs/openapi/ref-endpoints-logs (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [monitoring-your-api.md](./monitoring-your-api.md)
- [tracing.md](./tracing.md)
- [troubleshoot-response-errors.md](./troubleshoot-response-errors.md)
