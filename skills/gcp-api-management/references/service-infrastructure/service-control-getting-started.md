---
source: https://docs.cloud.google.com/service-infrastructure/docs/service-control/getting-started
---

# Getting started with the Service Control API

How to set up a local machine to call the Service Control API and test `services.check` with `curl`. The Service Control API works with managed services, so a managed service must first be created with the Service Management API.

## Signature / Usage

### Test with curl

Define a shell alias for calling Google REST APIs:

```bash
alias gcurl='curl -H "Authorization: Bearer $(gcloud auth print-access-token)" -H "Content-Type: application/json" '
```

The source then walks through incremental `services.check` calls. A call with an invalid service name fails the permission check first:

Adapted (not in the official docs): removed the `$ ` shell prompt from the command lines so the block can be pasted into a shell as is.

```bash
gcurl -d '{}' https://servicecontrol.googleapis.com/v1/services/invalid.com:check
```

```text
{
  "error": {
    "code": 403,
    "message": "Permission 'servicemanagement.services.check' denied on service 'invalid.com'.",
    "status": "PERMISSION_DENIED"
  }
}
```

A valid operation for a project that has not enabled the service returns `SERVICE_NOT_ACTIVATED` (the service name, operation name and project below are the source's example values; change them to your own):

Adapted (not in the official docs): removed the `$ ` shell prompt from the command lines so the block can be pasted into a shell as is.

```bash
gcurl -d '{
  "operation": {
    "operationId": "123e4567-e89b-12d3-a456-426655440000",
    "consumerId": "project:endpointsapis-consumer",
    "startTime": "2016-06-12T22:00:15Z",
    "operationName": "google.example.hello.v1.HelloService.GetHello"
  }
}' https://servicecontrol.googleapis.com/v1/services/endpointsapis.appspot.com:check
```

```text
{
  "checkErrors": [
  {
    "code": "SERVICE_NOT_ACTIVATED",
    "detail": "Service 'endpointsapis.appspot.com' is not enabled for consumer 'project:endpointsapis-consumer'."
  }
  ]
}
```

A successful call after the API is enabled for the project returns the operation ID:

Adapted (not in the official docs): removed the `$ ` shell prompt from the command lines so the block can be pasted into a shell as is.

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

```text
{
  "operationId": "123e4567-e89b-12d3-a456-426655440000"
}
```

## Options / Props

### Responses of the walkthrough

| Call | Response |
|---|---|
| Invalid service name `invalid.com` | HTTP 403, `PERMISSION_DENIED`: permission `servicemanagement.services.check` denied (the permission check typically happens before other checks, for security and privacy) |
| `services/servicecontrol.googleapis.com:check` without permission on the service | HTTP 403, `PERMISSION_DENIED` |
| `{}` body on a service you can access | HTTP 400, `INVALID_ARGUMENT`: "Request contains an invalid argument." |
| Valid operation, service not enabled for the consumer | `checkErrors` with code `SERVICE_NOT_ACTIVATED` |
| Valid operation, service enabled | `operationId` echoed back |

## Notes

- After these steps you have a local test setup that can call Google Cloud APIs, a functional service usable with the Service Management API and Service Control API, and a service account with correct permissions to run your service.
- The `Initial setup` include fragment is empty in the twin. Callers need the permissions described on the Service Control access-control page.
- Two further error examples (`{}` body returning `INVALID_ARGUMENT`, and a call without permission on `servicecontrol.googleapis.com`) are summarized in the table instead of repeated as code.
- Boundary: enabling the Service Control API in the producer project via the Service Usage API, and the generated Service Control REST / IAM pages, are covered by `gcp-foundation`.
- Source: https://docs.cloud.google.com/service-infrastructure/docs/service-control/getting-started (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: the source writes the shell commands with a leading `$ ` prompt; the prompt is removed so each block can be copied and run as is (no output lines are mixed into these blocks).

## Related

- [service-control-access-control.md](./service-control-access-control.md)
- [checking-status.md](./checking-status.md)
- [service-management-getting-started.md](./service-management-getting-started.md)
