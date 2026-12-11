---
source: https://docs.cloud.google.com/iam/docs/roles-permissions/ondemandscanning
---

# On-Demand Scanning API IAM roles and permissions

## Signature / Usage

Predefined roles of `ondemandscanning` (role ID, description, included permissions) and, for each permission of this service, the roles that contain it. The permissions table covers only the permissions the official page lists for this service (the `ondemandscanning.*` namespace). Roles can also include permissions of other services (for example `resourcemanager.projects.get` in `roles/ondemandscanning.viewer`); those appear only in the per-role Permissions lists, so a permission missing from the table is not evidence that no role grants it.

### Roles

#### On-Demand Scanning Admin (`roles/ondemandscanning.admin`)

- Launch stage: Beta
- All permissions for On-Demand Scanning
- Permissions (8): `ondemandscanning.operations.cancel`, `ondemandscanning.operations.delete`, `ondemandscanning.operations.get`, `ondemandscanning.operations.list`, `ondemandscanning.operations.wait`, `ondemandscanning.scans.analyzePackages`, `ondemandscanning.scans.listVulnerabilities`, `ondemandscanning.scans.scan`

#### On-Demand Scanning Viewer (`roles/ondemandscanning.viewer`)

- Launch stage: Beta
- Viewer role for On-Demand Scanning
- Permissions (6): `ondemandscanning.operations.get`, `ondemandscanning.operations.list`, `ondemandscanning.operations.wait`, `ondemandscanning.scans.listVulnerabilities`, `resourcemanager.projects.get`, `resourcemanager.projects.list`

### Example: inspect a role

Generated example (not in the official docs) describing the first role on this page; it reads the role definition and does not change any IAM policy:

```bash
gcloud iam roles describe roles/ondemandscanning.admin
```

This page gives no grant command: choose the least-privileged role that covers the task, and grant it on the narrowest resource the role supports (this role entry does not list its lowest-level resources). To check whether a role can be granted on a specific resource narrower than the project, list the roles grantable on that resource with `gcloud iam list-grantable-roles RESOURCE`, where `RESOURCE` is the full resource name or URI (the command is covered by the gcp-foundation skill).

## Options / Props

### Permissions and the roles that contain them

| Permission | Roles |
|---|---|
| `ondemandscanning.operations.cancel` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/ondemandscanning.admin` |
| `ondemandscanning.operations.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/ondemandscanning.admin` |
| `ondemandscanning.operations.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/ondemandscanning.admin`, `roles/ondemandscanning.viewer`, `roles/iam.supportUser` |
| `ondemandscanning.operations.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/ondemandscanning.admin`, `roles/ondemandscanning.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `ondemandscanning.operations.wait` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/ondemandscanning.admin`, `roles/ondemandscanning.viewer`, `roles/iam.supportUser` |
| `ondemandscanning.scans.analyzePackages` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/ondemandscanning.admin` |
| `ondemandscanning.scans.listVulnerabilities` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/ondemandscanning.admin`, `roles/ondemandscanning.viewer`, `roles/iam.supportUser` |
| `ondemandscanning.scans.scan` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/ondemandscanning.admin` |

## Notes

- Roles and permissions of the `ondemandscanning` service from the IAM roles and permissions reference (retrieved 2026-11-14); role names, descriptions and permission lists are verbatim, regrouped per role. The `service.resource.*` group headings of the official page are omitted from the per-role lists and counts, because they are collapsible headings, not permissions.
- The permissions table lists role IDs only (role names and links are on the official page) and gives service agent roles as a count; service agent roles must not be granted to principals other than service agents.
- Source: https://docs.cloud.google.com/iam/docs/roles-permissions/ondemandscanning (CC BY 4.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
