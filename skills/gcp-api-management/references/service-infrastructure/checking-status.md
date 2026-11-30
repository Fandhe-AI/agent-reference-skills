---
source: https://docs.cloud.google.com/service-infrastructure/docs/checking-status
---

# Checking status and troubleshooting the Service Infrastructure APIs

How a managed service uses the Service Control API v1 `services.check` method to verify preconditions (consumer deleted, service enabled, API key valid), plus the troubleshooting guidance for the Service Management, Service Control and Service Consumer Management APIs (error handling, "service not enabled", permission denied, retries, quota, domain ownership).

## Signature / Usage

After you roll out a managed service, you can call `services.check` without additional configuration. A managed service should call it on a regular basis, typically from the servers that implement the service. See the Service Control getting-started page for `gcurl`.

```bash
gcurl -d '{
  "operation": {
    "operationId": "123e4567-e89b-12d3-a456-426655440000",
    "consumerId": "project:endpointsapis-consumer",
    "startTime":"2016-07-31T05:20:00Z",
    "operationName":"google.example.hello.v1.HelloService.GetHello"
  }
}' https://servicecontrol.googleapis.com/v1/services/endpointsapis.appspot.com:check
```

Success is the absence of the `checkErrors` field; the response in the source:

```text
{
  "operationId": "123e4567-e89b-12d3-a456-426655440000"
}
```

## Options / Props

### Checks performed by `services.check` on an operation

| Check |
|---|
| The service producer project is live and in a healthy state |
| The service consumer project is live and in a healthy state |
| The managed service is enabled on the service consumer project |
| The API key is valid |
| The use of the API key satisfies its restrictions, such as IP or HTTP referrer restrictions |

### Handling Service Control API errors (troubleshooting)

| Situation | Recommended action |
|---|---|
| General | Log all errors returned by the Service Control API and use the data to troubleshoot your managed service |
| `429` from the Service Control API | Return `429` to your clients |
| Service Control API not reachable | Either fail open (ignore the error) or fail closed (return `503` to your client) |
| `500` from the Service Control API | Return `500` to your clients; such errors typically mean bugs within the Service Control API |
| Other errors | Return `500` to your clients; such errors typically mean bugs within your managed service |

### Retry intervals

| Error | Minimum retry interval |
|---|---|
| `429` quota errors | 30s |
| `500` and `503` server errors | 1s |
| Other errors | Retry only based on additional error information (see `google.rpc.Code`) |

Use exponential intervals plus randomness.

### Common questions

| Question | Answer |
|---|---|
| "Service not enabled" | You need a Google Cloud project, the service enabled for it, and an API key or OAuth access token associated with the project on each request. Enable the service with the Google Cloud console, Google Cloud CLI, or Service Usage API. |
| Permission denied | The caller lacks the right IAM permission on a resource; see the Service Control and Service Management access-control pages. |
| Higher API quota | Visit the Service Control API Quota, Service Consumer Management API Quota and Service Management API Quota sections of the Quotas and Limits page. |
| "Ownership for domain name cannot be verified" | The caller does not own the domain used for the managed service name in the service configuration; follow the Endpoints custom domain guide to use a valid domain. |

## Notes

- The `services.check` operation represents the activity between the service producer and the service consumer (`Operation`). For security and privacy, the Service Control API uses IAM to verify that the caller may call the method.
- The troubleshooting twin (`https://docs.cloud.google.com/service-infrastructure/docs/troubleshooting`) has no code of its own and was merged into this page. For the Service Usage API's own troubleshooting the source points to the Service Usage troubleshooting page, which is covered by `gcp-foundation`.
- Boundary: enabling and disabling services (Service Usage) and the generated Service Control pages are covered by `gcp-foundation`.
- Source: https://docs.cloud.google.com/service-infrastructure/docs/checking-status (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/service-infrastructure/docs/troubleshooting (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [service-control-getting-started.md](./service-control-getting-started.md)
- [service-control-access-control.md](./service-control-access-control.md)
- [rate-limiting.md](./rate-limiting.md)
- [admission-control.md](./admission-control.md)
