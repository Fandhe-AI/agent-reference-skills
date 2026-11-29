---
source: https://docs.cloud.google.com/iam/docs/roles-permissions/visionai
---

# Vision AI IAM roles and permissions (part 2/2)

## Signature / Usage

For each permission of `visionai`, the roles that contain it (continued index). Role IDs, descriptions and included permissions are on [visionai-1.md](./visionai-1.md). The permissions table covers only the permissions the official page lists for this service (the `visionai.*` namespace). Roles can also include permissions of other services (for example `resourcemanager.projects.get` in `roles/visionai.admin`); those appear only in the per-role Permissions lists, so a permission missing from the table is not evidence that no role grants it.

### Example: inspect a role that contains these permissions

Generated example (not in the official docs) describing `roles/visionai.admin`, the first role of this service listed in the table below; it reads the role definition and does not change any IAM policy:

```bash
gcloud iam roles describe roles/visionai.admin
```

## Options / Props

### Permissions and the roles that contain them (continued)

| Permission | Roles |
|---|---|
| `visionai.searchConfigs.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/visionai.admin`, `roles/visionai.editor`, `roles/visionai.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser`, `roles/visionai.corpusAdmin`, `roles/visionai.corpusEditor`, `roles/visionai.corpusViewer` (+1 service agent role) |
| `visionai.searchConfigs.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/visionai.admin`, `roles/visionai.editor`, `roles/visionai.corpusAdmin`, `roles/visionai.corpusEditor`, `roles/visionai.corpusWriter` (+1 service agent role) |
| `visionai.series.acquireLease` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/visionai.admin`, `roles/visionai.editor`, `roles/iam.supportUser`, `roles/visionai.packetReceiver`, `roles/visionai.packetSender`, `roles/visionai.seriesEditor`, `roles/visionai.streamEditor` (+1 service agent role) |
| `visionai.series.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/visionai.admin`, `roles/visionai.editor`, `roles/visionai.seriesEditor` (+1 service agent role) |
| `visionai.series.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/visionai.admin`, `roles/visionai.editor`, `roles/visionai.seriesEditor` (+1 service agent role) |
| `visionai.series.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/visionai.admin`, `roles/visionai.editor`, `roles/visionai.viewer`, `roles/iam.supportUser`, `roles/visionai.seriesEditor`, `roles/visionai.seriesViewer` (+1 service agent role) |
| `visionai.series.getIamPolicy` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/visionai.admin`, `roles/visionai.editor`, `roles/visionai.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `visionai.series.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/visionai.admin`, `roles/visionai.editor`, `roles/visionai.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser`, `roles/visionai.seriesEditor`, `roles/visionai.seriesViewer` (+1 service agent role) |
| `visionai.series.receive` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/visionai.admin`, `roles/visionai.editor`, `roles/iam.supportUser`, `roles/visionai.packetReceiver`, `roles/visionai.seriesEditor`, `roles/visionai.streamEditor` (+1 service agent role) |
| `visionai.series.releaseLease` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/visionai.admin`, `roles/visionai.editor`, `roles/visionai.packetReceiver`, `roles/visionai.packetSender`, `roles/visionai.seriesEditor`, `roles/visionai.streamEditor` (+1 service agent role) |
| `visionai.series.renewLease` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/visionai.admin`, `roles/visionai.editor`, `roles/visionai.packetReceiver`, `roles/visionai.packetSender`, `roles/visionai.seriesEditor`, `roles/visionai.streamEditor` (+1 service agent role) |
| `visionai.series.send` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/visionai.admin`, `roles/visionai.editor`, `roles/visionai.packetSender`, `roles/visionai.seriesEditor`, `roles/visionai.streamEditor` (+1 service agent role) |
| `visionai.series.setIamPolicy` | `roles/admin`, `roles/owner`, `roles/iam.securityAdmin`, `roles/visionai.admin` |
| `visionai.series.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/visionai.admin`, `roles/visionai.editor`, `roles/visionai.seriesEditor` (+1 service agent role) |
| `visionai.streams.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/visionai.admin`, `roles/visionai.editor`, `roles/visionai.streamEditor` (+1 service agent role) |
| `visionai.streams.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/visionai.admin`, `roles/visionai.editor`, `roles/visionai.streamEditor` (+1 service agent role) |
| `visionai.streams.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/visionai.admin`, `roles/visionai.editor`, `roles/visionai.viewer`, `roles/iam.supportUser`, `roles/visionai.streamEditor`, `roles/visionai.streamViewer` (+1 service agent role) |
| `visionai.streams.getIamPolicy` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/visionai.admin`, `roles/visionai.editor`, `roles/visionai.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `visionai.streams.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/visionai.admin`, `roles/visionai.editor`, `roles/visionai.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser`, `roles/visionai.streamEditor`, `roles/visionai.streamViewer` (+1 service agent role) |
| `visionai.streams.receive` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/visionai.admin`, `roles/visionai.editor`, `roles/iam.supportUser`, `roles/visionai.packetReceiver`, `roles/visionai.seriesEditor`, `roles/visionai.streamEditor` (+1 service agent role) |
| `visionai.streams.send` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/visionai.admin`, `roles/visionai.editor`, `roles/visionai.packetSender`, `roles/visionai.seriesEditor`, `roles/visionai.streamEditor` (+1 service agent role) |
| `visionai.streams.setIamPolicy` | `roles/admin`, `roles/owner`, `roles/iam.securityAdmin`, `roles/visionai.admin` |
| `visionai.streams.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/visionai.admin`, `roles/visionai.editor`, `roles/visionai.streamEditor` (+1 service agent role) |
| `visionai.uistreams.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/visionai.admin`, `roles/visionai.editor`, `roles/visionai.uiStreamEditor` (+1 service agent role) |
| `visionai.uistreams.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/visionai.admin`, `roles/visionai.editor`, `roles/visionai.uiStreamEditor` (+1 service agent role) |
| `visionai.uistreams.generateStreamThumbnails` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/visionai.admin`, `roles/visionai.editor`, `roles/iam.supportUser`, `roles/visionai.uiStreamEditor` (+1 service agent role) |
| `visionai.uistreams.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/visionai.admin`, `roles/visionai.editor`, `roles/visionai.viewer`, `roles/iam.supportUser`, `roles/visionai.uiStreamEditor`, `roles/visionai.uiStreamViewer` (+1 service agent role) |
| `visionai.uistreams.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/visionai.admin`, `roles/visionai.editor`, `roles/visionai.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser`, `roles/visionai.uiStreamEditor`, `roles/visionai.uiStreamViewer` (+1 service agent role) |

## Notes

- Roles and permissions of the `visionai` service from the IAM roles and permissions reference (retrieved 2026-11-14); role names, descriptions and permission lists are verbatim, regrouped per role. The `service.resource.*` group headings of the official page are omitted from the per-role lists and counts, because they are collapsible headings, not permissions.
- The permissions table lists role IDs only (role names and links are on the official page) and gives service agent roles as a count; service agent roles must not be granted to principals other than service agents.
- Source: https://docs.cloud.google.com/iam/docs/roles-permissions/visionai (CC BY 4.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
