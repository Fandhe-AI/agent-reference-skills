---
source: https://docs.cloud.google.com/service-infrastructure/docs/telemetry-reporting
---

# Telemetry reporting with the Service Control API v2

How a managed service uses the Service Control API v2 `services.report` method to report analytics, auditing, billing, logging and monitoring data in a single call. Alpha: the source states this product or feature is subject to the "Pre-GA Offerings Terms" in the General Service Terms section of the Service Specific Terms; Pre-GA features are available "as is" and might have limited support.

## Signature / Usage

Once the service configuration is deployed to the Service Management API and the service serves clients, call `services.report` after the service receives each request. The data is distributed to the consumer, the producer, or both, depending on the logging and monitoring sections of the `google.api.Service` configuration. The Service Control API generates API metrics from the attributes below and sends them to Cloud Monitoring. See the Service Control getting-started page for `gcurl`.

Adapted (not in the official docs): the request body is valid JSON (`"operation": ` with a colon, missing comma after `"destination"`, trailing comma after the request `time` removed).

```bash
gcurl -d '{
  "service_config_id": "latest",
  "operations": [{
    "origin": {
      "ip": "1.2.3.4"
    },
    "api": {
      "service": "endpointsapis.appspot.com",
      "operation": "google.example.endpointsapis.v1.Workspaces.GetWorkspace",
      "version": "v1",
      "protocol": "https"
    },
    "request": {
      "id": "123e4567-e89b-12d3-a456-426655440000",
      "size": 50,
      "time": "2019-07-31T05:20:00Z"
    },
    "response": {
      "size": 100,
      "code": 200,
      "time": "2019-07-31T05:20:02Z",
      "backend_latency": "0.007s"
    },
    "destination": {
      "region_code": "us-central1"
    },
    "resource": {
      "name": "projects/123/locations/us-central1/workspaces/default"
    }
  }]
}' https://servicecontrol.googleapis.com/v2/services/endpointsapis.appspot.com:report
```

## Options / Props

### Request attributes for API metrics

| Attribute | Description | Example |
|---|---|---|
| `origin.ip` | The IP address of the caller. | "1.2.3.4" |
| `api.service` | The API service name. | "endpointsapis.appspot.com" |
| `api.operation` | The API method name. | "google.example.hello.v1.HelloService.GetHello" |
| `api.version` | The API version string. | "v1" |
| `api.protocol` | The API protocol name. | "https" |
| `request.id` | A unique request id. | "123e4567-e89b-12d3-a456-426655440000" |
| `request.time` | The request timestamp. | "2019-07-31T05:20:00Z" |
| `request.method` | The HTTP method name. | "POST" |
| `request.scheme` | The URL scheme. | "https" |
| `request.host` | The HTTP host header. | "endpointsapis.appspot.com" |
| `request.path` | The URL path. | "/v1/hello" |
| `response.code` | The response status code. | 200 |
| `response.size` | The response size in bytes. | 100 |
| `response.time` | The response timestamp. | "2019-07-31T05:20:02Z" |
| `response.backend_latency` | The backend latency. | "0.007s" |

## Notes

- Corrected from the official docs: the body contained `"operation", "google.example.endpointsapis.v1.Workspaces.GetWorkspace",` (a comma where a colon belongs), no comma between the `"destination": { ... }` and `"resource"` members, and a trailing comma after `"time": "2019-07-31T05:20:00Z",`.
- If the call succeeds, the response is empty; if it fails, the API error contains detailed error information (see the API Design Guide on errors).
- Each access is modeled as a set of API requests, each described by an `AttributeContext` (googleapis `google/rpc/context/attribute_context.proto`).
- For production services use a Google-provided client library, which handles functionality such as authentication.
- Boundary: the generated Service Control REST pages and Cloud Monitoring / Logging products are covered by `gcp-foundation` and `gcp-observability`.
- Source: https://docs.cloud.google.com/service-infrastructure/docs/telemetry-reporting (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [admission-control.md](./admission-control.md)
- [metrics-reporting.md](./metrics-reporting.md)
- [logs-reporting.md](./logs-reporting.md)
- [billing-metrics-reporting.md](./billing-metrics-reporting.md)
