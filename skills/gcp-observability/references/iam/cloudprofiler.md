---
source: https://docs.cloud.google.com/iam/docs/roles-permissions/cloudprofiler
---

# Cloud Profiler IAM roles and permissions

## Signature / Usage

Predefined roles of `cloudprofiler` (role ID, description, included permissions) and, for each permission of this service, the roles that contain it. The permissions table covers only the permissions the official page lists for this service (the `cloudprofiler.*` namespace). Roles can also include permissions of other services (for example `resourcemanager.projects.get` in `roles/cloudprofiler.admin`); those appear only in the per-role Permissions lists, so a permission missing from the table is not evidence that no role grants it.

### Roles

#### Cloud Profiler Admin (`roles/cloudprofiler.admin`)

- Admin role for Cloud Profiler
- Permissions (5): `cloudprofiler.profiles.create`, `cloudprofiler.profiles.list`, `cloudprofiler.profiles.update`, `resourcemanager.projects.get`, `resourcemanager.projects.list`

#### Cloud Profiler Viewer (`roles/cloudprofiler.viewer`)

- Viewer role for Cloud Profiler
- Permissions (3): `cloudprofiler.profiles.list`, `resourcemanager.projects.get`, `resourcemanager.projects.list`

#### Cloud Profiler Agent (`roles/cloudprofiler.agent`)

- Cloud Profiler agents are allowed to register and provide the profiling data.
- Permissions (2): `cloudprofiler.profiles.create`, `cloudprofiler.profiles.update`

#### Cloud Profiler User (`roles/cloudprofiler.user`)

- Cloud Profiler users are allowed to query and view the profiling data.
- Permissions (16): `cloudprofiler.profiles.list`, `resourcemanager.projects.get`, `resourcemanager.projects.list`, `serviceusage.catalogs.listMembers`, `serviceusage.consumerpolicy.analyze`, `serviceusage.consumerpolicy.get`, `serviceusage.effectivepolicy.get`, `serviceusage.groups.list`, `serviceusage.groups.listExpandedMembers`, `serviceusage.groups.listMembers`, `serviceusage.quotas.get`, `serviceusage.services.get`, `serviceusage.services.list`, `serviceusage.services.listApis`, `serviceusage.services.listDependentServices`, `serviceusage.values.test`

### Example: inspect a role

Generated example (not in the official docs) describing the first role on this page; it reads the role definition and does not change any IAM policy:

```bash
gcloud iam roles describe roles/cloudprofiler.admin
```

This page gives no grant command: choose the least-privileged role that covers the task, and grant it on the narrowest resource the role supports (the role entries on this page do not list their lowest-level resources). To check whether a role can be granted on a specific resource narrower than the project, list the roles grantable on that resource with `gcloud iam list-grantable-roles RESOURCE`, where `RESOURCE` is the full resource name or URI (the command is covered by the gcp-foundation skill).

## Options / Props

### Permissions and the roles that contain them

| Permission | Roles |
|---|---|
| `cloudprofiler.profiles.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/cloudprofiler.admin`, `roles/cloudprofiler.agent`, `roles/dataproc.worker` |
| `cloudprofiler.profiles.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/cloudprofiler.admin`, `roles/cloudprofiler.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/cloudprofiler.user`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `cloudprofiler.profiles.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/cloudprofiler.admin`, `roles/cloudprofiler.agent`, `roles/dataproc.worker` |

## Notes

- Roles and permissions of the `cloudprofiler` service from the IAM roles and permissions reference (retrieved 2026-11-14); role names, descriptions and permission lists are verbatim, regrouped per role. The `service.resource.*` group headings of the official page are omitted from the per-role lists and counts, because they are collapsible headings, not permissions.
- The permissions table lists role IDs only (role names and links are on the official page) and gives service agent roles as a count; service agent roles must not be granted to principals other than service agents.
- Source: https://docs.cloud.google.com/iam/docs/roles-permissions/cloudprofiler (CC BY 4.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
