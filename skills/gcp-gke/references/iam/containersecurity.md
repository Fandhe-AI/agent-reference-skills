---
source: https://docs.cloud.google.com/iam/docs/roles-permissions/containersecurity
---

# Container Security IAM roles and permissions

## Signature / Usage

Predefined roles of `containersecurity` (role ID, description, included permissions) and, for each permission of this service, the roles that contain it. The permissions table covers only the permissions the official page lists for this service (the `containersecurity.*` namespace). Roles can also include permissions of other services (for example `container.clusters.list` in `roles/containersecurity.admin`); those appear only in the per-role Permissions lists, so a permission missing from the table is not evidence that no role grants it.

### Roles

#### Containersecurity Admin (`roles/containersecurity.admin`)

- Launch stage: Beta
- Admin role for containersecurity
- Permissions (7): `container.clusters.list`, `containersecurity.clusterSummaries.list`, `containersecurity.findings.list`, `containersecurity.locations.get`, `containersecurity.locations.list`, `resourcemanager.projects.get`, `resourcemanager.projects.list`

#### GKE Security Posture Viewer (`roles/containersecurity.viewer`)

- Launch stage: Beta
- Read-only access to GKE Security Posture resources.
- Permissions (7): `container.clusters.list`, `containersecurity.clusterSummaries.list`, `containersecurity.findings.list`, `containersecurity.locations.get`, `containersecurity.locations.list`, `resourcemanager.projects.get`, `resourcemanager.projects.list`

### Example: inspect a role

Generated example (not in the official docs) describing the first role on this page; it reads the role definition and does not change any IAM policy:

```bash
gcloud iam roles describe roles/containersecurity.admin
```

This page gives no grant command: choose the least-privileged role that covers the task, and grant it on the narrowest resource the role supports (this role entry does not list its lowest-level resources). To check whether a role can be granted on a specific resource narrower than the project, list the roles grantable on that resource with `gcloud iam list-grantable-roles RESOURCE`, where `RESOURCE` is the full resource name or URI (the command is covered by the gcp-foundation skill).

## Options / Props

### Permissions and the roles that contain them

| Permission | Roles |
|---|---|
| `containersecurity.clusterSummaries.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/containersecurity.admin`, `roles/containersecurity.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/iam.securityAuditor` |
| `containersecurity.findings.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/containersecurity.admin`, `roles/containersecurity.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/iam.securityAuditor` |
| `containersecurity.locations.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/containersecurity.admin`, `roles/containersecurity.viewer`, `roles/iam.supportUser` |
| `containersecurity.locations.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/containersecurity.admin`, `roles/containersecurity.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |

## Notes

- Roles and permissions of the `containersecurity` service from the IAM roles and permissions reference (retrieved 2026-11-14); role names, descriptions and permission lists are verbatim, regrouped per role. The `service.resource.*` group headings of the official page are omitted from the per-role lists and counts, because they are collapsible headings, not permissions.
- The permissions table lists role IDs only (role names and links are on the official page) and gives service agent roles as a count; service agent roles must not be granted to principals other than service agents.
- Source: https://docs.cloud.google.com/iam/docs/roles-permissions/containersecurity (CC BY 4.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
