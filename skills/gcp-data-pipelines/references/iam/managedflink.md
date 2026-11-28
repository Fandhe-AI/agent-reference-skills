---
source: https://docs.cloud.google.com/iam/docs/roles-permissions/managedflink
---

# BigQuery Engine for Apache Flink IAM roles and permissions

## Signature / Usage

Predefined roles of `managedflink` (role ID, description, included permissions) and, for each permission of this service, the roles that contain it. The permissions table covers only the permissions the official page lists for this service (the `managedflink.*` namespace). Roles can also include permissions of other services (for example `resourcemanager.projects.get` in `roles/managedflink.admin`); those appear only in the per-role Permissions lists, so a permission missing from the table is not evidence that no role grants it.

### Roles

#### Managed Flink Admin (`roles/managedflink.admin`)

- Launch stage: Beta
- Full access to Managed Flink resources.
- Permissions (23): `managedflink.deployments.create`, `managedflink.deployments.delete`, `managedflink.deployments.get`, `managedflink.deployments.list`, `managedflink.deployments.update`, `managedflink.jobs.create`, `managedflink.jobs.delete`, `managedflink.jobs.get`, `managedflink.jobs.list`, `managedflink.jobs.update`, `managedflink.locations.get`, `managedflink.locations.list`, `managedflink.operations.cancel`, `managedflink.operations.delete`, `managedflink.operations.get`, `managedflink.operations.list`, `managedflink.sessions.create`, `managedflink.sessions.delete`, `managedflink.sessions.get`, `managedflink.sessions.list`, `managedflink.sessions.update`, `resourcemanager.projects.get`, `resourcemanager.projects.list`

#### Managed Flink Viewer (`roles/managedflink.viewer`)

- Launch stage: Beta
- Readonly access to Managed Flink resources.
- Permissions (12): `managedflink.deployments.get`, `managedflink.deployments.list`, `managedflink.jobs.get`, `managedflink.jobs.list`, `managedflink.locations.get`, `managedflink.locations.list`, `managedflink.operations.get`, `managedflink.operations.list`, `managedflink.sessions.get`, `managedflink.sessions.list`, `resourcemanager.projects.get`, `resourcemanager.projects.list`

#### Managed Flink Developer (`roles/managedflink.developer`)

- Launch stage: Beta
- Full access to Managed Flink Jobs and Sessions and read access to Deployments.
- Permissions (18): `managedflink.deployments.get`, `managedflink.deployments.list`, `managedflink.jobs.create`, `managedflink.jobs.delete`, `managedflink.jobs.get`, `managedflink.jobs.list`, `managedflink.jobs.update`, `managedflink.locations.get`, `managedflink.locations.list`, `managedflink.operations.get`, `managedflink.operations.list`, `managedflink.sessions.create`, `managedflink.sessions.delete`, `managedflink.sessions.get`, `managedflink.sessions.list`, `managedflink.sessions.update`, `resourcemanager.projects.get`, `resourcemanager.projects.list`

#### Managed Flink Service Agent (`roles/managedflink.serviceAgent`)

- Gives Managed Flink Service Agent access to Cloud Platform resources.
- **Warning:** Do not grant service agent roles to any principals except service agents (https://docs.cloud.google.com/iam/docs/service-agents).
- Permissions (23): `compute.networkAttachments.create`, `compute.networkAttachments.delete`, `compute.networkAttachments.get`, `compute.networkAttachments.list`, `compute.networkAttachments.update`, `compute.networks.get`, `compute.networks.list`, `compute.regionOperations.get`, `compute.subnetworks.get`, `compute.subnetworks.list`, `compute.subnetworks.use`, `dns.networks.targetWithPeeringZone`, `managedkafka.clusters.get`, `managedkafka.clusters.list`, `managedkafka.clusters.update`, `monitoring.metricDescriptors.create`, `monitoring.metricDescriptors.get`, `monitoring.metricDescriptors.list`, `monitoring.monitoredResourceDescriptors.get`, `monitoring.monitoredResourceDescriptors.list`, `monitoring.timeSeries.create`, `serviceusage.services.use`, `storage.objects.get`

### Example: inspect a role

Generated example (not in the official docs) describing the first role on this page; it reads the role definition and does not change any IAM policy:

```bash
gcloud iam roles describe roles/managedflink.admin
```

This page gives no grant command: choose the least-privileged role that covers the task, and grant it on the narrowest resource the role supports (this role entry does not list its lowest-level resources). To check whether a role can be granted on a specific resource narrower than the project, list the roles grantable on that resource with `gcloud iam list-grantable-roles RESOURCE`, where `RESOURCE` is the full resource name or URI (the command is covered by the gcp-foundation skill).

## Options / Props

### Permissions and the roles that contain them

| Permission | Roles |
|---|---|
| `managedflink.deployments.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/managedflink.admin` |
| `managedflink.deployments.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/managedflink.admin` |
| `managedflink.deployments.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/managedflink.admin`, `roles/managedflink.viewer`, `roles/iam.supportUser`, `roles/managedflink.developer` |
| `managedflink.deployments.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/managedflink.admin`, `roles/managedflink.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser`, `roles/managedflink.developer` |
| `managedflink.deployments.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/managedflink.admin` |
| `managedflink.jobs.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/managedflink.admin`, `roles/managedflink.developer` |
| `managedflink.jobs.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/managedflink.admin`, `roles/managedflink.developer` |
| `managedflink.jobs.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/managedflink.admin`, `roles/managedflink.viewer`, `roles/iam.supportUser`, `roles/managedflink.developer` |
| `managedflink.jobs.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/managedflink.admin`, `roles/managedflink.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser`, `roles/managedflink.developer` |
| `managedflink.jobs.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/managedflink.admin`, `roles/managedflink.developer` |
| `managedflink.locations.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/managedflink.admin`, `roles/managedflink.viewer`, `roles/iam.supportUser`, `roles/managedflink.developer` |
| `managedflink.locations.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/managedflink.admin`, `roles/managedflink.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser`, `roles/managedflink.developer` |
| `managedflink.operations.cancel` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/managedflink.admin` |
| `managedflink.operations.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/managedflink.admin` |
| `managedflink.operations.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/managedflink.admin`, `roles/managedflink.viewer`, `roles/iam.supportUser`, `roles/managedflink.developer` |
| `managedflink.operations.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/managedflink.admin`, `roles/managedflink.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser`, `roles/managedflink.developer` |
| `managedflink.sessions.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/managedflink.admin`, `roles/managedflink.developer` |
| `managedflink.sessions.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/managedflink.admin`, `roles/managedflink.developer` |
| `managedflink.sessions.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/managedflink.admin`, `roles/managedflink.viewer`, `roles/iam.supportUser`, `roles/managedflink.developer` |
| `managedflink.sessions.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/managedflink.admin`, `roles/managedflink.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser`, `roles/managedflink.developer` |
| `managedflink.sessions.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/managedflink.admin`, `roles/managedflink.developer` |

## Notes

- Roles and permissions of the `managedflink` service from the IAM roles and permissions reference (retrieved 2026-11-14); role names, descriptions and permission lists are verbatim, regrouped per role. The `service.resource.*` group headings of the official page are omitted from the per-role lists and counts, because they are collapsible headings, not permissions.
- The permissions table lists role IDs only (role names and links are on the official page) and gives service agent roles as a count; service agent roles must not be granted to principals other than service agents.
- Source: https://docs.cloud.google.com/iam/docs/roles-permissions/managedflink (CC BY 4.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
