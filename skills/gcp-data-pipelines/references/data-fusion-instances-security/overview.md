---
source: https://docs.cloud.google.com/data-fusion/docs/concepts/overview
---

# Cloud Data Fusion overview

Cloud Data Fusion is a fully managed, cloud-native data integration service, powered by the open source project CDAP, for building and orchestrating data pipelines. Through its web interface you connect to data sources, transform data and transfer it to destination systems without managing infrastructure.

## Signature / Usage

### List instances (control plane)

The control plane (Console) is a set of API operations and a web interface for the instance itself (create, delete, restart, update). Example from the gcloud help:

```bash
gcloud beta data-fusion instances list --project=my-project \
    --location=my-location
```

### Components

- **Tenant project**: the set of services needed to build and orchestrate pipelines and store pipeline metadata is provisioned in a tenant project, inside a tenancy unit. A separate tenant project is created for each customer project in which instances are provisioned. The tenant project inherits all the networking and firewall configurations from the customer project.
- **Cloud Data Fusion: Console** (control plane): API operations and a web interface that deal with the instance itself, such as creating, deleting, restarting and updating it. It does not include operations below the instance level, such as creating and executing pipelines.
- **Cloud Data Fusion: Studio** (data plane): REST API (CDAP) and web interface operations for creation, execution and management of pipelines and related artifacts.

## Options / Props

### Concepts

| Concept | Description |
|---|---|
| Instance | A unique deployment of Cloud Data Fusion. Multiple instances per project; region is selectable; Developer, Basic or Enterprise edition. Its services run on long-running resources in a tenant project. |
| Namespace | Logical grouping of applications, data and metadata in an instance; one namespace stores data and metadata independently of another. |
| Pipeline | Visually designed data and control flows; batch and real-time pipelines. |
| Pipeline node | In Studio, pipelines are nodes arranged in a directed acyclic graph (DAG): sources, transformations, sinks and other nodes. |
| Plugin | Customizable module extending Cloud Data Fusion: sources, transforms, aggregates, sinks, error collectors, alert publishers, actions and post-run actions. |
| Hub | Browse plugins, sample pipelines and other integrations; new plugin versions appear in any compatible instance, even one created before the plugin release. |
| Pipeline preview | Tests pipeline design on a subset of data; a pipeline in preview runs in the tenant project. |
| Pipeline execution | Ephemeral execution environments. Managed Service for Apache Spark is the supported execution environment: a cluster is provisioned in your customer project at the start of a run and deleted after it completes. Alternatively, pipelines can run against existing clusters you manage (for example through Terraform) when Cloud Data Fusion is configured not to provision clusters. |
| Compute profile | Specifies how and where a pipeline is executed (provisioner, memory and CPU resources, minimum and maximum node count). Identified by name; exists at instance level or namespace level. The default compute profile is Autoscaling. |
| Reusable pipeline | A single pipeline applying a pattern to many use cases; configuration is set at execution time instead of design time. |
| Trigger | Runs a downstream pipeline on completion (success, failure, stop or any combination) of one or more upstream pipelines; supports Payload configuration to share runtime arguments and plugin configurations. |

## Notes

- Managed Service for Apache Spark is the name used in the source for what was formerly called Dataproc.
- The source also shows Console links for getting started, resources (release notes, pricing, supported regions) and a tutorial.
- Source: https://docs.cloud.google.com/data-fusion/docs/concepts/overview (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- `gcloud beta data-fusion` (beta track only in gcloud 593.0.0) has `instances create`, `delete`, `describe`, `list`, `restart` and `update`, matching the control plane operations.
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/beta/data-fusion/instances/list (gcloud 593.0.0 help)

## Related

- [create-instance.md](./create-instance.md)
- [networking.md](./networking.md)
- [security.md](./security.md)
- [versioning.md](./versioning.md)
