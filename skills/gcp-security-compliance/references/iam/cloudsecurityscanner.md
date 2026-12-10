---
source: https://docs.cloud.google.com/iam/docs/roles-permissions/cloudsecurityscanner
---

# Web Security Scanner IAM roles and permissions

## Signature / Usage

Predefined roles of `cloudsecurityscanner` (role ID, description, included permissions) and, for each permission of this service, the roles that contain it. The permissions table covers only the permissions the official page lists for this service (the `cloudsecurityscanner.*` namespace). Roles can also include permissions of other services (for example `appengine.applications.get` in `roles/cloudsecurityscanner.admin`); those appear only in the per-role Permissions lists, so a permission missing from the table is not evidence that no role grants it.

### Roles

#### Web Security Scanner Admin (`roles/cloudsecurityscanner.admin`)

- Full access to all Web Security Scanner resources
- Permissions (30): `appengine.applications.get`, `cloudsecurityscanner.crawledurls.list`, `cloudsecurityscanner.results.get`, `cloudsecurityscanner.results.list`, `cloudsecurityscanner.scanruns.get`, `cloudsecurityscanner.scanruns.getSummary`, `cloudsecurityscanner.scanruns.list`, `cloudsecurityscanner.scanruns.stop`, `cloudsecurityscanner.scans.create`, `cloudsecurityscanner.scans.delete`, `cloudsecurityscanner.scans.get`, `cloudsecurityscanner.scans.list`, `cloudsecurityscanner.scans.run`, `cloudsecurityscanner.scans.update`, `compute.addresses.list`, `resourcemanager.projects.get`, `resourcemanager.projects.list`, `serviceusage.catalogs.listMembers`, `serviceusage.consumerpolicy.analyze`, `serviceusage.consumerpolicy.get`, `serviceusage.effectivepolicy.get`, `serviceusage.groups.list`, `serviceusage.groups.listExpandedMembers`, `serviceusage.groups.listMembers`, `serviceusage.quotas.get`, `serviceusage.services.get`, `serviceusage.services.list`, `serviceusage.services.listApis`, `serviceusage.services.listDependentServices`, `serviceusage.values.test`

#### Web Security Scanner Editor (`roles/cloudsecurityscanner.editor`)

- Full access to all Web Security Scanner resources Lowest-level resources where you can grant this role: - Project
- Permissions (30): `appengine.applications.get`, `cloudsecurityscanner.crawledurls.list`, `cloudsecurityscanner.results.get`, `cloudsecurityscanner.results.list`, `cloudsecurityscanner.scanruns.get`, `cloudsecurityscanner.scanruns.getSummary`, `cloudsecurityscanner.scanruns.list`, `cloudsecurityscanner.scanruns.stop`, `cloudsecurityscanner.scans.create`, `cloudsecurityscanner.scans.delete`, `cloudsecurityscanner.scans.get`, `cloudsecurityscanner.scans.list`, `cloudsecurityscanner.scans.run`, `cloudsecurityscanner.scans.update`, `compute.addresses.list`, `resourcemanager.projects.get`, `resourcemanager.projects.list`, `serviceusage.catalogs.listMembers`, `serviceusage.consumerpolicy.analyze`, `serviceusage.consumerpolicy.get`, `serviceusage.effectivepolicy.get`, `serviceusage.groups.list`, `serviceusage.groups.listExpandedMembers`, `serviceusage.groups.listMembers`, `serviceusage.quotas.get`, `serviceusage.services.get`, `serviceusage.services.list`, `serviceusage.services.listApis`, `serviceusage.services.listDependentServices`, `serviceusage.values.test`

#### Web Security Scanner Viewer (`roles/cloudsecurityscanner.viewer`)

- Read access to all Web Security Scanner resources Lowest-level resources where you can grant this role: - Project
- Permissions (21): `cloudsecurityscanner.crawledurls.list`, `cloudsecurityscanner.results.get`, `cloudsecurityscanner.results.list`, `cloudsecurityscanner.scanruns.get`, `cloudsecurityscanner.scanruns.getSummary`, `cloudsecurityscanner.scanruns.list`, `cloudsecurityscanner.scans.get`, `cloudsecurityscanner.scans.list`, `serviceusage.catalogs.listMembers`, `serviceusage.consumerpolicy.analyze`, `serviceusage.consumerpolicy.get`, `serviceusage.effectivepolicy.get`, `serviceusage.groups.list`, `serviceusage.groups.listExpandedMembers`, `serviceusage.groups.listMembers`, `serviceusage.quotas.get`, `serviceusage.services.get`, `serviceusage.services.list`, `serviceusage.services.listApis`, `serviceusage.services.listDependentServices`, `serviceusage.values.test`

#### Web Security Scanner Runner (`roles/cloudsecurityscanner.runner`)

- Read access to Scan and ScanRun, plus the ability to start scans Lowest-level resources where you can grant this role: - Project
- Permissions (7): `cloudsecurityscanner.crawledurls.list`, `cloudsecurityscanner.scanruns.get`, `cloudsecurityscanner.scanruns.list`, `cloudsecurityscanner.scanruns.stop`, `cloudsecurityscanner.scans.get`, `cloudsecurityscanner.scans.list`, `cloudsecurityscanner.scans.run`

#### Cloud Web Security Scanner Service Agent (`roles/websecurityscanner.serviceAgent`)

- Gives the Cloud Web Security Scanner service account access to compute engine details and app engine details.
- **Warning:** Do not grant service agent roles to any principals except service agents (https://docs.cloud.google.com/iam/docs/service-agents).
- Permissions (10): `appengine.applications.get`, `cloudasset.assets.listResource`, `compute.addresses.list`, `compute.backendServices.get`, `compute.forwardingRules.get`, `compute.globalForwardingRules.get`, `compute.sslCertificates.list`, `compute.targetHttpProxies.get`, `compute.targetHttpsProxies.get`, `compute.urlMaps.get`

### Example: inspect a role

Generated example (not in the official docs) describing the first role on this page; it reads the role definition and does not change any IAM policy:

```bash
gcloud iam roles describe roles/cloudsecurityscanner.admin
```

This page gives no grant command: choose the least-privileged role that covers the task, and grant it on the narrowest resource the role supports (this role entry does not list its lowest-level resources). To check whether a role can be granted on a specific resource narrower than the project, list the roles grantable on that resource with `gcloud iam list-grantable-roles RESOURCE`, where `RESOURCE` is the full resource name or URI (the command is covered by the gcp-foundation skill).

## Options / Props

### Permissions and the roles that contain them

| Permission | Roles |
|---|---|
| `cloudsecurityscanner.crawledurls.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/cloudsecurityscanner.admin`, `roles/cloudsecurityscanner.editor`, `roles/cloudsecurityscanner.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/securitycenter.admin`, `roles/cloudsecurityscanner.runner`, `roles/iam.securityAuditor`, `roles/securitycenter.adminEditor`, `roles/securitycenter.adminViewer` |
| `cloudsecurityscanner.results.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/cloudsecurityscanner.admin`, `roles/cloudsecurityscanner.editor`, `roles/cloudsecurityscanner.viewer`, `roles/securitycenter.admin`, `roles/iam.securityAuditor`, `roles/securitycenter.adminEditor`, `roles/securitycenter.adminViewer` |
| `cloudsecurityscanner.results.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/cloudsecurityscanner.admin`, `roles/cloudsecurityscanner.editor`, `roles/cloudsecurityscanner.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/securitycenter.admin`, `roles/iam.securityAuditor`, `roles/securitycenter.adminEditor`, `roles/securitycenter.adminViewer` |
| `cloudsecurityscanner.scanruns.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/cloudsecurityscanner.admin`, `roles/cloudsecurityscanner.editor`, `roles/cloudsecurityscanner.viewer`, `roles/securitycenter.admin`, `roles/cloudsecurityscanner.runner`, `roles/iam.securityAuditor`, `roles/securitycenter.adminEditor`, `roles/securitycenter.adminViewer` |
| `cloudsecurityscanner.scanruns.getSummary` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/cloudsecurityscanner.admin`, `roles/cloudsecurityscanner.editor`, `roles/cloudsecurityscanner.viewer`, `roles/securitycenter.admin`, `roles/iam.securityAuditor`, `roles/securitycenter.adminEditor`, `roles/securitycenter.adminViewer` |
| `cloudsecurityscanner.scanruns.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/cloudsecurityscanner.admin`, `roles/cloudsecurityscanner.editor`, `roles/cloudsecurityscanner.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/securitycenter.admin`, `roles/cloudsecurityscanner.runner`, `roles/iam.securityAuditor`, `roles/securitycenter.adminEditor`, `roles/securitycenter.adminViewer` |
| `cloudsecurityscanner.scanruns.stop` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/cloudsecurityscanner.admin`, `roles/cloudsecurityscanner.editor`, `roles/securitycenter.admin`, `roles/cloudsecurityscanner.runner`, `roles/securitycenter.adminEditor` |
| `cloudsecurityscanner.scans.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/cloudsecurityscanner.admin`, `roles/cloudsecurityscanner.editor`, `roles/securitycenter.admin`, `roles/securitycenter.adminEditor` |
| `cloudsecurityscanner.scans.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/cloudsecurityscanner.admin`, `roles/cloudsecurityscanner.editor`, `roles/securitycenter.admin`, `roles/securitycenter.adminEditor` |
| `cloudsecurityscanner.scans.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/cloudsecurityscanner.admin`, `roles/cloudsecurityscanner.editor`, `roles/cloudsecurityscanner.viewer`, `roles/securitycenter.admin`, `roles/cloudsecurityscanner.runner`, `roles/iam.securityAuditor`, `roles/securitycenter.adminEditor`, `roles/securitycenter.adminViewer` (+2 service agent roles) |
| `cloudsecurityscanner.scans.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/cloudsecurityscanner.admin`, `roles/cloudsecurityscanner.editor`, `roles/cloudsecurityscanner.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/securitycenter.admin`, `roles/cloudsecurityscanner.runner`, `roles/iam.securityAuditor`, `roles/securitycenter.adminEditor`, `roles/securitycenter.adminViewer`, `roles/wiz.cloudInventoryViewer` (+2 service agent roles) |
| `cloudsecurityscanner.scans.run` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/cloudsecurityscanner.admin`, `roles/cloudsecurityscanner.editor`, `roles/securitycenter.admin`, `roles/cloudsecurityscanner.runner`, `roles/securitycenter.adminEditor` |
| `cloudsecurityscanner.scans.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/cloudsecurityscanner.admin`, `roles/cloudsecurityscanner.editor`, `roles/securitycenter.admin`, `roles/securitycenter.adminEditor` |

## Notes

- Roles and permissions of the `cloudsecurityscanner` service from the IAM roles and permissions reference (retrieved 2026-11-14); role names, descriptions and permission lists are verbatim, regrouped per role. The `service.resource.*` group headings of the official page are omitted from the per-role lists and counts, because they are collapsible headings, not permissions.
- The permissions table lists role IDs only (role names and links are on the official page) and gives service agent roles as a count; service agent roles must not be granted to principals other than service agents.
- Source: https://docs.cloud.google.com/iam/docs/roles-permissions/cloudsecurityscanner (CC BY 4.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
