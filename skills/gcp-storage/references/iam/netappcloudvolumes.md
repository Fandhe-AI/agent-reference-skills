---
source: https://docs.cloud.google.com/iam/docs/roles-permissions/netappcloudvolumes
---

# NetApp Cloud Volumes Service IAM roles and permissions

## Signature / Usage

Predefined roles of `netappcloudvolumes` (role ID, description, included permissions) and, for each permission of this service, the roles that contain it. The permissions table covers only the permissions the official page lists for this service (the `cloudvolumesgcp-api.*` namespace). Roles can also include permissions of other services (for example `resourcemanager.projects.get` in `roles/netappcloudvolumes.admin`); those appear only in the per-role Permissions lists, so a permission missing from the table is not evidence that no role grants it.

### Roles

#### NetApp Cloud Volumes Admin (`roles/netappcloudvolumes.admin`)

- Launch stage: Beta
- This role is managed by NetApp, not Google.
- Permissions (32): `cloudvolumesgcp-api.netapp.com/*`, `cloudvolumesgcp-api.netapp.com/activeDirectories.create`, `cloudvolumesgcp-api.netapp.com/activeDirectories.delete`, `cloudvolumesgcp-api.netapp.com/activeDirectories.get`, `cloudvolumesgcp-api.netapp.com/activeDirectories.list`, `cloudvolumesgcp-api.netapp.com/activeDirectories.update`, `cloudvolumesgcp-api.netapp.com/ipRanges.list`, `cloudvolumesgcp-api.netapp.com/jobs.get`, `cloudvolumesgcp-api.netapp.com/jobs.list`, `cloudvolumesgcp-api.netapp.com/regions.list`, `cloudvolumesgcp-api.netapp.com/serviceLevels.list`, `cloudvolumesgcp-api.netapp.com/snapshots.create`, `cloudvolumesgcp-api.netapp.com/snapshots.delete`, `cloudvolumesgcp-api.netapp.com/snapshots.get`, `cloudvolumesgcp-api.netapp.com/snapshots.list`, `cloudvolumesgcp-api.netapp.com/snapshots.update`, `cloudvolumesgcp-api.netapp.com/volumereplication.authorize`, `cloudvolumesgcp-api.netapp.com/volumereplication.break`, `cloudvolumesgcp-api.netapp.com/volumereplication.create`, `cloudvolumesgcp-api.netapp.com/volumereplication.delete`, `cloudvolumesgcp-api.netapp.com/volumereplication.get`, `cloudvolumesgcp-api.netapp.com/volumereplication.list`, `cloudvolumesgcp-api.netapp.com/volumereplication.release`, `cloudvolumesgcp-api.netapp.com/volumereplication.resync`, `cloudvolumesgcp-api.netapp.com/volumereplication.update`, `cloudvolumesgcp-api.netapp.com/volumes.create`, `cloudvolumesgcp-api.netapp.com/volumes.delete`, `cloudvolumesgcp-api.netapp.com/volumes.get`, `cloudvolumesgcp-api.netapp.com/volumes.list`, `cloudvolumesgcp-api.netapp.com/volumes.update`, `resourcemanager.projects.get`, `resourcemanager.projects.list`

#### NetApp Cloud Volumes Viewer (`roles/netappcloudvolumes.viewer`)

- Launch stage: Beta
- This role is managed by NetApp, not Google.
- Permissions (13): `cloudvolumesgcp-api.netapp.com/activeDirectories.get`, `cloudvolumesgcp-api.netapp.com/activeDirectories.list`, `cloudvolumesgcp-api.netapp.com/ipRanges.list`, `cloudvolumesgcp-api.netapp.com/jobs.get`, `cloudvolumesgcp-api.netapp.com/jobs.list`, `cloudvolumesgcp-api.netapp.com/regions.list`, `cloudvolumesgcp-api.netapp.com/serviceLevels.list`, `cloudvolumesgcp-api.netapp.com/snapshots.get`, `cloudvolumesgcp-api.netapp.com/snapshots.list`, `cloudvolumesgcp-api.netapp.com/volumes.get`, `cloudvolumesgcp-api.netapp.com/volumes.list`, `resourcemanager.projects.get`, `resourcemanager.projects.list`

### Example: inspect a role

Generated example (not in the official docs) describing the first role on this page; it reads the role definition and does not change any IAM policy:

```bash
gcloud iam roles describe roles/netappcloudvolumes.admin
```

This page gives no grant command: choose the least-privileged role that covers the task, and grant it on the narrowest resource the role supports (this role entry does not list its lowest-level resources). To check whether a role can be granted on a specific resource narrower than the project, list the roles grantable on that resource with `gcloud iam list-grantable-roles RESOURCE`, where `RESOURCE` is the full resource name or URI (the command is covered by the gcp-foundation skill).

## Options / Props

### Permissions and the roles that contain them

| Permission | Roles |
|---|---|
| `cloudvolumesgcp-api.netapp.com/activeDirectories.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/netappcloudvolumes.admin` |
| `cloudvolumesgcp-api.netapp.com/activeDirectories.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/netappcloudvolumes.admin` |
| `cloudvolumesgcp-api.netapp.com/activeDirectories.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/netappcloudvolumes.admin`, `roles/netappcloudvolumes.viewer`, `roles/iam.supportUser` |
| `cloudvolumesgcp-api.netapp.com/activeDirectories.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/netappcloudvolumes.admin`, `roles/netappcloudvolumes.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `cloudvolumesgcp-api.netapp.com/activeDirectories.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/netappcloudvolumes.admin` |
| `cloudvolumesgcp-api.netapp.com/ipRanges.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/netappcloudvolumes.admin`, `roles/netappcloudvolumes.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `cloudvolumesgcp-api.netapp.com/jobs.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/netappcloudvolumes.admin`, `roles/netappcloudvolumes.viewer`, `roles/iam.supportUser` |
| `cloudvolumesgcp-api.netapp.com/jobs.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/netappcloudvolumes.admin`, `roles/netappcloudvolumes.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `cloudvolumesgcp-api.netapp.com/regions.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/netappcloudvolumes.admin`, `roles/netappcloudvolumes.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `cloudvolumesgcp-api.netapp.com/serviceLevels.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/netappcloudvolumes.admin`, `roles/netappcloudvolumes.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `cloudvolumesgcp-api.netapp.com/snapshots.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/netappcloudvolumes.admin` |
| `cloudvolumesgcp-api.netapp.com/snapshots.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/netappcloudvolumes.admin` |
| `cloudvolumesgcp-api.netapp.com/snapshots.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/netappcloudvolumes.admin`, `roles/netappcloudvolumes.viewer`, `roles/iam.supportUser` |
| `cloudvolumesgcp-api.netapp.com/snapshots.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/netappcloudvolumes.admin`, `roles/netappcloudvolumes.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `cloudvolumesgcp-api.netapp.com/snapshots.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/netappcloudvolumes.admin` |
| `cloudvolumesgcp-api.netapp.com/volumereplication.authorize` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/netappcloudvolumes.admin` |
| `cloudvolumesgcp-api.netapp.com/volumereplication.break` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/netappcloudvolumes.admin` |
| `cloudvolumesgcp-api.netapp.com/volumereplication.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/netappcloudvolumes.admin` |
| `cloudvolumesgcp-api.netapp.com/volumereplication.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/netappcloudvolumes.admin` |
| `cloudvolumesgcp-api.netapp.com/volumereplication.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/netappcloudvolumes.admin`, `roles/iam.supportUser` |
| `cloudvolumesgcp-api.netapp.com/volumereplication.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/netappcloudvolumes.admin`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `cloudvolumesgcp-api.netapp.com/volumereplication.release` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/netappcloudvolumes.admin` |
| `cloudvolumesgcp-api.netapp.com/volumereplication.resync` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/netappcloudvolumes.admin` |
| `cloudvolumesgcp-api.netapp.com/volumereplication.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/netappcloudvolumes.admin` |
| `cloudvolumesgcp-api.netapp.com/volumes.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/netappcloudvolumes.admin` |
| `cloudvolumesgcp-api.netapp.com/volumes.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/netappcloudvolumes.admin` |
| `cloudvolumesgcp-api.netapp.com/volumes.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/netappcloudvolumes.admin`, `roles/netappcloudvolumes.viewer`, `roles/iam.supportUser` |
| `cloudvolumesgcp-api.netapp.com/volumes.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/netappcloudvolumes.admin`, `roles/netappcloudvolumes.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `cloudvolumesgcp-api.netapp.com/volumes.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/netappcloudvolumes.admin` |

## Notes

- Roles and permissions of the `netappcloudvolumes` service from the IAM roles and permissions reference (retrieved 2026-11-14); role names, descriptions and permission lists are verbatim, regrouped per role. The `service.resource.*` group headings of the official page are omitted from the per-role lists and counts, because they are collapsible headings, not permissions.
- The permissions table lists role IDs only (role names and links are on the official page) and gives service agent roles as a count; service agent roles must not be granted to principals other than service agents.
- Source: https://docs.cloud.google.com/iam/docs/roles-permissions/netappcloudvolumes (CC BY 4.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
