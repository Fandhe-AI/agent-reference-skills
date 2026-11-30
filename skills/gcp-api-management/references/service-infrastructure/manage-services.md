---
source: https://docs.cloud.google.com/service-infrastructure/docs/manage-services
---

# Managing services

How to manage the lifecycle of managed services with `gcloud endpoints services`: create a service by deploying a blank service configuration, list, describe, delete, and undelete it. For advanced use cases the Service Management API can be used programmatically.

## Signature / Usage

### Create a service

Prerequisites listed in the source: install and initialize the gcloud CLI; create a dedicated producer project to host the service (best security and isolation, and allows transferring ownership to another team or company); enable the Service Management API and Service Control API on it; enable Cloud Billing (the service depends on paid products including the Service Control API, Cloud Logging API, and Cloud Monitoring API). Then prepare a simple service configuration file:

```yaml
# Filename: endpointsapis.yaml
type: google.api.Service
config_version: 3
# Update the next line to use your own service name.
name: endpointsapis.appspot.com
# Update the next line to use your own producer project id.
producer_project_id: endpointsapis
```

Deploy the blank service configuration to create the service:

```bash
gcloud endpoints services deploy endpointsapis.yaml
```

Service creation takes about a minute, after which the service is listed on the Endpoints page in the Google Cloud console.

### List services

```bash
gcloud endpoints services list --project endpointsapis
```

### Describe a service

```bash
gcloud endpoints services describe endpointsapis.appspot.com
```

### Delete a service

```bash
gcloud endpoints services delete endpointsapis.appspot.com
```

### Undelete a service

Possible within the retention window:

```bash
gcloud endpoints services undelete endpointsapis.appspot.com
```

## Options / Props

### Managed service model

| Concept | Description |
|---|---|
| Managed service | A resource that logically represents a service integrated with Service Infrastructure (for example Gmail API, Spanner API). It has only two immutable properties: a service name and a producer project. |
| Service consumers | A managed service has a set of service consumers. |
| Service configurations | A history of immutable service configurations. |
| Service rollouts | A history of immutable service rollouts. The configurations referenced by the latest rollout represent the current state of the service (display name, metrics definitions, rate limits). The specification is `google.api.Service`. |

## Notes

- Every service has a mandatory 30-day deletion retention.
- Destructive: deleting a service removes it from use until undeleted; try these commands in a disposable producer project first.
- After creation, push immutable service configurations and service rollouts to reach the desired state; configurations configure Cloud Billing, Cloud Logging, Cloud Monitoring, and Identity and Access Management. The Service Management API uses a declarative model.
- The source also shows Console steps (the Endpoints page).
- Boundary: enabling Service Management / Service Control as ordinary consumer-side API enablement and the generated REST / IAM pages for them are covered by `gcp-foundation`.
- Source: https://docs.cloud.google.com/service-infrastructure/docs/manage-services (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [manage-config.md](./manage-config.md)
- [rollout.md](./rollout.md)
- [service-management-getting-started.md](./service-management-getting-started.md)
- [service-management-access-control.md](./service-management-access-control.md)
