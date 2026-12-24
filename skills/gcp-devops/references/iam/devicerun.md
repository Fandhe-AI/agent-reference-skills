---
source: https://docs.cloud.google.com/iam/docs/roles-permissions/devicerun
---

# Device Run IAM roles and permissions

## Signature / Usage

Predefined roles of `devicerun` (role ID, description, included permissions) and, for each permission of this service, the roles that contain it. The permissions table covers only the permissions the official page lists for this service (the `devicerun.*` namespace). Roles can also include permissions of other services (for example `cloudtestservice.environmentcatalog.get` in `roles/devicerun.admin`); those appear only in the per-role Permissions lists, so a permission missing from the table is not evidence that no role grants it.

### Roles

#### Device Run Admin (`roles/devicerun.admin`)

- Launch stage: Beta
- Full access to Device Run resources.
- Permissions (23): `cloudtestservice.environmentcatalog.get`, `devicerun.devices.get`, `devicerun.devices.list`, `devicerun.locations.get`, `devicerun.locations.list`, `devicerun.operations.cancel`, `devicerun.operations.delete`, `devicerun.operations.get`, `devicerun.operations.list`, `devicerun.sessions.create`, `devicerun.sessions.delete`, `devicerun.sessions.get`, `devicerun.sessions.list`, `devicerun.softwareVersions.get`, `devicerun.softwareVersions.list`, `devicestreaming.deviceSessions.cancel`, `devicestreaming.deviceSessions.create`, `devicestreaming.deviceSessions.get`, `devicestreaming.deviceSessions.list`, `devicestreaming.deviceSessions.update`, `devicestreaming.deviceSessions.use`, `resourcemanager.projects.get`, `resourcemanager.projects.list`

#### Device Run Viewer (`roles/devicerun.viewer`)

- Launch stage: Beta
- Readonly access to Device Run resources.
- Permissions (15): `cloudtestservice.environmentcatalog.get`, `devicerun.devices.get`, `devicerun.devices.list`, `devicerun.locations.get`, `devicerun.locations.list`, `devicerun.operations.get`, `devicerun.operations.list`, `devicerun.sessions.get`, `devicerun.sessions.list`, `devicerun.softwareVersions.get`, `devicerun.softwareVersions.list`, `devicestreaming.deviceSessions.get`, `devicestreaming.deviceSessions.list`, `resourcemanager.projects.get`, `resourcemanager.projects.list`

#### Device Run Service Agent (`roles/devicerun.serviceAgent`)

- Grants Device Run Service Agent permissions required to manage resources in the consumer project.
- **Warning:** Do not grant service agent roles to any principals except service agents (https://docs.cloud.google.com/iam/docs/service-agents).
- Permissions (7): `pubsub.topics.publish`, `storage.buckets.create`, `storage.buckets.get`, `storage.buckets.list`, `storage.objects.create`, `storage.objects.delete`, `storage.objects.get`

### Example: inspect a role

Generated example (not in the official docs) describing the first role on this page; it reads the role definition and does not change any IAM policy:

```bash
gcloud iam roles describe roles/devicerun.admin
```

This page gives no grant command: choose the least-privileged role that covers the task, and grant it on the narrowest resource the role supports (the role entries on this page do not list their lowest-level resources). To check whether a role can be granted on a specific resource narrower than the project, list the roles grantable on that resource with `gcloud iam list-grantable-roles RESOURCE`, where `RESOURCE` is the full resource name or URI (the command is covered by the gcp-foundation skill).

## Options / Props

### Permissions and the roles that contain them

| Permission | Roles |
|---|---|
| `devicerun.devices.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/devicerun.admin`, `roles/devicerun.viewer`, `roles/iam.supportUser` |
| `devicerun.devices.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/devicerun.admin`, `roles/devicerun.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `devicerun.locations.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/devicerun.admin`, `roles/devicerun.viewer`, `roles/iam.supportUser` |
| `devicerun.locations.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/devicerun.admin`, `roles/devicerun.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `devicerun.operations.cancel` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/devicerun.admin` |
| `devicerun.operations.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/devicerun.admin` |
| `devicerun.operations.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/devicerun.admin`, `roles/devicerun.viewer`, `roles/iam.supportUser` |
| `devicerun.operations.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/devicerun.admin`, `roles/devicerun.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `devicerun.sessions.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/devicerun.admin` |
| `devicerun.sessions.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/devicerun.admin` |
| `devicerun.sessions.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/devicerun.admin`, `roles/devicerun.viewer`, `roles/iam.supportUser` |
| `devicerun.sessions.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/devicerun.admin`, `roles/devicerun.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `devicerun.softwareVersions.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/devicerun.admin`, `roles/devicerun.viewer`, `roles/iam.supportUser` |
| `devicerun.softwareVersions.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/devicerun.admin`, `roles/devicerun.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |

## Notes

- Roles and permissions of the `devicerun` service from the IAM roles and permissions reference (retrieved 2026-12-23); role names, descriptions and permission lists are verbatim, regrouped per role. The `service.resource.*` group headings of the official page are omitted from the per-role lists and counts, because they are collapsible headings, not permissions.
- The permissions table lists role IDs only (role names and links are on the official page) and gives service agent roles as a count; service agent roles must not be granted to principals other than service agents.
- Source: https://docs.cloud.google.com/iam/docs/roles-permissions/devicerun (CC BY 4.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
