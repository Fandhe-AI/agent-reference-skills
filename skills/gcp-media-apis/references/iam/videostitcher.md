---
source: https://docs.cloud.google.com/iam/docs/roles-permissions/videostitcher
---

# Video Stitcher API IAM roles and permissions

## Signature / Usage

Predefined roles of `videostitcher` (role ID, description, included permissions) and, for each permission of this service, the roles that contain it. The permissions table covers only the permissions the official page lists for this service (the `videostitcher.*` namespace). Roles can also include permissions of other services (for example `resourcemanager.projects.get` in `roles/videostitcher.admin`); those appear only in the per-role Permissions lists, so a permission missing from the table is not evidence that no role grants it.

### Roles

#### Video Stitcher Admin (`roles/videostitcher.admin`)

- Full access to all video stitcher resources.
- Permissions (51): `resourcemanager.projects.get`, `resourcemanager.projects.list`, `videostitcher.cdnKeys.create`, `videostitcher.cdnKeys.createTagBinding`, `videostitcher.cdnKeys.delete`, `videostitcher.cdnKeys.deleteTagBinding`, `videostitcher.cdnKeys.get`, `videostitcher.cdnKeys.list`, `videostitcher.cdnKeys.listEffectiveTags`, `videostitcher.cdnKeys.listTagBindings`, `videostitcher.cdnKeys.update`, `videostitcher.liveAdTagDetails.get`, `videostitcher.liveAdTagDetails.list`, `videostitcher.liveConfigs.create`, `videostitcher.liveConfigs.createTagBinding`, `videostitcher.liveConfigs.delete`, `videostitcher.liveConfigs.deleteTagBinding`, `videostitcher.liveConfigs.get`, `videostitcher.liveConfigs.list`, `videostitcher.liveConfigs.listEffectiveTags`, `videostitcher.liveConfigs.listTagBindings`, `videostitcher.liveSessions.create`, `videostitcher.liveSessions.get`, `videostitcher.operations.cancel`, `videostitcher.operations.delete`, `videostitcher.operations.get`, `videostitcher.operations.list`, `videostitcher.slates.create`, `videostitcher.slates.createTagBinding`, `videostitcher.slates.delete`, `videostitcher.slates.deleteTagBinding`, `videostitcher.slates.get`, `videostitcher.slates.list`, `videostitcher.slates.listEffectiveTags`, `videostitcher.slates.listTagBindings`, `videostitcher.slates.update`, `videostitcher.vodAdTagDetails.get`, `videostitcher.vodAdTagDetails.list`, `videostitcher.vodConfigs.create`, `videostitcher.vodConfigs.createTagBinding`, `videostitcher.vodConfigs.delete`, `videostitcher.vodConfigs.deleteTagBinding`, `videostitcher.vodConfigs.get`, `videostitcher.vodConfigs.list`, `videostitcher.vodConfigs.listEffectiveTags`, `videostitcher.vodConfigs.listTagBindings`, `videostitcher.vodConfigs.update`, `videostitcher.vodSessions.create`, `videostitcher.vodSessions.get`, `videostitcher.vodStitchDetails.get`, `videostitcher.vodStitchDetails.list`

#### Video Stitcher Viewer (`roles/videostitcher.viewer`)

- Read-only access to video stitcher resources.
- Permissions (20): `resourcemanager.projects.get`, `resourcemanager.projects.list`, `videostitcher.cdnKeys.get`, `videostitcher.cdnKeys.list`, `videostitcher.liveAdTagDetails.get`, `videostitcher.liveAdTagDetails.list`, `videostitcher.liveConfigs.get`, `videostitcher.liveConfigs.list`, `videostitcher.liveSessions.get`, `videostitcher.operations.get`, `videostitcher.operations.list`, `videostitcher.slates.get`, `videostitcher.slates.list`, `videostitcher.vodAdTagDetails.get`, `videostitcher.vodAdTagDetails.list`, `videostitcher.vodConfigs.get`, `videostitcher.vodConfigs.list`, `videostitcher.vodSessions.get`, `videostitcher.vodStitchDetails.get`, `videostitcher.vodStitchDetails.list`

#### Video Stitcher User (`roles/videostitcher.user`)

- Full access to video stitcher sessions.
- Permissions (6): `resourcemanager.projects.get`, `resourcemanager.projects.list`, `videostitcher.liveSessions.create`, `videostitcher.liveSessions.get`, `videostitcher.vodSessions.create`, `videostitcher.vodSessions.get`

### Example: inspect a role

Generated example (not in the official docs) describing the first role on this page; it reads the role definition and does not change any IAM policy:

```bash
gcloud iam roles describe roles/videostitcher.admin
```

This page gives no grant command: choose the least-privileged role that covers the task, and grant it on the narrowest resource the role supports (this role entry does not list its lowest-level resources). To check whether a role can be granted on a specific resource narrower than the project, list the roles grantable on that resource with `gcloud iam list-grantable-roles RESOURCE`, where `RESOURCE` is the full resource name or URI (the command is covered by the gcp-foundation skill).

## Options / Props

### Permissions and the roles that contain them

| Permission | Roles |
|---|---|
| `videostitcher.cdnKeys.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/videostitcher.admin` |
| `videostitcher.cdnKeys.createTagBinding` | `roles/admin`, `roles/owner`, `roles/resourcemanager.tagUser`, `roles/videostitcher.admin`, `roles/dlp.orgdriver`, `roles/dlp.projectdriver` |
| `videostitcher.cdnKeys.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/videostitcher.admin` |
| `videostitcher.cdnKeys.deleteTagBinding` | `roles/admin`, `roles/owner`, `roles/resourcemanager.tagUser`, `roles/videostitcher.admin`, `roles/dlp.orgdriver`, `roles/dlp.projectdriver` |
| `videostitcher.cdnKeys.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/videostitcher.admin`, `roles/videostitcher.viewer`, `roles/iam.supportUser` |
| `videostitcher.cdnKeys.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/videostitcher.admin`, `roles/videostitcher.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `videostitcher.cdnKeys.listEffectiveTags` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/resourcemanager.tagUser`, `roles/resourcemanager.tagViewer`, `roles/videostitcher.admin`, `roles/dlp.orgdriver`, `roles/dlp.projectdriver`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `videostitcher.cdnKeys.listTagBindings` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/resourcemanager.tagUser`, `roles/resourcemanager.tagViewer`, `roles/videostitcher.admin`, `roles/dlp.orgdriver`, `roles/dlp.projectdriver`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `videostitcher.cdnKeys.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/videostitcher.admin` |
| `videostitcher.liveAdTagDetails.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/videostitcher.admin`, `roles/videostitcher.viewer`, `roles/iam.supportUser` |
| `videostitcher.liveAdTagDetails.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/videostitcher.admin`, `roles/videostitcher.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `videostitcher.liveConfigs.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/videostitcher.admin` |
| `videostitcher.liveConfigs.createTagBinding` | `roles/admin`, `roles/owner`, `roles/resourcemanager.tagUser`, `roles/videostitcher.admin`, `roles/dlp.orgdriver`, `roles/dlp.projectdriver` |
| `videostitcher.liveConfigs.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/videostitcher.admin` |
| `videostitcher.liveConfigs.deleteTagBinding` | `roles/admin`, `roles/owner`, `roles/resourcemanager.tagUser`, `roles/videostitcher.admin`, `roles/dlp.orgdriver`, `roles/dlp.projectdriver` |
| `videostitcher.liveConfigs.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/videostitcher.admin`, `roles/videostitcher.viewer`, `roles/iam.supportUser` |
| `videostitcher.liveConfigs.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/videostitcher.admin`, `roles/videostitcher.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `videostitcher.liveConfigs.listEffectiveTags` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/resourcemanager.tagUser`, `roles/resourcemanager.tagViewer`, `roles/videostitcher.admin`, `roles/dlp.orgdriver`, `roles/dlp.projectdriver`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `videostitcher.liveConfigs.listTagBindings` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/resourcemanager.tagUser`, `roles/resourcemanager.tagViewer`, `roles/videostitcher.admin`, `roles/dlp.orgdriver`, `roles/dlp.projectdriver`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `videostitcher.liveSessions.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/videostitcher.admin`, `roles/videostitcher.user` |
| `videostitcher.liveSessions.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/videostitcher.admin`, `roles/videostitcher.viewer`, `roles/iam.supportUser`, `roles/videostitcher.user` |
| `videostitcher.operations.cancel` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/videostitcher.admin` |
| `videostitcher.operations.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/videostitcher.admin` |
| `videostitcher.operations.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/videostitcher.admin`, `roles/videostitcher.viewer`, `roles/iam.supportUser` |
| `videostitcher.operations.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/videostitcher.admin`, `roles/videostitcher.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `videostitcher.slates.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/videostitcher.admin` |
| `videostitcher.slates.createTagBinding` | `roles/admin`, `roles/owner`, `roles/resourcemanager.tagUser`, `roles/videostitcher.admin`, `roles/dlp.orgdriver`, `roles/dlp.projectdriver` |
| `videostitcher.slates.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/videostitcher.admin` |
| `videostitcher.slates.deleteTagBinding` | `roles/admin`, `roles/owner`, `roles/resourcemanager.tagUser`, `roles/videostitcher.admin`, `roles/dlp.orgdriver`, `roles/dlp.projectdriver` |
| `videostitcher.slates.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/videostitcher.admin`, `roles/videostitcher.viewer`, `roles/iam.supportUser` |
| `videostitcher.slates.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/videostitcher.admin`, `roles/videostitcher.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `videostitcher.slates.listEffectiveTags` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/resourcemanager.tagUser`, `roles/resourcemanager.tagViewer`, `roles/videostitcher.admin`, `roles/dlp.orgdriver`, `roles/dlp.projectdriver`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `videostitcher.slates.listTagBindings` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/resourcemanager.tagUser`, `roles/resourcemanager.tagViewer`, `roles/videostitcher.admin`, `roles/dlp.orgdriver`, `roles/dlp.projectdriver`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `videostitcher.slates.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/videostitcher.admin` |
| `videostitcher.vodAdTagDetails.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/videostitcher.admin`, `roles/videostitcher.viewer`, `roles/iam.supportUser` |
| `videostitcher.vodAdTagDetails.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/videostitcher.admin`, `roles/videostitcher.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `videostitcher.vodConfigs.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/videostitcher.admin` |
| `videostitcher.vodConfigs.createTagBinding` | `roles/admin`, `roles/owner`, `roles/resourcemanager.tagUser`, `roles/videostitcher.admin`, `roles/dlp.orgdriver`, `roles/dlp.projectdriver` |
| `videostitcher.vodConfigs.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/videostitcher.admin` |
| `videostitcher.vodConfigs.deleteTagBinding` | `roles/admin`, `roles/owner`, `roles/resourcemanager.tagUser`, `roles/videostitcher.admin`, `roles/dlp.orgdriver`, `roles/dlp.projectdriver` |
| `videostitcher.vodConfigs.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/videostitcher.admin`, `roles/videostitcher.viewer`, `roles/iam.supportUser` |
| `videostitcher.vodConfigs.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/videostitcher.admin`, `roles/videostitcher.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `videostitcher.vodConfigs.listEffectiveTags` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/resourcemanager.tagUser`, `roles/resourcemanager.tagViewer`, `roles/videostitcher.admin`, `roles/dlp.orgdriver`, `roles/dlp.projectdriver`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `videostitcher.vodConfigs.listTagBindings` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/resourcemanager.tagUser`, `roles/resourcemanager.tagViewer`, `roles/videostitcher.admin`, `roles/dlp.orgdriver`, `roles/dlp.projectdriver`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `videostitcher.vodConfigs.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/videostitcher.admin` |
| `videostitcher.vodSessions.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/videostitcher.admin`, `roles/videostitcher.user` |
| `videostitcher.vodSessions.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/videostitcher.admin`, `roles/videostitcher.viewer`, `roles/iam.supportUser`, `roles/videostitcher.user` |
| `videostitcher.vodStitchDetails.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/videostitcher.admin`, `roles/videostitcher.viewer`, `roles/iam.supportUser` |
| `videostitcher.vodStitchDetails.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/videostitcher.admin`, `roles/videostitcher.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |

## Notes

- Roles and permissions of the `videostitcher` service from the IAM roles and permissions reference (retrieved 2026-11-14); role names, descriptions and permission lists are verbatim, regrouped per role. The `service.resource.*` group headings of the official page are omitted from the per-role lists and counts, because they are collapsible headings, not permissions.
- The permissions table lists role IDs only (role names and links are on the official page) and gives service agent roles as a count; service agent roles must not be granted to principals other than service agents.
- Source: https://docs.cloud.google.com/iam/docs/roles-permissions/videostitcher (CC BY 4.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
