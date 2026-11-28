---
source: https://docs.cloud.google.com/video-stitcher/docs/how-to/access-control
---

# Video Stitcher Access Control

The Video Stitcher API uses Identity and Access Management (IAM) for access control, configurable at the project level. Every API method requires the caller to have the necessary permissions.

## Signature / Usage

The source page has no code block. The following request calls `projects.locations.liveConfigs.get`, which needs `videostitcher.liveConfigs.get` on the live config resource.

```bash
curl -X GET \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     "https://videostitcher.googleapis.com/v1/projects/PROJECT_NUMBER/locations/LOCATION/liveConfigs/LIVE_CONFIG_ID"
```

## Options / Props

### Required permissions

| CDN keys method | Required permissions |
|---|---|
| `cdnKeys.create` | `videostitcher.cdnKeys.create` on the parent Google Cloud project. |
| `cdnKeys.delete` | `videostitcher.cdnKeys.delete` on the CDN key resource. |
| `cdnKeys.get` | `videostitcher.cdnKeys.get` on the CDN key resource. |
| `cdnKeys.list` | `videostitcher.cdnKeys.list` on the parent Google Cloud project. |
| `cdnKeys.update` | `videostitcher.cdnKeys.update` on the CDN key resource. |

| Live configs method | Required permissions |
|---|---|
| `liveConfigs.create` | `videostitcher.liveConfigs.create` on the parent Google Cloud project. |
| `liveConfigs.delete` | `videostitcher.liveConfigs.delete` on the live config resource. |
| `liveConfigs.get` | `videostitcher.liveConfigs.get` on the live config resource. |
| `liveConfigs.list` | `videostitcher.liveConfigs.list` on the parent Google Cloud project. |
| `liveConfigs.update` | `videostitcher.liveConfigs.update` on the live config resource. |

| VOD configs method | Required permissions |
|---|---|
| `vodConfigs.create` | `videostitcher.vodConfigs.create` on the parent Google Cloud project. |
| `vodConfigs.delete` | `videostitcher.vodConfigs.delete` on the VOD config resource. |
| `vodConfigs.get` | `videostitcher.vodConfigs.get` on the VOD config resource. |
| `vodConfigs.list` | `videostitcher.vodConfigs.list` on the parent Google Cloud project. |
| `vodConfigs.update` | `videostitcher.vodConfigs.update` on the VOD config resource. |

| Slates method | Required permissions |
|---|---|
| `slates.create` | `videostitcher.slates.create` on the parent Google Cloud project. |
| `slates.delete` | `videostitcher.slates.delete` on the slate resource. |
| `slates.get` | `videostitcher.slates.get` on the slate resource. |
| `slates.list` | `videostitcher.slates.list` on the parent Google Cloud project. |
| `slates.update` | `videostitcher.slates.update` on the slate resource. |

| Live sessions method | Required permissions |
|---|---|
| `liveSessions.create` | `videostitcher.liveSessions.create` on the parent Google Cloud project. |
| `liveSessions.get` | `videostitcher.liveSessions.get` on the live session resource. |

| Live ad tag details method | Required permissions |
|---|---|
| `liveSessions.liveAdTagDetails.get` | `videostitcher.liveAdTagDetails.get` on the live ad tag detail resource. |
| `liveSessions.liveAdTagDetails.list` | `videostitcher.liveAdTagDetails.list` on the parent Google Cloud project. |

| VOD sessions method | Required permissions |
|---|---|
| `vodSessions.create` | `videostitcher.vodSessions.create` on the parent Google Cloud project. |
| `vodSessions.get` | `videostitcher.vodSessions.get` on the VOD session resource. |

| VOD ad tag details method | Required permissions |
|---|---|
| `vodSessions.vodAdTagDetails.get` | `videostitcher.vodAdTagDetails.get` on the VOD ad tag detail resource. |
| `vodSessions.vodAdTagDetails.list` | `videostitcher.vodAdTagDetails.list` on the parent Google Cloud project. |

| VOD stitch details method | Required permissions |
|---|---|
| `vodSessions.vodStitchDetails.get` | `videostitcher.vodStitchDetails.get` on the VOD stitch detail resource. |
| `vodSessions.vodStitchDetails.list` | `videostitcher.vodStitchDetails.list` on the parent Google Cloud project. |

### Roles

| IAM role | Permissions |
|---|---|
| Video Stitcher Viewer (`roles/videostitcher.viewer`) Read-only access to video stitcher resources. | `resourcemanager.projects.get` `resourcemanager.projects.list` `videostitcher.cdnKeys.get` `videostitcher.cdnKeys.list` `videostitcher.liveAdTagDetails.*` - `videostitcher.liveAdTagDetails.get` - `videostitcher.liveAdTagDetails.list` `videostitcher.liveConfigs.get` `videostitcher.liveConfigs.list` `videostitcher.liveSessions.get` `videostitcher.operations.get` `videostitcher.operations.list` `videostitcher.slates.get` `videostitcher.slates.list` `videostitcher.vodAdTagDetails.*` - `videostitcher.vodAdTagDetails.get` - `videostitcher.vodAdTagDetails.list` `videostitcher.vodConfigs.get` `videostitcher.vodConfigs.list` `videostitcher.vodSessions.get` `videostitcher.vodStitchDetails.*` - `videostitcher.vodStitchDetails.get` - `videostitcher.vodStitchDetails.list` |
| Video Stitcher User (`roles/videostitcher.user`) Full access to video stitcher sessions. | `resourcemanager.projects.get` `resourcemanager.projects.list` `videostitcher.liveSessions.*` - `videostitcher.liveSessions.create` - `videostitcher.liveSessions.get` `videostitcher.vodSessions.*` - `videostitcher.vodSessions.create` - `videostitcher.vodSessions.get` |
| Video Stitcher Admin (`roles/videostitcher.admin`) Full access to all video stitcher resources. | `resourcemanager.projects.get` `resourcemanager.projects.list` `videostitcher.*` - `videostitcher.cdnKeys.create` - `videostitcher.cdnKeys.createTagBinding` - `videostitcher.cdnKeys.delete` - `videostitcher.cdnKeys.deleteTagBinding` - `videostitcher.cdnKeys.get` - `videostitcher.cdnKeys.list` - `videostitcher.cdnKeys.listEffectiveTags` - `videostitcher.cdnKeys.listTagBindings` - `videostitcher.cdnKeys.update` - `videostitcher.liveAdTagDetails.get` - `videostitcher.liveAdTagDetails.list` - `videostitcher.liveConfigs.create` - `videostitcher.liveConfigs.createTagBinding` - `videostitcher.liveConfigs.delete` - `videostitcher.liveConfigs.deleteTagBinding` - `videostitcher.liveConfigs.get` - `videostitcher.liveConfigs.list` - `videostitcher.liveConfigs.listEffectiveTags` - `videostitcher.liveConfigs.listTagBindings` - `videostitcher.liveSessions.create` - `videostitcher.liveSessions.get` - `videostitcher.operations.cancel` - `videostitcher.operations.delete` - `videostitcher.operations.get` - `videostitcher.operations.list` - `videostitcher.slates.create` - `videostitcher.slates.createTagBinding` - `videostitcher.slates.delete` - `videostitcher.slates.deleteTagBinding` - `videostitcher.slates.get` - `videostitcher.slates.list` - `videostitcher.slates.listEffectiveTags` - `videostitcher.slates.listTagBindings` - `videostitcher.slates.update` - `videostitcher.vodAdTagDetails.get` - `videostitcher.vodAdTagDetails.list` - `videostitcher.vodConfigs.create` - `videostitcher.vodConfigs.createTagBinding` - `videostitcher.vodConfigs.delete` - `videostitcher.vodConfigs.deleteTagBinding` - `videostitcher.vodConfigs.get` - `videostitcher.vodConfigs.list` - `videostitcher.vodConfigs.listEffectiveTags` - `videostitcher.vodConfigs.listTagBindings` - `videostitcher.vodConfigs.update` - `videostitcher.vodSessions.create` - `videostitcher.vodSessions.get` - `videostitcher.vodStitchDetails.get` - `videostitcher.vodStitchDetails.list` |

## Notes

- Method names in the permission tables are shortened so that each method's full name begins with `projects.locations`.
- Source inconsistency: the live configs table lists `videostitcher.liveConfigs.update` for `liveConfigs.update`, but `videostitcher.liveConfigs.update` is not in the Video Stitcher Admin row above and is not listed in the roles-permissions page for `videostitcher` retrieved 2026-11-14 (https://docs.cloud.google.com/iam/docs/roles-permissions/videostitcher). The `UpdateLiveConfig` entry on https://docs.cloud.google.com/video-stitcher/docs/audit-logging (retrieved 2026-11-28) also lists `videostitcher.liveConfigs.update - ADMIN_WRITE`, and none of these pages names another permission for updating a live config, so the table is kept as written in the source. Check the current roles-permissions page before you add this permission to a custom role.
- Example from the source: you can grant developers access to list and get all CDN keys registered within a project.
- Recommendations from the source: accounts responsible for creating live or VOD sessions get `roles/videostitcher.user`; accounts responsible for managing and editing CDN keys, live configs, VOD configs and slates get `roles/videostitcher.admin`; accounts that only view (not edit or create) CDN keys, live configs, VOD configs, slates or sessions get `roles/videostitcher.viewer`.
- `roles/videostitcher.admin` holds `videostitcher.*`, which includes the `delete` permissions for CDN keys, live configs, slates and VOD configs and the operation `cancel` / `delete` permissions; grant it only to the accounts that manage those resources.
- Snippet taken from https://docs.cloud.google.com/video-stitcher/docs/how-to/gam/live/create-live-configs
- IAM in general is covered by the `gcp-foundation` skill.
- Source: https://docs.cloud.google.com/video-stitcher/docs/how-to/access-control (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [before-you-begin.md](./before-you-begin.md)
- [overview.md](./overview.md)
