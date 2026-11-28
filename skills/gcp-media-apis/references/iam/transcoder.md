---
source: https://docs.cloud.google.com/iam/docs/roles-permissions/transcoder
---

# Transcoder API IAM roles and permissions

## Signature / Usage

Predefined roles of `transcoder` (role ID, description, included permissions) and, for each permission of this service, the roles that contain it. The permissions table covers only the permissions the official page lists for this service (the `transcoder.*` namespace). Roles can also include permissions of other services (for example `resourcemanager.projects.get` in `roles/transcoder.admin`); those appear only in the per-role Permissions lists, so a permission missing from the table is not evidence that no role grants it.

### Roles

#### Transcoder Admin (`roles/transcoder.admin`)

- Full access to all transcoder resources.
- Permissions (18): `resourcemanager.projects.get`, `resourcemanager.projects.list`, `transcoder.jobTemplates.create`, `transcoder.jobTemplates.createTagBinding`, `transcoder.jobTemplates.delete`, `transcoder.jobTemplates.deleteTagBinding`, `transcoder.jobTemplates.get`, `transcoder.jobTemplates.list`, `transcoder.jobTemplates.listEffectiveTags`, `transcoder.jobTemplates.listTagBindings`, `transcoder.jobs.create`, `transcoder.jobs.createTagBinding`, `transcoder.jobs.delete`, `transcoder.jobs.deleteTagBinding`, `transcoder.jobs.get`, `transcoder.jobs.list`, `transcoder.jobs.listEffectiveTags`, `transcoder.jobs.listTagBindings`

#### Transcoder Editor (`roles/transcoder.editor`)

- Editor role for transcoder
- Permissions (14): `resourcemanager.projects.get`, `resourcemanager.projects.list`, `transcoder.jobTemplates.create`, `transcoder.jobTemplates.delete`, `transcoder.jobTemplates.get`, `transcoder.jobTemplates.list`, `transcoder.jobTemplates.listEffectiveTags`, `transcoder.jobTemplates.listTagBindings`, `transcoder.jobs.create`, `transcoder.jobs.delete`, `transcoder.jobs.get`, `transcoder.jobs.list`, `transcoder.jobs.listEffectiveTags`, `transcoder.jobs.listTagBindings`

#### Transcoder Viewer (`roles/transcoder.viewer`)

- Viewer of all transcoder resources.
- Permissions (10): `resourcemanager.projects.get`, `resourcemanager.projects.list`, `transcoder.jobTemplates.get`, `transcoder.jobTemplates.list`, `transcoder.jobTemplates.listEffectiveTags`, `transcoder.jobTemplates.listTagBindings`, `transcoder.jobs.get`, `transcoder.jobs.list`, `transcoder.jobs.listEffectiveTags`, `transcoder.jobs.listTagBindings`

#### Transcoder Service Agent (`roles/transcoder.serviceAgent`)

- Downloads and uploads media files from and to customer Cloud Storage buckets. Publishes status updates to customer Pub/Sub.
- **Warning:** Do not grant service agent roles to any principals except service agents (https://docs.cloud.google.com/iam/docs/service-agents).
- Permissions (5): `pubsub.topics.publish`, `storage.objects.create`, `storage.objects.delete`, `storage.objects.get`, `transcoder.jobs.delete`

### Example: inspect a role

Generated example (not in the official docs) describing the first role on this page; it reads the role definition and does not change any IAM policy:

```bash
gcloud iam roles describe roles/transcoder.admin
```

This page gives no grant command: choose the least-privileged role that covers the task, and grant it on the narrowest resource the role supports (this role entry does not list its lowest-level resources). To check whether a role can be granted on a specific resource narrower than the project, list the roles grantable on that resource with `gcloud iam list-grantable-roles RESOURCE`, where `RESOURCE` is the full resource name or URI (the command is covered by the gcp-foundation skill).

## Options / Props

### Permissions and the roles that contain them

| Permission | Roles |
|---|---|
| `transcoder.jobTemplates.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/transcoder.admin`, `roles/transcoder.editor` |
| `transcoder.jobTemplates.createTagBinding` | `roles/admin`, `roles/owner`, `roles/resourcemanager.tagUser`, `roles/transcoder.admin`, `roles/dlp.orgdriver`, `roles/dlp.projectdriver` |
| `transcoder.jobTemplates.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/transcoder.admin`, `roles/transcoder.editor` |
| `transcoder.jobTemplates.deleteTagBinding` | `roles/admin`, `roles/owner`, `roles/resourcemanager.tagUser`, `roles/transcoder.admin`, `roles/dlp.orgdriver`, `roles/dlp.projectdriver` |
| `transcoder.jobTemplates.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/transcoder.admin`, `roles/transcoder.editor`, `roles/transcoder.viewer`, `roles/iam.supportUser` |
| `transcoder.jobTemplates.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/transcoder.admin`, `roles/transcoder.editor`, `roles/transcoder.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `transcoder.jobTemplates.listEffectiveTags` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/resourcemanager.tagUser`, `roles/resourcemanager.tagViewer`, `roles/transcoder.admin`, `roles/transcoder.editor`, `roles/transcoder.viewer`, `roles/dlp.orgdriver`, `roles/dlp.projectdriver`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `transcoder.jobTemplates.listTagBindings` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/resourcemanager.tagUser`, `roles/resourcemanager.tagViewer`, `roles/transcoder.admin`, `roles/transcoder.editor`, `roles/transcoder.viewer`, `roles/dlp.orgdriver`, `roles/dlp.projectdriver`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `transcoder.jobs.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/transcoder.admin`, `roles/transcoder.editor` (+1 service agent role) |
| `transcoder.jobs.createTagBinding` | `roles/admin`, `roles/owner`, `roles/resourcemanager.tagUser`, `roles/transcoder.admin`, `roles/dlp.orgdriver`, `roles/dlp.projectdriver` |
| `transcoder.jobs.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/transcoder.admin`, `roles/transcoder.editor` (+2 service agent roles) |
| `transcoder.jobs.deleteTagBinding` | `roles/admin`, `roles/owner`, `roles/resourcemanager.tagUser`, `roles/transcoder.admin`, `roles/dlp.orgdriver`, `roles/dlp.projectdriver` |
| `transcoder.jobs.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/transcoder.admin`, `roles/transcoder.editor`, `roles/transcoder.viewer`, `roles/iam.supportUser` (+1 service agent role) |
| `transcoder.jobs.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/transcoder.admin`, `roles/transcoder.editor`, `roles/transcoder.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `transcoder.jobs.listEffectiveTags` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/resourcemanager.tagUser`, `roles/resourcemanager.tagViewer`, `roles/transcoder.admin`, `roles/transcoder.editor`, `roles/transcoder.viewer`, `roles/dlp.orgdriver`, `roles/dlp.projectdriver`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `transcoder.jobs.listTagBindings` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/resourcemanager.tagUser`, `roles/resourcemanager.tagViewer`, `roles/transcoder.admin`, `roles/transcoder.editor`, `roles/transcoder.viewer`, `roles/dlp.orgdriver`, `roles/dlp.projectdriver`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |

## Notes

- Roles and permissions of the `transcoder` service from the IAM roles and permissions reference (retrieved 2026-11-14); role names, descriptions and permission lists are verbatim, regrouped per role. The `service.resource.*` group headings of the official page are omitted from the per-role lists and counts, because they are collapsible headings, not permissions.
- The permissions table lists role IDs only (role names and links are on the official page) and gives service agent roles as a count; service agent roles must not be granted to principals other than service agents.
- Source: https://docs.cloud.google.com/iam/docs/roles-permissions/transcoder (CC BY 4.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
