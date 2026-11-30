---
source: https://docs.cloud.google.com/service-infrastructure/docs/rate-limiting
---

# Rate limiting for managed services

How a managed service uses quota metrics, quota limits and the Service Control API `services.allocateQuota` method to distribute its capacity fairly among service consumers. Beta: the source states this product or feature is subject to the "Pre-GA Offerings Terms" in the General Service Terms section of the Service Specific Terms; Pre-GA features are available "as is" and might have limited support.

## Signature / Usage

Configure `quota metrics` and `quota limits` in the service configuration of the service producer project. To enforce, each server that belongs to the managed service calls `services.allocateQuota` regularly; if the usage is above the limit, reject the incoming request with a `429` error. Servers should use batching, caching and predictive logic; in general one server should call `services.allocateQuota` only once per second for the same (service, consumer, metric) tuple.

The important request parameters are the service name, the consumer id, the metric name and the metric value. A service consumer can be specified using a project id, a project number, or an API key. The example uses `gcurl` (see the Service Control getting-started page):

```bash
gcurl -d '{
  "allocateOperation": {
    "operationId": "123e4567-e89b-12d3-a456-426655440000",
    "methodName": "google.example.hello.v1.HelloService.GetHello",
    "consumerId": "project:endpointsapis-consumer",
    "quotaMetrics": [{
      "metricName": "endpointsapis.appspot.com/requests",
      "metricValues": [{
        "int64Value": 1
      }]
    }],
    "quotaMode": "NORMAL"
  }
}' https://servicecontrol.googleapis.com/v1/services/endpointsapis.appspot.com:allocateQuota
```

Response shown in the source:

```text
{
  "operationId": "123e4567-e89b-12d3-a456-426655440000",
  "quotaMetrics": [
    {
      "metricName": "serviceruntime.googleapis.com/api/consumer/quota_used_count",
      "metricValues": [
        {
          "labels": {
            "/quota_name": "endpointsapis.appspot.com/requests"
          },
          "int64Value": "1"
        }
      ]
    }
  ],
  "serviceConfigId": "2017-09-10r0"
}
```

## Options / Props

### Effective rate limit

The actual limit for a (service, consumer) pair is controlled by three settings: the default limit specified for the managed service, the service producer override, and the service consumer override.

| Overrides present | Effective rate limit |
|---|---|
| None | The default limit |
| Service producer override only | The service producer override |
| Service consumer override only | minimum(service consumer override, default limit) |
| Both | minimum(service consumer override, service producer override) |

### Handling the `services.allocateQuota` response

| Response | Server behavior |
|---|---|
| HTTP `200` with a `RESOURCE_EXHAUSTED` `QuotaError` | Reject the request with a `429` error |
| HTTP `200` without any quota error | Continue serving the request |
| Any other quota error | Reject the request with a `409` error |
| Other HTTP response codes / unexpected errors | Likely a programming bug: log the error and keep serving requests while you debug |
| `500`, `503`, `504` | Ignore without any retry (fail open) |

## Notes

- Currently supported rate limiting is the number of requests per minute per service consumer, where the consumer is a Google Cloud project identified by an API key, a project id, or a project number. A "request" is opaque: a service can treat an HTTP request or a byte of payload as a request.
- A quota metric is a metric used for quota and rate limiting; when its value hits the predefined quota limit the service should reject the activity with a `429` error. The only supported quota limit type is per minute per consumer, specifically `1/min/{project}`.
- Fail open: the rate limiting feature protects the service from overload, so the service should accept all incoming requests if rate limiting is unavailable. To prevent a hard dependency, the Service Control API issues a limited amount of error injection on a regular basis.
- Be careful about what error information you include in the error message returned to clients, because of security risks.
- Boundary: consumer quota overrides through the Service Consumer Management API are on the manage-consumer-quota page; Service Usage consumer quota and the generated Service Control pages are covered by `gcp-foundation`.
- Source: https://docs.cloud.google.com/service-infrastructure/docs/rate-limiting (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [manage-consumer-quota.md](./manage-consumer-quota.md)
- [admission-control.md](./admission-control.md)
- [service-control-getting-started.md](./service-control-getting-started.md)
