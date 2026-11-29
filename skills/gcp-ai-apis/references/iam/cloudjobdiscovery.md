---
source: https://docs.cloud.google.com/iam/docs/roles-permissions/cloudjobdiscovery
---

# Talent Solution IAM roles and permissions

## Signature / Usage

Predefined roles of `cloudjobdiscovery` (role ID, description, included permissions) and, for each permission of this service, the roles that contain it. The permissions table covers only the permissions the official page lists for this service (the `cloudjobdiscovery.*` namespace). Roles can also include permissions of other services (for example `iam.serviceAccounts.list` in `roles/cloudjobdiscovery.admin`); those appear only in the per-role Permissions lists, so a permission missing from the table is not evidence that no role grants it.

### Roles

#### Cloud Talent Solution Admin (`roles/cloudjobdiscovery.admin`)

- Access to Cloud Talent Solution Self-Service Tools.
- Permissions (24): `cloudjobdiscovery.companies.create`, `cloudjobdiscovery.companies.delete`, `cloudjobdiscovery.companies.get`, `cloudjobdiscovery.companies.list`, `cloudjobdiscovery.companies.update`, `cloudjobdiscovery.events.create`, `cloudjobdiscovery.jobs.create`, `cloudjobdiscovery.jobs.delete`, `cloudjobdiscovery.jobs.get`, `cloudjobdiscovery.jobs.search`, `cloudjobdiscovery.jobs.update`, `cloudjobdiscovery.profiles.create`, `cloudjobdiscovery.profiles.delete`, `cloudjobdiscovery.profiles.get`, `cloudjobdiscovery.profiles.search`, `cloudjobdiscovery.profiles.update`, `cloudjobdiscovery.tenants.create`, `cloudjobdiscovery.tenants.delete`, `cloudjobdiscovery.tenants.get`, `cloudjobdiscovery.tenants.update`, `cloudjobdiscovery.tools.access`, `iam.serviceAccounts.list`, `resourcemanager.projects.get`, `resourcemanager.projects.list`

#### Cloud Talent Solution Viewer (`roles/cloudjobdiscovery.viewer`)

- Viewer role for Cloud Talent Solution.
- Permissions (9): `cloudjobdiscovery.companies.get`, `cloudjobdiscovery.companies.list`, `cloudjobdiscovery.jobs.get`, `cloudjobdiscovery.jobs.search`, `cloudjobdiscovery.profiles.get`, `cloudjobdiscovery.profiles.search`, `cloudjobdiscovery.tenants.get`, `resourcemanager.projects.get`, `resourcemanager.projects.list`

#### Cloud Talent Solution Job Editor (`roles/cloudjobdiscovery.jobsEditor`)

- Write access to all job data in Cloud Talent Solution.
- Permissions (17): `cloudjobdiscovery.companies.create`, `cloudjobdiscovery.companies.delete`, `cloudjobdiscovery.companies.get`, `cloudjobdiscovery.companies.list`, `cloudjobdiscovery.companies.update`, `cloudjobdiscovery.events.create`, `cloudjobdiscovery.jobs.create`, `cloudjobdiscovery.jobs.delete`, `cloudjobdiscovery.jobs.get`, `cloudjobdiscovery.jobs.search`, `cloudjobdiscovery.jobs.update`, `cloudjobdiscovery.tenants.create`, `cloudjobdiscovery.tenants.delete`, `cloudjobdiscovery.tenants.get`, `cloudjobdiscovery.tenants.update`, `resourcemanager.projects.get`, `resourcemanager.projects.list`

#### Cloud Talent Solution Job Viewer (`roles/cloudjobdiscovery.jobsViewer`)

- Read access to all job data in Cloud Talent Solution.
- Permissions (7): `cloudjobdiscovery.companies.get`, `cloudjobdiscovery.companies.list`, `cloudjobdiscovery.jobs.get`, `cloudjobdiscovery.jobs.search`, `cloudjobdiscovery.tenants.get`, `resourcemanager.projects.get`, `resourcemanager.projects.list`

#### Cloud Talent Solution Profile Editor (`roles/cloudjobdiscovery.profilesEditor`)

- Write access to all profile data in Cloud Talent Solution.
- Permissions (12): `cloudjobdiscovery.events.create`, `cloudjobdiscovery.profiles.create`, `cloudjobdiscovery.profiles.delete`, `cloudjobdiscovery.profiles.get`, `cloudjobdiscovery.profiles.search`, `cloudjobdiscovery.profiles.update`, `cloudjobdiscovery.tenants.create`, `cloudjobdiscovery.tenants.delete`, `cloudjobdiscovery.tenants.get`, `cloudjobdiscovery.tenants.update`, `resourcemanager.projects.get`, `resourcemanager.projects.list`

#### Cloud Talent Solution Profile Viewer (`roles/cloudjobdiscovery.profilesViewer`)

- Read access to all profile data in Cloud Talent Solution.
- Permissions (5): `cloudjobdiscovery.profiles.get`, `cloudjobdiscovery.profiles.search`, `cloudjobdiscovery.tenants.get`, `resourcemanager.projects.get`, `resourcemanager.projects.list`

### Example: inspect a role

Generated example (not in the official docs) describing the first role on this page; it reads the role definition and does not change any IAM policy:

```bash
gcloud iam roles describe roles/cloudjobdiscovery.admin
```

This page gives no grant command: choose the least-privileged role that covers the task, and grant it on the narrowest resource the role supports (this role entry does not list its lowest-level resources). To check whether a role can be granted on a specific resource narrower than the project, list the roles grantable on that resource with `gcloud iam list-grantable-roles RESOURCE`, where `RESOURCE` is the full resource name or URI (the command is covered by the gcp-foundation skill).

## Options / Props

### Permissions and the roles that contain them

| Permission | Roles |
|---|---|
| `cloudjobdiscovery.companies.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/cloudjobdiscovery.admin`, `roles/cloudjobdiscovery.jobsEditor` |
| `cloudjobdiscovery.companies.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/cloudjobdiscovery.admin`, `roles/cloudjobdiscovery.jobsEditor` |
| `cloudjobdiscovery.companies.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/cloudjobdiscovery.admin`, `roles/cloudjobdiscovery.viewer`, `roles/cloudjobdiscovery.jobsEditor`, `roles/cloudjobdiscovery.jobsViewer`, `roles/iam.supportUser` |
| `cloudjobdiscovery.companies.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/cloudjobdiscovery.admin`, `roles/cloudjobdiscovery.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/cloudjobdiscovery.jobsEditor`, `roles/cloudjobdiscovery.jobsViewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `cloudjobdiscovery.companies.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/cloudjobdiscovery.admin`, `roles/cloudjobdiscovery.jobsEditor` |
| `cloudjobdiscovery.events.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/cloudjobdiscovery.admin`, `roles/cloudjobdiscovery.jobsEditor`, `roles/cloudjobdiscovery.profilesEditor` |
| `cloudjobdiscovery.jobs.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/cloudjobdiscovery.admin`, `roles/cloudjobdiscovery.jobsEditor` |
| `cloudjobdiscovery.jobs.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/cloudjobdiscovery.admin`, `roles/cloudjobdiscovery.jobsEditor` |
| `cloudjobdiscovery.jobs.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/cloudjobdiscovery.admin`, `roles/cloudjobdiscovery.viewer`, `roles/cloudjobdiscovery.jobsEditor`, `roles/cloudjobdiscovery.jobsViewer`, `roles/iam.supportUser` |
| `cloudjobdiscovery.jobs.search` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/cloudjobdiscovery.admin`, `roles/cloudjobdiscovery.viewer`, `roles/cloudjobdiscovery.jobsEditor`, `roles/cloudjobdiscovery.jobsViewer`, `roles/iam.supportUser` |
| `cloudjobdiscovery.jobs.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/cloudjobdiscovery.admin`, `roles/cloudjobdiscovery.jobsEditor` |
| `cloudjobdiscovery.profiles.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/cloudjobdiscovery.admin`, `roles/cloudjobdiscovery.profilesEditor` |
| `cloudjobdiscovery.profiles.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/cloudjobdiscovery.admin`, `roles/cloudjobdiscovery.profilesEditor` |
| `cloudjobdiscovery.profiles.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/cloudjobdiscovery.admin`, `roles/cloudjobdiscovery.viewer`, `roles/cloudjobdiscovery.profilesEditor`, `roles/cloudjobdiscovery.profilesViewer`, `roles/iam.supportUser` |
| `cloudjobdiscovery.profiles.search` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/cloudjobdiscovery.admin`, `roles/cloudjobdiscovery.viewer`, `roles/cloudjobdiscovery.profilesEditor`, `roles/cloudjobdiscovery.profilesViewer`, `roles/iam.supportUser` |
| `cloudjobdiscovery.profiles.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/cloudjobdiscovery.admin`, `roles/cloudjobdiscovery.profilesEditor` |
| `cloudjobdiscovery.tenants.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/cloudjobdiscovery.admin`, `roles/cloudjobdiscovery.jobsEditor`, `roles/cloudjobdiscovery.profilesEditor` |
| `cloudjobdiscovery.tenants.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/cloudjobdiscovery.admin`, `roles/cloudjobdiscovery.jobsEditor`, `roles/cloudjobdiscovery.profilesEditor` |
| `cloudjobdiscovery.tenants.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/cloudjobdiscovery.admin`, `roles/cloudjobdiscovery.viewer`, `roles/cloudjobdiscovery.jobsEditor`, `roles/cloudjobdiscovery.jobsViewer`, `roles/cloudjobdiscovery.profilesEditor`, `roles/cloudjobdiscovery.profilesViewer`, `roles/iam.supportUser` |
| `cloudjobdiscovery.tenants.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/cloudjobdiscovery.admin`, `roles/cloudjobdiscovery.jobsEditor`, `roles/cloudjobdiscovery.profilesEditor` |
| `cloudjobdiscovery.tools.access` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/cloudjobdiscovery.admin` |

## Notes

- Roles and permissions of the `cloudjobdiscovery` service from the IAM roles and permissions reference (retrieved 2026-11-14); role names, descriptions and permission lists are verbatim, regrouped per role. The `service.resource.*` group headings of the official page are omitted from the per-role lists and counts, because they are collapsible headings, not permissions.
- The permissions table lists role IDs only (role names and links are on the official page) and gives service agent roles as a count; service agent roles must not be granted to principals other than service agents.
- Source: https://docs.cloud.google.com/iam/docs/roles-permissions/cloudjobdiscovery (CC BY 4.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
