---
source: https://docs.cloud.google.com/iam/docs/roles-permissions/contactcenteraiplatform
---

# Google Cloud Contact Center as a Service IAM roles and permissions

## Signature / Usage

Predefined roles of `contactcenteraiplatform` (role ID, description, included permissions) and, for each permission of this service, the roles that contain it. The permissions table covers only the permissions the official page lists for this service (the `contactcenteraiplatform.*` namespace). Roles can also include permissions of other services (for example `resourcemanager.projects.get` in `roles/contactcenteraiplatform.admin`); those appear only in the per-role Permissions lists, so a permission missing from the table is not evidence that no role grants it.

### Roles

#### Contact Center AI Platform Admin (`roles/contactcenteraiplatform.admin`)

- Full access to Contact Center AI Platform resources.
- Permissions (16): `contactcenteraiplatform.contactCenters.create`, `contactcenteraiplatform.contactCenters.delete`, `contactcenteraiplatform.contactCenters.get`, `contactcenteraiplatform.contactCenters.list`, `contactcenteraiplatform.contactCenters.program`, `contactcenteraiplatform.contactCenters.queryQuota`, `contactcenteraiplatform.contactCenters.update`, `contactcenteraiplatform.locations.generateShifts`, `contactcenteraiplatform.locations.get`, `contactcenteraiplatform.locations.list`, `contactcenteraiplatform.operations.cancel`, `contactcenteraiplatform.operations.delete`, `contactcenteraiplatform.operations.get`, `contactcenteraiplatform.operations.list`, `resourcemanager.projects.get`, `resourcemanager.projects.list`

#### Contact Center AI Platform Viewer (`roles/contactcenteraiplatform.viewer`)

- Read-only access to Contact Center AI Platform resources.
- Permissions (9): `contactcenteraiplatform.contactCenters.get`, `contactcenteraiplatform.contactCenters.list`, `contactcenteraiplatform.contactCenters.queryQuota`, `contactcenteraiplatform.locations.get`, `contactcenteraiplatform.locations.list`, `contactcenteraiplatform.operations.get`, `contactcenteraiplatform.operations.list`, `resourcemanager.projects.get`, `resourcemanager.projects.list`

#### Workforce Scheduling Shift Generator (`roles/contactcenteraiplatform.workforceSchedulingShiftGenerator`)

- Launch stage: Beta
- Access to generating shifts using Workforce Scheduling.
- Permissions (1): `contactcenteraiplatform.locations.generateShifts`

### Example: inspect a role

Generated example (not in the official docs) describing the first role on this page; it reads the role definition and does not change any IAM policy:

```bash
gcloud iam roles describe roles/contactcenteraiplatform.admin
```

This page gives no grant command: choose the least-privileged role that covers the task, and grant it on the narrowest resource the role supports (this role entry does not list its lowest-level resources). To check whether a role can be granted on a specific resource narrower than the project, list the roles grantable on that resource with `gcloud iam list-grantable-roles RESOURCE`, where `RESOURCE` is the full resource name or URI (the command is covered by the gcp-foundation skill).

## Options / Props

### Permissions and the roles that contain them

| Permission | Roles |
|---|---|
| `contactcenteraiplatform.contactCenters.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/contactcenteraiplatform.admin` |
| `contactcenteraiplatform.contactCenters.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/contactcenteraiplatform.admin` |
| `contactcenteraiplatform.contactCenters.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/contactcenteraiplatform.admin`, `roles/contactcenteraiplatform.viewer`, `roles/iam.supportUser` |
| `contactcenteraiplatform.contactCenters.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/contactcenteraiplatform.admin`, `roles/contactcenteraiplatform.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `contactcenteraiplatform.contactCenters.program` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/contactcenteraiplatform.admin` |
| `contactcenteraiplatform.contactCenters.queryQuota` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/contactcenteraiplatform.admin`, `roles/contactcenteraiplatform.viewer`, `roles/iam.supportUser` |
| `contactcenteraiplatform.contactCenters.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/contactcenteraiplatform.admin` |
| `contactcenteraiplatform.locations.generateShifts` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/contactcenteraiplatform.admin`, `roles/contactcenteraiplatform.workforceSchedulingShiftGenerator` |
| `contactcenteraiplatform.locations.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/contactcenteraiplatform.admin`, `roles/contactcenteraiplatform.viewer`, `roles/iam.supportUser` |
| `contactcenteraiplatform.locations.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/contactcenteraiplatform.admin`, `roles/contactcenteraiplatform.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `contactcenteraiplatform.operations.cancel` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/contactcenteraiplatform.admin` |
| `contactcenteraiplatform.operations.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/contactcenteraiplatform.admin` |
| `contactcenteraiplatform.operations.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/contactcenteraiplatform.admin`, `roles/contactcenteraiplatform.viewer`, `roles/iam.supportUser` |
| `contactcenteraiplatform.operations.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/contactcenteraiplatform.admin`, `roles/contactcenteraiplatform.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |

## Notes

- Roles and permissions of the `contactcenteraiplatform` service from the IAM roles and permissions reference (retrieved 2026-11-14); role names, descriptions and permission lists are verbatim, regrouped per role. The `service.resource.*` group headings of the official page are omitted from the per-role lists and counts, because they are collapsible headings, not permissions.
- The permissions table lists role IDs only (role names and links are on the official page) and gives service agent roles as a count; service agent roles must not be granted to principals other than service agents.
- Source: https://docs.cloud.google.com/iam/docs/roles-permissions/contactcenteraiplatform (CC BY 4.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
