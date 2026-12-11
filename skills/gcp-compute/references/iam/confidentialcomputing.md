---
source: https://docs.cloud.google.com/iam/docs/roles-permissions/confidentialcomputing
---

# Confidential Computing IAM roles and permissions

## Signature / Usage

Predefined roles of `confidentialcomputing` (role ID, description, included permissions) and, for each permission of this service, the roles that contain it. The permissions table covers only the permissions the official page lists for this service (the `confidentialcomputing.*` namespace). Roles can also include permissions of other services (for example `resourcemanager.projects.get` in `roles/confidentialcomputing.admin`); those appear only in the per-role Permissions lists, so a permission missing from the table is not evidence that no role grants it.

### Roles

#### Confidentialcomputing Admin (`roles/confidentialcomputing.admin`)

- Admin role for confidentialcomputing
- Permissions (7): `confidentialcomputing.challenges.create`, `confidentialcomputing.challenges.verify`, `confidentialcomputing.challenges.verifygke`, `confidentialcomputing.locations.get`, `confidentialcomputing.locations.list`, `resourcemanager.projects.get`, `resourcemanager.projects.list`

#### Confidentialcomputing Viewer (`roles/confidentialcomputing.viewer`)

- Viewer role for confidentialcomputing
- Permissions (4): `confidentialcomputing.locations.get`, `confidentialcomputing.locations.list`, `resourcemanager.projects.get`, `resourcemanager.projects.list`

#### Confidential GKE Workload User (`roles/confidentialcomputing.gkeWorkloadUser`)

- Grants the ability to generate a GKE attestation token and run a workload in a GKE cluster.
- Permissions (5): `confidentialcomputing.challenges.create`, `confidentialcomputing.challenges.verifygke`, `confidentialcomputing.locations.get`, `confidentialcomputing.locations.list`, `logging.logEntries.create`

#### Confidential Space Workload User (`roles/confidentialcomputing.workloadUser`)

- Grants the ability to generate an attestation token and run a workload in a VM. Intended for service accounts that run on Confidential Space VMs.
- Permissions (5): `confidentialcomputing.challenges.create`, `confidentialcomputing.challenges.verify`, `confidentialcomputing.locations.get`, `confidentialcomputing.locations.list`, `logging.logEntries.create`

### Example: inspect a role

Generated example (not in the official docs) describing the first role on this page; it reads the role definition and does not change any IAM policy:

```bash
gcloud iam roles describe roles/confidentialcomputing.admin
```

This page gives no grant command: choose the least-privileged role that covers the task, and grant it on the narrowest resource the role supports (this role entry does not list its lowest-level resources). To check whether a role can be granted on a specific resource narrower than the project, list the roles grantable on that resource with `gcloud iam list-grantable-roles RESOURCE`, where `RESOURCE` is the full resource name or URI (the command is covered by the gcp-foundation skill).

## Options / Props

### Permissions and the roles that contain them

| Permission | Roles |
|---|---|
| `confidentialcomputing.challenges.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/confidentialcomputing.admin`, `roles/confidentialcomputing.gkeWorkloadUser`, `roles/confidentialcomputing.workloadUser` |
| `confidentialcomputing.challenges.verify` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/confidentialcomputing.admin`, `roles/confidentialcomputing.workloadUser` |
| `confidentialcomputing.challenges.verifygke` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/confidentialcomputing.admin`, `roles/confidentialcomputing.gkeWorkloadUser` |
| `confidentialcomputing.locations.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/confidentialcomputing.admin`, `roles/confidentialcomputing.viewer`, `roles/confidentialcomputing.gkeWorkloadUser`, `roles/confidentialcomputing.workloadUser`, `roles/iam.supportUser` |
| `confidentialcomputing.locations.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/confidentialcomputing.admin`, `roles/confidentialcomputing.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/confidentialcomputing.gkeWorkloadUser`, `roles/confidentialcomputing.workloadUser`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |

## Notes

- Roles and permissions of the `confidentialcomputing` service from the IAM roles and permissions reference (retrieved 2026-11-14); role names, descriptions and permission lists are verbatim, regrouped per role. The `service.resource.*` group headings of the official page are omitted from the per-role lists and counts, because they are collapsible headings, not permissions.
- The permissions table lists role IDs only (role names and links are on the official page) and gives service agent roles as a count; service agent roles must not be granted to principals other than service agents.
- Source: https://docs.cloud.google.com/iam/docs/roles-permissions/confidentialcomputing (CC BY 4.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
