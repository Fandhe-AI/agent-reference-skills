---
source: https://docs.cloud.google.com/iam/docs/roles-permissions/workloadidentity
---

# Workload Identity API IAM roles and permissions

## Signature / Usage

Predefined roles of `workloadidentity` (role ID, description, included permissions) and, for each permission of this service, the roles that contain it. The permissions table covers only the permissions the official page lists for this service (the `workloadidentity.*` namespace). Roles can also include permissions of other services (for example `resourcemanager.projects.get` in `roles/workloadidentity.admin`); those appear only in the per-role Permissions lists, so a permission missing from the table is not evidence that no role grants it.

### Roles

#### Workload Identity API Admin (`roles/workloadidentity.admin`)

- Full access to Workload Identity API resources.
- Permissions (9): `resourcemanager.projects.get`, `resourcemanager.projects.list`, `workloadidentity.locations.get`, `workloadidentity.locations.list`, `workloadidentity.operations.cancel`, `workloadidentity.operations.delete`, `workloadidentity.operations.get`, `workloadidentity.operations.list`, `workloadidentity.serviceAgents.create`

#### Workload Identity API Viewer (`roles/workloadidentity.viewer`)

- Readonly access to Workload Identity API resources.
- Permissions (6): `resourcemanager.projects.get`, `resourcemanager.projects.list`, `workloadidentity.locations.get`, `workloadidentity.locations.list`, `workloadidentity.operations.get`, `workloadidentity.operations.list`

### Example: inspect a role

Generated example (not in the official docs) describing the first role on this page; it reads the role definition and does not change any IAM policy:

```bash
gcloud iam roles describe roles/workloadidentity.admin
```

This page gives no grant command: choose the least-privileged role that covers the task, and grant it on the narrowest resource the role supports (the role entries on this page do not list their lowest-level resources). To check whether a role can be granted on a specific resource narrower than the project, list the roles grantable on that resource with `gcloud iam list-grantable-roles RESOURCE`, where `RESOURCE` is the full resource name or URI (the command is covered by the gcp-foundation skill).

## Options / Props

### Permissions and the roles that contain them

| Permission | Roles |
|---|---|
| `workloadidentity.locations.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/workloadidentity.admin`, `roles/workloadidentity.viewer`, `roles/iam.supportUser` |
| `workloadidentity.locations.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/workloadidentity.admin`, `roles/workloadidentity.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `workloadidentity.operations.cancel` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/workloadidentity.admin` |
| `workloadidentity.operations.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/workloadidentity.admin` |
| `workloadidentity.operations.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/workloadidentity.admin`, `roles/workloadidentity.viewer`, `roles/iam.supportUser` |
| `workloadidentity.operations.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/workloadidentity.admin`, `roles/workloadidentity.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `workloadidentity.serviceAgents.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/workloadidentity.admin` |

## Notes

- Roles and permissions of the `workloadidentity` service from the IAM roles and permissions reference (retrieved 2026-12-23); role names, descriptions and permission lists are verbatim, regrouped per role. The `service.resource.*` group headings of the official page are omitted from the per-role lists and counts, because they are collapsible headings, not permissions.
- The permissions table lists role IDs only (role names and links are on the official page) and gives service agent roles as a count; service agent roles must not be granted to principals other than service agents.
- Source: https://docs.cloud.google.com/iam/docs/roles-permissions/workloadidentity (CC BY 4.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
