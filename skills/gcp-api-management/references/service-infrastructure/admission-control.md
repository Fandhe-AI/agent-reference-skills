---
source: https://docs.cloud.google.com/service-infrastructure/docs/admission-control
---

# Admission control with the Service Control API v2

How a managed service uses the Service Control API v2 `services.check` method to perform admission control on each request: status checking, authentication, authorization and auditing in one call. Intended for service producers who want to deeply integrate their services with Google Cloud.

## Signature / Usage

Once your service configuration is deployed to the Service Management API and the service is ready to serve clients, call `services.check` whenever your service receives a request. To experiment, use `gcurl` (set up in the Service Control getting-started page). The response indicates whether admission control passed: if it passes, the response is empty; if it fails, `status` contains error information that the service should return to the client (translating it to its own format if needed) and can use for logging and monitoring.

Adapted (not in the official docs): a missing comma after the `"host"` line is added so the request body is valid JSON, and the `request` object is moved under `attributes`, because the Discovery document's `CheckRequest` has no `request` field (its fields are `attributes`, `flags`, `resources` and `serviceConfigId`) while `AttributeContext` has `request`.

```bash
gcurl -d '{
  "service_config_id": "latest",
  "attributes": {
    "origin": {
      "ip": "1.2.3.4"
    },
    "api": {
      "service": "endpointsapis.appspot.com",
      "operation": "google.example.hello.v1.HelloService.GetHello",
      "version": "v1",
      "protocol": "https"
    },
    "request": {
      "id": "123e4567-e89b-12d3-a456-426655440000",
      "time": "2019-07-31T05:20:00Z",
      "scheme": "https",
      "host": "endpointsapis.appspot.com",
      "headers": {
        "authorization": "Bearer xxx",
        "user-agent": "curl/1.0"
      }
    }
  },
  "resources": [
  ]
}' https://servicecontrol.googleapis.com/v2/services/endpointsapis.appspot.com:check
```

Response when admission control passes:

```text
{
}
```

## Options / Props

### What `services.check` covers

| Area | Items |
|---|---|
| Status checking | Abuse status, billing status, consumer status, service status, service enablement |
| Authentication | Google OAuth access token; Google service account signed JWT |
| Authorization | Identity and Access Management (IAM) |
| Auditing | Cloud Audit Logs (associated with service `externalaudit.googleapis.com`) |

### Request attributes

| Attribute | Description | Example |
|---|---|---|
| `origin.ip` | The IP address of the caller. | "1.2.3.4" |
| `api.service` | The API service name. | "endpointsapis.appspot.com" |
| `api.operation` | The API method name. | "google.example.hello.v1.HelloService.GetHello" |
| `api.version` | The API version string. | "v1" |
| `api.protocol` | The API protocol name. | "https" |
| `request.id` | A unique request id. | "123e4567-e89b-12d3-a456-426655440000" |
| `request.time` | The time of the request. | "2019-07-31T05:20:00Z" |
| `request.method` | The HTTP method name. | "POST" |
| `request.scheme` | The URL scheme. | "https" |
| `request.host` | The HTTP host header. | "endpointsapis.appspot.com" |
| `request.path` | The URL path. | "/v1/hello" |
| `request.headers` | The HTTP request headers. The required headers are "authorization", "user-agent", "origin", "referer". | |
| `resource.name` | The target resource name. | "projects/123/topics/news-feed" |

### Resource attributes (for access control)

| Attribute | Description | Example |
|---|---|---|
| `name` | The resource name. | "projects/123/locations/global/instances/instance-1" |
| `type` | The resource type. The format is "\{service\}/\{Kind\}". | "endpointsapis.appspot.com/Instance" |
| `permission` | The resource permission. The format is "\{service\}/\{kinds\}.\{verb\}". | "endpointsapis.appspot.com/instances.get" |

## Notes

- Corrected from the official docs: the request body had `"host": "endpointsapis.appspot.com"` followed directly by `"headers": {` with no comma, which is not valid JSON; the `"request": {` object was a top-level sibling of `"attributes"` (closed with `},` after the `api` block). In the Discovery document for Service Control API v2, `CheckRequest` has only `attributes`, `flags`, `resources` and `serviceConfigId`, and `AttributeContext.request` "Represents a network request, such as an HTTP request."
- When a service calls the Service Control API, the producer is also a consumer of it, so `services.check` also performs admission control on the call to the Service Control API. The Service Control API must be enabled on the producer project and the caller needs the permissions described on the Service Control access-control page.
- If a request is not a real API request (for example a data import job or SQL query), the service models the access as a set of virtual API requests and performs admission control on each. Resource attributes are only needed for access control; skip them if the service needs none. `services.check` can check multiple permissions on a single resource in one call.
- The complete attribute specification is `AttributeContext` in googleapis.
- For production, use a Google-provided client library to call the Service Control API; it handles functionality such as authentication.
- The `Authorization: Bearer xxx` value in the example is a placeholder, not a credential.
- Boundary: the generated Service Control REST pages are covered by `gcp-foundation`.
- Source: https://docs.cloud.google.com/service-infrastructure/docs/admission-control (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [telemetry-reporting.md](./telemetry-reporting.md)
- [checking-status.md](./checking-status.md)
- [service-control-access-control.md](./service-control-access-control.md)
