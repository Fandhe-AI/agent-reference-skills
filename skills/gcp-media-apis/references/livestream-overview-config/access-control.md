---
source: https://docs.cloud.google.com/livestream/docs/access-control
---

# Live Stream API Access Control

The Live Stream API uses IAM for access control, configurable at the project level. Every Live Stream API method requires the caller to have the necessary permissions. The page lists per-method permissions, the two predefined roles, and the service account that accesses Cloud Storage.

## Signature / Usage

### Access to Cloud Storage

By default the Live Stream API has access to all of your project's Cloud Storage buckets. When you create your first live streaming event, a service account is created with this naming convention (`PROJECT_NUMBER` is the number of the project with the Live Stream API enabled):

`service-PROJECT_NUMBER@gcp-sa-livestream.iam.gserviceaccount.com`

This service account is granted the Live Stream Service Agent role (`roles/livestream.serviceAgent`) and has permissions to read, upload, delete, and list files and their metadata in your project's Cloud Storage buckets.

### Limiting access

Remove the Live Stream Service Agent role from the service account and grant it **Storage Object Admin** (`roles/storage.objectAdmin`) on each individual bucket (Cloud Storage Browser, bucket, **Permissions** tab, **Add**, enter the service account in **New principals**, role **Storage Object Admin**, **Save**).

The buckets that the service account accesses are created as in [before-you-begin.md](./before-you-begin.md):

```bash
gcloud storage buckets create gs://BUCKET_NAME
```

## Options / Props

### Required permissions

| Method | Required permissions |
| --- | --- |
| `assets.create` | `livestream.assets.create` on the parent location, which is a specific Google Cloud project and data location combination. |
| `assets.delete` | `livestream.assets.delete` on the asset resource. |
| `assets.get` | `livestream.assets.get` on the asset resource. |
| `assets.list` | `livestream.assets.list` on the parent location, which is a specific Google Cloud project and data location combination. |
| `channels.create` | `livestream.channels.create` on the parent location, which is a specific Google Cloud project and data location combination. |
| `channels.delete` | `livestream.channels.delete` on the channel resource. |
| `channels.get` | `livestream.channels.get` on the channel resource. |
| `channels.list` | `livestream.channels.list` on the parent location, which is a specific Google Cloud project and data location combination. |
| `channels.patch` | `livestream.channels.update` on the channel resource. |
| `channels.start` | `livestream.channels.start` on the channel resource. |
| `channels.stop` | `livestream.channels.stop` on the channel resource. |
| `channels.clips.create` | `livestream.clips.create` on the parent channel for the resource. |
| `channels.clips.delete` | `livestream.clips.delete` on the clip resource. |
| `channels.clips.get` | `livestream.clips.get` on the clip resource. |
| `channels.clips.list` | `livestream.clips.list` on the parent channel for the resource. |
| `channels.events.create` | `livestream.events.create` on the parent channel for the resource. |
| `channels.events.delete` | `livestream.events.delete` on the event resource. |
| `channels.events.get` | `livestream.events.get` on the event resource. |
| `channels.events.list` | `livestream.events.list` on the parent channel for the resource. |
| `inputs.create` | `livestream.inputs.create` on the parent location, which is a specific Google Cloud project and data location combination. |
| `inputs.delete` | `livestream.inputs.delete` on the input resource. |
| `inputs.get` | `livestream.inputs.get` on the input resource. |
| `inputs.list` | `livestream.inputs.list` on the parent location, which is a specific Google Cloud project and data location combination. |
| `inputs.patch` | `livestream.inputs.update` on the input resource. |
| `pools.get` | `livestream.pools.get` on the pool resource. |
| `pools.patch` | `livestream.pools.update` on the pool resource. |

### Roles

| IAM role | Description | Permissions |
| --- | --- | --- |
| Live Stream Viewer (`roles/livestream.viewer`) | Read access to Live Stream resources. | `livestream.assets.get`, `livestream.assets.list`, `livestream.channels.get`, `livestream.channels.list`, `livestream.channels.listEffectiveTags`, `livestream.channels.listTagBindings`, `livestream.clips.get`, `livestream.clips.list`, `livestream.dvrSessions.get`, `livestream.dvrSessions.list`, `livestream.events.get`, `livestream.events.list`, `livestream.inputs.get`, `livestream.inputs.list`, `livestream.inputs.listEffectiveTags`, `livestream.inputs.listTagBindings`, `livestream.locations.*` (`livestream.locations.get`, `livestream.locations.list`), `livestream.operations.get`, `livestream.operations.list`, `livestream.pools.get`, `livestream.pools.listEffectiveTags`, `livestream.pools.listTagBindings`, `resourcemanager.projects.get`, `resourcemanager.projects.list` |
| Live Stream Editor (`roles/livestream.editor`) | Full access to Live Stream resources. | `livestream.*`: `livestream.assets.create`, `livestream.assets.delete`, `livestream.assets.get`, `livestream.assets.list`, `livestream.channels.create`, `livestream.channels.createTagBinding`, `livestream.channels.delete`, `livestream.channels.deleteTagBinding`, `livestream.channels.get`, `livestream.channels.list`, `livestream.channels.listEffectiveTags`, `livestream.channels.listTagBindings`, `livestream.channels.start`, `livestream.channels.stop`, `livestream.channels.update`, `livestream.clips.create`, `livestream.clips.delete`, `livestream.clips.get`, `livestream.clips.list`, `livestream.dvrSessions.create`, `livestream.dvrSessions.delete`, `livestream.dvrSessions.get`, `livestream.dvrSessions.list`, `livestream.dvrSessions.update`, `livestream.events.create`, `livestream.events.delete`, `livestream.events.get`, `livestream.events.list`, `livestream.inputs.create`, `livestream.inputs.createTagBinding`, `livestream.inputs.delete`, `livestream.inputs.deleteTagBinding`, `livestream.inputs.get`, `livestream.inputs.list`, `livestream.inputs.listEffectiveTags`, `livestream.inputs.listTagBindings`, `livestream.inputs.update`, `livestream.locations.get`, `livestream.locations.list`, `livestream.operations.cancel`, `livestream.operations.delete`, `livestream.operations.get`, `livestream.operations.list`, `livestream.pools.createTagBinding`, `livestream.pools.deleteTagBinding`, `livestream.pools.get`, `livestream.pools.listEffectiveTags`, `livestream.pools.listTagBindings`, `livestream.pools.update`, `resourcemanager.projects.get`, `resourcemanager.projects.list` |

## Notes

- Method names in the permissions table are shortened; each method's full name begins with `projects.locations`.
- Corrected from the official docs: the source's methods table reads "| `pools.patch` | `livestream.pools.patch` on the pool resource. |". `livestream.pools.patch` is not listed in the roles-permissions page for `livestream` as retrieved 2026-11-14 (https://docs.cloud.google.com/iam/docs/roles-permissions/livestream), and three sources name `livestream.pools.update` instead: the Live Stream Editor row of the same source page (retrieved 2026-11-28), the pool permissions on that roles-permissions page, and the `UpdatePool` entry (`livestream.pools.update - ADMIN_WRITE`) on https://docs.cloud.google.com/livestream/docs/how-to/audit-logging (retrieved 2026-11-28). The table uses `livestream.pools.update`, following the same pattern as `channels.patch` → `livestream.channels.update` and `inputs.patch` → `livestream.inputs.update`.
- Caution: by default the service agent role gives the Live Stream API access to all of the project's Cloud Storage buckets. Follow "Limiting access" above to narrow it to specific buckets.
- It can take up to 7 minutes for the service account permissions to fully propagate (see https://docs.cloud.google.com/iam/docs/access-change-propagation).
- Snippet taken from https://docs.cloud.google.com/livestream/docs/how-to/before-you-begin (the source page has no fenced block; no Live Stream source shows a command for the per-bucket role grant).
- IAM in general and service accounts are covered by the `gcp-foundation` skill; Cloud Storage by `gcp-storage`.
- Source: https://docs.cloud.google.com/livestream/docs/access-control (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/iam/docs/roles-permissions/livestream (role ID `roles/livestream.serviceAgent`; retrieved 2026-11-14)
- Source: https://docs.cloud.google.com/iam/docs/roles-permissions/storage (role ID `roles/storage.objectAdmin`; retrieved 2026-11-14)

## Related

- [before-you-begin.md](./before-you-begin.md)
- [create-pools.md](./create-pools.md)
- [troubleshooting.md](./troubleshooting.md)
