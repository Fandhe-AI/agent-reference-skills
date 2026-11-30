---
source: https://docs.cloud.google.com/service-infrastructure/docs/overview
---

# Service Infrastructure overview

Service Infrastructure is a foundational platform for creating, managing, securing, and consuming APIs and services across organizations. It is used by Google APIs, Cloud APIs, Cloud Endpoints, and API Gateway, and provides authentication, authorization, auditing, rate limiting, analytics, billing, logging, and monitoring to service consumers and service producers.

## Signature / Usage

### Create a managed service by deploying a service configuration

The page shows no code. The recommended entry point for most use cases is Cloud Endpoints; the command below deploys a service configuration to the Service Management API, which creates and registers the service.

Adapted (not in the official docs): removed the `$ ` shell prompt from the command lines so the block can be pasted into a shell as is.

```bash
gcloud endpoints services deploy ~/my_app/openapi.json
```

## Options / Props

### Planes

| Plane | Role |
|---|---|
| Management Plane | Lets developers manage configurations of their services and their usage of services. |
| Data Plane | Handles the data traffic between the clients and the services. It can run in different environments and support both internal and external clients. |
| Control Plane | Controls the data plane based on the configurations coming from the management plane, such as rate limiting. |

### What each audience does

| Goal | API / mechanism named in the source |
|---|---|
| Create APIs and services | Create a service configuration (service name, API surface) and deploy it to the Service Management API. |
| Run APIs and services | Call the Service Control API for admission control on each request and telemetry reporting on each response (for example validating API keys and reporting API metrics). Internal components such as billing pipelines can also call it, for example to report billing metrics to Cloud Billing. |
| Manage service consumers (producer side) | Service Consumer Management API and Service Networking API: create tenant projects for consumers, set up network peering between tenant projects and consumer projects, manage consumer quota limits. |
| Consume APIs and services (consumer side) | Service Usage: list, enable, and disable APIs and services in your projects, and apply quota restrictions to services used by your projects or within your organization (Google-provided services and services created with Cloud Endpoints). |

## Notes

- Service Infrastructure uses a distributed microservice architecture designed to support millions of service producers and service consumers. It exposes multiple public APIs for the three planes; you can integrate directly or use a framework built on them, such as Cloud Endpoints and API Gateway.
- The source also contains an architecture diagram that is not reproduced here.
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/endpoints/services/deploy (gcloud 593.0.0 help; the source page has no code of its own).
- Boundary: consumer-side enabling and disabling of services (Service Usage) and the machine-generated Service Management, Service Control, Service Consumer Management and Service Usage REST and IAM pages are covered by `gcp-foundation`; this category holds the Service Infrastructure guides.
- Source: https://docs.cloud.google.com/service-infrastructure/docs/overview (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: the source writes the shell commands with a leading `$ ` prompt; the prompt is removed so each block can be copied and run as is (no output lines are mixed into these blocks).

## Related

- [manage-services.md](./manage-services.md)
- [service-control-getting-started.md](./service-control-getting-started.md)
- [manage-tenancy-units.md](./manage-tenancy-units.md)
