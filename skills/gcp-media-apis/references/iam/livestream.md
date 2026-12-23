---
source: https://docs.cloud.google.com/iam/docs/roles-permissions/livestream
---

# Live Stream IAM roles and permissions

## Signature / Usage

Predefined roles of `livestream` (role ID, description, included permissions) and, for each permission of this service, the roles that contain it. The permissions table covers only the permissions the official page lists for this service (the `livestream.*` namespace). Roles can also include permissions of other services (for example `resourcemanager.projects.get` in `roles/livestream.admin`); those appear only in the per-role Permissions lists, so a permission missing from the table is not evidence that no role grants it.

### Roles

#### Live Stream Admin (`roles/livestream.admin`)

- Admin role for livestream
- Permissions (51): `livestream.assets.create`, `livestream.assets.delete`, `livestream.assets.get`, `livestream.assets.list`, `livestream.channels.create`, `livestream.channels.createTagBinding`, `livestream.channels.delete`, `livestream.channels.deleteTagBinding`, `livestream.channels.get`, `livestream.channels.list`, `livestream.channels.listEffectiveTags`, `livestream.channels.listTagBindings`, `livestream.channels.start`, `livestream.channels.stop`, `livestream.channels.update`, `livestream.clips.create`, `livestream.clips.delete`, `livestream.clips.get`, `livestream.clips.list`, `livestream.dvrSessions.create`, `livestream.dvrSessions.delete`, `livestream.dvrSessions.get`, `livestream.dvrSessions.list`, `livestream.dvrSessions.update`, `livestream.events.create`, `livestream.events.delete`, `livestream.events.get`, `livestream.events.list`, `livestream.inputs.create`, `livestream.inputs.createTagBinding`, `livestream.inputs.delete`, `livestream.inputs.deleteTagBinding`, `livestream.inputs.get`, `livestream.inputs.list`, `livestream.inputs.listEffectiveTags`, `livestream.inputs.listTagBindings`, `livestream.inputs.update`, `livestream.locations.get`, `livestream.locations.list`, `livestream.operations.cancel`, `livestream.operations.delete`, `livestream.operations.get`, `livestream.operations.list`, `livestream.pools.createTagBinding`, `livestream.pools.deleteTagBinding`, `livestream.pools.get`, `livestream.pools.listEffectiveTags`, `livestream.pools.listTagBindings`, `livestream.pools.update`, `resourcemanager.projects.get`, `resourcemanager.projects.list`

#### Live Stream Editor (`roles/livestream.editor`)

- Full access to Live Stream resources.
- Permissions (51): `livestream.assets.create`, `livestream.assets.delete`, `livestream.assets.get`, `livestream.assets.list`, `livestream.channels.create`, `livestream.channels.createTagBinding`, `livestream.channels.delete`, `livestream.channels.deleteTagBinding`, `livestream.channels.get`, `livestream.channels.list`, `livestream.channels.listEffectiveTags`, `livestream.channels.listTagBindings`, `livestream.channels.start`, `livestream.channels.stop`, `livestream.channels.update`, `livestream.clips.create`, `livestream.clips.delete`, `livestream.clips.get`, `livestream.clips.list`, `livestream.dvrSessions.create`, `livestream.dvrSessions.delete`, `livestream.dvrSessions.get`, `livestream.dvrSessions.list`, `livestream.dvrSessions.update`, `livestream.events.create`, `livestream.events.delete`, `livestream.events.get`, `livestream.events.list`, `livestream.inputs.create`, `livestream.inputs.createTagBinding`, `livestream.inputs.delete`, `livestream.inputs.deleteTagBinding`, `livestream.inputs.get`, `livestream.inputs.list`, `livestream.inputs.listEffectiveTags`, `livestream.inputs.listTagBindings`, `livestream.inputs.update`, `livestream.locations.get`, `livestream.locations.list`, `livestream.operations.cancel`, `livestream.operations.delete`, `livestream.operations.get`, `livestream.operations.list`, `livestream.pools.createTagBinding`, `livestream.pools.deleteTagBinding`, `livestream.pools.get`, `livestream.pools.listEffectiveTags`, `livestream.pools.listTagBindings`, `livestream.pools.update`, `resourcemanager.projects.get`, `resourcemanager.projects.list`

#### Live Stream Viewer (`roles/livestream.viewer`)

- Read access to Live Stream resources.
- Permissions (25): `livestream.assets.get`, `livestream.assets.list`, `livestream.channels.get`, `livestream.channels.list`, `livestream.channels.listEffectiveTags`, `livestream.channels.listTagBindings`, `livestream.clips.get`, `livestream.clips.list`, `livestream.dvrSessions.get`, `livestream.dvrSessions.list`, `livestream.events.get`, `livestream.events.list`, `livestream.inputs.get`, `livestream.inputs.list`, `livestream.inputs.listEffectiveTags`, `livestream.inputs.listTagBindings`, `livestream.locations.get`, `livestream.locations.list`, `livestream.operations.get`, `livestream.operations.list`, `livestream.pools.get`, `livestream.pools.listEffectiveTags`, `livestream.pools.listTagBindings`, `resourcemanager.projects.get`, `resourcemanager.projects.list`

#### Live Stream Service Agent (`roles/livestream.serviceAgent`)

- Uploads media files to customer Cloud Storage buckets.
- **Warning:** Do not grant service agent roles to any principals except service agents (https://docs.cloud.google.com/iam/docs/service-agents).
- Permissions (5): `storage.objects.create`, `storage.objects.delete`, `storage.objects.get`, `storage.objects.list`, `storage.objects.update`

### Example: inspect a role

Generated example (not in the official docs) describing the first role on this page; it reads the role definition and does not change any IAM policy:

```bash
gcloud iam roles describe roles/livestream.admin
```

This page gives no grant command: choose the least-privileged role that covers the task, and grant it on the narrowest resource the role supports (this role entry does not list its lowest-level resources). To check whether a role can be granted on a specific resource narrower than the project, list the roles grantable on that resource with `gcloud iam list-grantable-roles RESOURCE`, where `RESOURCE` is the full resource name or URI (the command is covered by the gcp-foundation skill).

## Options / Props

### Permissions and the roles that contain them

| Permission | Roles |
|---|---|
| `livestream.assets.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/livestream.admin`, `roles/livestream.editor` |
| `livestream.assets.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/livestream.admin`, `roles/livestream.editor` |
| `livestream.assets.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/livestream.admin`, `roles/livestream.editor`, `roles/livestream.viewer`, `roles/iam.supportUser` |
| `livestream.assets.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/livestream.admin`, `roles/livestream.editor`, `roles/livestream.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `livestream.channels.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/livestream.admin`, `roles/livestream.editor` |
| `livestream.channels.createTagBinding` | `roles/admin`, `roles/owner`, `roles/livestream.admin`, `roles/livestream.editor`, `roles/resourcemanager.tagUser`, `roles/dlp.orgdriver`, `roles/dlp.projectdriver` |
| `livestream.channels.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/livestream.admin`, `roles/livestream.editor` |
| `livestream.channels.deleteTagBinding` | `roles/admin`, `roles/owner`, `roles/livestream.admin`, `roles/livestream.editor`, `roles/resourcemanager.tagUser`, `roles/dlp.orgdriver`, `roles/dlp.projectdriver` |
| `livestream.channels.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/livestream.admin`, `roles/livestream.editor`, `roles/livestream.viewer`, `roles/iam.supportUser` |
| `livestream.channels.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/livestream.admin`, `roles/livestream.editor`, `roles/livestream.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser`, `roles/wiz.cloudInventoryViewer` |
| `livestream.channels.listEffectiveTags` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/livestream.admin`, `roles/livestream.editor`, `roles/livestream.viewer`, `roles/resourcemanager.tagUser`, `roles/resourcemanager.tagViewer`, `roles/dlp.orgdriver`, `roles/dlp.projectdriver`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `livestream.channels.listTagBindings` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/livestream.admin`, `roles/livestream.editor`, `roles/livestream.viewer`, `roles/resourcemanager.tagUser`, `roles/resourcemanager.tagViewer`, `roles/dlp.orgdriver`, `roles/dlp.projectdriver`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `livestream.channels.start` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/livestream.admin`, `roles/livestream.editor` |
| `livestream.channels.stop` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/livestream.admin`, `roles/livestream.editor` |
| `livestream.channels.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/livestream.admin`, `roles/livestream.editor` |
| `livestream.clips.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/livestream.admin`, `roles/livestream.editor` |
| `livestream.clips.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/livestream.admin`, `roles/livestream.editor` |
| `livestream.clips.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/livestream.admin`, `roles/livestream.editor`, `roles/livestream.viewer`, `roles/iam.supportUser` |
| `livestream.clips.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/livestream.admin`, `roles/livestream.editor`, `roles/livestream.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `livestream.dvrSessions.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/livestream.admin`, `roles/livestream.editor` |
| `livestream.dvrSessions.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/livestream.admin`, `roles/livestream.editor` |
| `livestream.dvrSessions.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/livestream.admin`, `roles/livestream.editor`, `roles/livestream.viewer`, `roles/iam.supportUser` |
| `livestream.dvrSessions.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/livestream.admin`, `roles/livestream.editor`, `roles/livestream.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `livestream.dvrSessions.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/livestream.admin`, `roles/livestream.editor` |
| `livestream.events.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/livestream.admin`, `roles/livestream.editor` |
| `livestream.events.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/livestream.admin`, `roles/livestream.editor` |
| `livestream.events.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/livestream.admin`, `roles/livestream.editor`, `roles/livestream.viewer`, `roles/iam.supportUser` |
| `livestream.events.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/livestream.admin`, `roles/livestream.editor`, `roles/livestream.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `livestream.inputs.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/livestream.admin`, `roles/livestream.editor` |
| `livestream.inputs.createTagBinding` | `roles/admin`, `roles/owner`, `roles/livestream.admin`, `roles/livestream.editor`, `roles/resourcemanager.tagUser`, `roles/dlp.orgdriver`, `roles/dlp.projectdriver` |
| `livestream.inputs.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/livestream.admin`, `roles/livestream.editor` |
| `livestream.inputs.deleteTagBinding` | `roles/admin`, `roles/owner`, `roles/livestream.admin`, `roles/livestream.editor`, `roles/resourcemanager.tagUser`, `roles/dlp.orgdriver`, `roles/dlp.projectdriver` |
| `livestream.inputs.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/livestream.admin`, `roles/livestream.editor`, `roles/livestream.viewer`, `roles/iam.supportUser` |
| `livestream.inputs.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/livestream.admin`, `roles/livestream.editor`, `roles/livestream.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser`, `roles/wiz.cloudInventoryViewer` |
| `livestream.inputs.listEffectiveTags` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/livestream.admin`, `roles/livestream.editor`, `roles/livestream.viewer`, `roles/resourcemanager.tagUser`, `roles/resourcemanager.tagViewer`, `roles/dlp.orgdriver`, `roles/dlp.projectdriver`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `livestream.inputs.listTagBindings` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/livestream.admin`, `roles/livestream.editor`, `roles/livestream.viewer`, `roles/resourcemanager.tagUser`, `roles/resourcemanager.tagViewer`, `roles/dlp.orgdriver`, `roles/dlp.projectdriver`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `livestream.inputs.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/livestream.admin`, `roles/livestream.editor` |
| `livestream.locations.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/livestream.admin`, `roles/livestream.editor`, `roles/livestream.viewer`, `roles/iam.supportUser` |
| `livestream.locations.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/livestream.admin`, `roles/livestream.editor`, `roles/livestream.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser`, `roles/wiz.cloudInventoryViewer` |
| `livestream.operations.cancel` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/livestream.admin`, `roles/livestream.editor` |
| `livestream.operations.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/livestream.admin`, `roles/livestream.editor` |
| `livestream.operations.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/livestream.admin`, `roles/livestream.editor`, `roles/livestream.viewer`, `roles/iam.supportUser` |
| `livestream.operations.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/livestream.admin`, `roles/livestream.editor`, `roles/livestream.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `livestream.pools.createTagBinding` | `roles/admin`, `roles/owner`, `roles/livestream.admin`, `roles/livestream.editor`, `roles/resourcemanager.tagUser`, `roles/dlp.orgdriver`, `roles/dlp.projectdriver` |
| `livestream.pools.deleteTagBinding` | `roles/admin`, `roles/owner`, `roles/livestream.admin`, `roles/livestream.editor`, `roles/resourcemanager.tagUser`, `roles/dlp.orgdriver`, `roles/dlp.projectdriver` |
| `livestream.pools.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/livestream.admin`, `roles/livestream.editor`, `roles/livestream.viewer`, `roles/iam.supportUser` |
| `livestream.pools.listEffectiveTags` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/livestream.admin`, `roles/livestream.editor`, `roles/livestream.viewer`, `roles/resourcemanager.tagUser`, `roles/resourcemanager.tagViewer`, `roles/dlp.orgdriver`, `roles/dlp.projectdriver`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `livestream.pools.listTagBindings` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/livestream.admin`, `roles/livestream.editor`, `roles/livestream.viewer`, `roles/resourcemanager.tagUser`, `roles/resourcemanager.tagViewer`, `roles/dlp.orgdriver`, `roles/dlp.projectdriver`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `livestream.pools.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/livestream.admin`, `roles/livestream.editor` |

## Notes

- Roles and permissions of the `livestream` service from the IAM roles and permissions reference (retrieved 2026-12-23); role names, descriptions and permission lists are verbatim, regrouped per role. The `service.resource.*` group headings of the official page are omitted from the per-role lists and counts, because they are collapsible headings, not permissions.
- The permissions table lists role IDs only (role names and links are on the official page) and gives service agent roles as a count; service agent roles must not be granted to principals other than service agents.
- Source: https://docs.cloud.google.com/iam/docs/roles-permissions/livestream (CC BY 4.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
