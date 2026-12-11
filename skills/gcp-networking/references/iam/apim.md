---
source: https://docs.cloud.google.com/iam/docs/roles-permissions/apim
---

# API Management IAM roles and permissions

## Signature / Usage

Predefined roles of `apim` (role ID, description, included permissions) and, for each permission of this service, the roles that contain it. The permissions table covers only the permissions the official page lists for this service (the `apim.*` namespace). Roles can also include permissions of other services (for example `resourcemanager.projects.get` in `roles/apim.admin`); those appear only in the per-role Permissions lists, so a permission missing from the table is not evidence that no role grants it.

### Roles

#### API Management Admin (`roles/apim.admin`)

- Launch stage: Beta
- Full access to API Management resources.
- Permissions (25): `apim.apiObservations.batchEditTags`, `apim.apiObservations.get`, `apim.apiObservations.list`, `apim.apiOperations.get`, `apim.apiOperations.list`, `apim.entitlements.get`, `apim.locations.get`, `apim.locations.list`, `apim.locations.listApiObservationTags`, `apim.observationJobs.create`, `apim.observationJobs.delete`, `apim.observationJobs.disable`, `apim.observationJobs.enable`, `apim.observationJobs.get`, `apim.observationJobs.list`, `apim.observationSources.create`, `apim.observationSources.delete`, `apim.observationSources.get`, `apim.observationSources.list`, `apim.operations.cancel`, `apim.operations.delete`, `apim.operations.get`, `apim.operations.list`, `resourcemanager.projects.get`, `resourcemanager.projects.list`

#### API Management Viewer (`roles/apim.viewer`)

- Launch stage: Beta
- Readonly access to API Management resources.
- Permissions (16): `apim.apiObservations.get`, `apim.apiObservations.list`, `apim.apiOperations.get`, `apim.apiOperations.list`, `apim.entitlements.get`, `apim.locations.get`, `apim.locations.list`, `apim.locations.listApiObservationTags`, `apim.observationJobs.get`, `apim.observationJobs.list`, `apim.observationSources.get`, `apim.observationSources.list`, `apim.operations.get`, `apim.operations.list`, `resourcemanager.projects.get`, `resourcemanager.projects.list`

#### APIM API Discovery Service Agent (`roles/apim.apiDiscoveryServiceAgent`)

- Gives APIM the ability to manage resources in consumer project
- **Warning:** Do not grant service agent roles to any principals except service agents (https://docs.cloud.google.com/iam/docs/service-agents).
- Permissions (27): `compute.backendServices.create`, `compute.backendServices.delete`, `compute.backendServices.get`, `compute.backendServices.list`, `compute.backendServices.update`, `compute.backendServices.use`, `compute.globalOperations.get`, `compute.networks.use`, `compute.regionBackendServices.create`, `compute.regionBackendServices.delete`, `compute.regionBackendServices.get`, `compute.regionBackendServices.list`, `compute.regionBackendServices.update`, `compute.regionBackendServices.use`, `compute.regionNetworkEndpointGroups.attachNetworkEndpoints`, `compute.regionNetworkEndpointGroups.create`, `compute.regionNetworkEndpointGroups.delete`, `compute.regionNetworkEndpointGroups.detachNetworkEndpoints`, `compute.regionNetworkEndpointGroups.get`, `compute.regionNetworkEndpointGroups.list`, `compute.regionNetworkEndpointGroups.use`, `compute.regionOperations.get`, `compute.subnetworks.use`, `networkservices.operations.cancel`, `networkservices.operations.delete`, `networkservices.operations.get`, `networkservices.operations.list`

### Example: inspect a role

Generated example (not in the official docs) describing the first role on this page; it reads the role definition and does not change any IAM policy:

```bash
gcloud iam roles describe roles/apim.admin
```

This page gives no grant command: choose the least-privileged role that covers the task, and grant it on the narrowest resource the role supports (this role entry does not list its lowest-level resources). To check whether a role can be granted on a specific resource narrower than the project, list the roles grantable on that resource with `gcloud iam list-grantable-roles RESOURCE`, where `RESOURCE` is the full resource name or URI (the command is covered by the gcp-foundation skill).

## Options / Props

### Permissions and the roles that contain them

| Permission | Roles |
|---|---|
| `apim.apiObservations.batchEditTags` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/apim.admin` |
| `apim.apiObservations.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/apim.admin`, `roles/apim.viewer`, `roles/iam.supportUser` |
| `apim.apiObservations.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/apim.admin`, `roles/apim.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `apim.apiOperations.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/apim.admin`, `roles/apim.viewer`, `roles/iam.supportUser` |
| `apim.apiOperations.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/apim.admin`, `roles/apim.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `apim.entitlements.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/apim.admin`, `roles/apim.viewer`, `roles/iam.supportUser` |
| `apim.locations.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/apim.admin`, `roles/apim.viewer`, `roles/iam.supportUser` |
| `apim.locations.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/apim.admin`, `roles/apim.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `apim.locations.listApiObservationTags` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/apim.admin`, `roles/apim.viewer`, `roles/iam.supportUser` |
| `apim.observationJobs.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/apim.admin` |
| `apim.observationJobs.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/apim.admin` |
| `apim.observationJobs.disable` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/apim.admin` |
| `apim.observationJobs.enable` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/apim.admin` |
| `apim.observationJobs.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/apim.admin`, `roles/apim.viewer`, `roles/iam.supportUser` |
| `apim.observationJobs.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/apim.admin`, `roles/apim.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `apim.observationSources.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/apim.admin` |
| `apim.observationSources.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/apim.admin` |
| `apim.observationSources.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/apim.admin`, `roles/apim.viewer`, `roles/iam.supportUser` |
| `apim.observationSources.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/apim.admin`, `roles/apim.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `apim.operations.cancel` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/apim.admin` |
| `apim.operations.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/apim.admin` |
| `apim.operations.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/apim.admin`, `roles/apim.viewer`, `roles/iam.supportUser` |
| `apim.operations.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/apim.admin`, `roles/apim.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |

## Notes

- Roles and permissions of the `apim` service from the IAM roles and permissions reference (retrieved 2026-11-14); role names, descriptions and permission lists are verbatim, regrouped per role. The `service.resource.*` group headings of the official page are omitted from the per-role lists and counts, because they are collapsible headings, not permissions.
- The permissions table lists role IDs only (role names and links are on the official page) and gives service agent roles as a count; service agent roles must not be granted to principals other than service agents.
- Source: https://docs.cloud.google.com/iam/docs/roles-permissions/apim (CC BY 4.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
