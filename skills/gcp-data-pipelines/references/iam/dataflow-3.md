---
source: https://docs.cloud.google.com/iam/docs/roles-permissions/dataflow
---

# Dataflow IAM roles and permissions (part 3/3)

## Signature / Usage

For each permission of `dataflow`, the roles that contain it (continued index). Role IDs, descriptions and included permissions are on [dataflow-1.md](./dataflow-1.md), [dataflow-2.md](./dataflow-2.md). The permissions table covers only the permissions the official page lists for this service (the `dataflow.*` namespace). Roles can also include permissions of other services (for example `cloudbuild.builds.create` in `roles/dataflow.admin`); those appear only in the per-role Permissions lists, so a permission missing from the table is not evidence that no role grants it.

### Example: inspect a role that contains these permissions

Generated example (not in the official docs) describing `roles/dataflow.admin`, the first role of this service listed in the table below; it reads the role definition and does not change any IAM policy:

```bash
gcloud iam roles describe roles/dataflow.admin
```

## Options / Props

### Permissions and the roles that contain them

| Permission | Roles |
|---|---|
| `dataflow.jobs.cancel` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/dataflow.admin`, `roles/dataflow.developer` (+6 service agent roles) |
| `dataflow.jobs.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/dataflow.admin`, `roles/dataflow.developer` (+6 service agent roles) |
| `dataflow.jobs.createTagBinding` | `roles/admin`, `roles/owner`, `roles/dataflow.admin`, `roles/resourcemanager.tagUser`, `roles/dataflow.developer`, `roles/dlp.orgdriver`, `roles/dlp.projectdriver` |
| `dataflow.jobs.deleteTagBinding` | `roles/admin`, `roles/owner`, `roles/dataflow.admin`, `roles/resourcemanager.tagUser`, `roles/dataflow.developer`, `roles/dlp.orgdriver`, `roles/dlp.projectdriver` |
| `dataflow.jobs.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/dataflow.admin`, `roles/dataflow.viewer`, `roles/dataflow.developer`, `roles/dataflow.worker`, `roles/iam.databasesAdmin`, `roles/iam.supportUser`, `roles/wiz.cloudInventoryViewer` (+6 service agent roles) |
| `dataflow.jobs.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/dataflow.admin`, `roles/dataflow.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/dataflow.developer`, `roles/iam.databasesAdmin`, `roles/iam.securityAuditor`, `roles/iam.supportUser`, `roles/wiz.cloudInventoryViewer` (+6 service agent roles) |
| `dataflow.jobs.listEffectiveTags` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/dataflow.admin`, `roles/dataflow.viewer`, `roles/resourcemanager.tagUser`, `roles/resourcemanager.tagViewer`, `roles/dataflow.developer`, `roles/dlp.orgdriver`, `roles/dlp.projectdriver`, `roles/iam.databasesAdmin`, `roles/iam.securityAuditor`, `roles/iam.supportUser` (+2 service agent roles) |
| `dataflow.jobs.listTagBindings` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/dataflow.admin`, `roles/dataflow.viewer`, `roles/resourcemanager.tagUser`, `roles/resourcemanager.tagViewer`, `roles/dataflow.developer`, `roles/dlp.orgdriver`, `roles/dlp.projectdriver`, `roles/iam.databasesAdmin`, `roles/iam.securityAuditor`, `roles/iam.supportUser` (+2 service agent roles) |
| `dataflow.jobs.snapshot` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/dataflow.admin`, `roles/dataflow.developer` (+6 service agent roles) |
| `dataflow.jobs.updateContents` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/dataflow.admin`, `roles/dataflow.developer` (+6 service agent roles) |
| `dataflow.messages.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/dataflow.admin`, `roles/dataflow.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/dataflow.developer`, `roles/iam.databasesAdmin`, `roles/iam.securityAuditor`, `roles/iam.supportUser` (+6 service agent roles) |
| `dataflow.metrics.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/dataflow.admin`, `roles/dataflow.viewer`, `roles/dataflow.developer`, `roles/iam.databasesAdmin`, `roles/iam.supportUser` (+6 service agent roles) |
| `dataflow.shuffle.read` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/dataflow.admin`, `roles/dataflow.worker` (+1 service agent role) |
| `dataflow.shuffle.write` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/dataflow.admin`, `roles/dataflow.worker` (+1 service agent role) |
| `dataflow.snapshots.createTagBinding` | `roles/admin`, `roles/owner`, `roles/dataflow.admin`, `roles/resourcemanager.tagUser`, `roles/dataflow.developer`, `roles/dlp.orgdriver`, `roles/dlp.projectdriver` |
| `dataflow.snapshots.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/dataflow.admin`, `roles/dataflow.developer` (+4 service agent roles) |
| `dataflow.snapshots.deleteTagBinding` | `roles/admin`, `roles/owner`, `roles/dataflow.admin`, `roles/resourcemanager.tagUser`, `roles/dataflow.developer`, `roles/dlp.orgdriver`, `roles/dlp.projectdriver` |
| `dataflow.snapshots.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/dataflow.admin`, `roles/dataflow.viewer`, `roles/dataflow.developer`, `roles/iam.databasesAdmin`, `roles/iam.supportUser` (+4 service agent roles) |
| `dataflow.snapshots.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/dataflow.admin`, `roles/dataflow.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/dataflow.developer`, `roles/iam.databasesAdmin`, `roles/iam.securityAuditor`, `roles/iam.supportUser` (+4 service agent roles) |
| `dataflow.snapshots.listEffectiveTags` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/dataflow.admin`, `roles/dataflow.viewer`, `roles/resourcemanager.tagUser`, `roles/resourcemanager.tagViewer`, `roles/dataflow.developer`, `roles/dlp.orgdriver`, `roles/dlp.projectdriver`, `roles/iam.databasesAdmin`, `roles/iam.securityAuditor`, `roles/iam.supportUser` (+2 service agent roles) |
| `dataflow.snapshots.listTagBindings` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/dataflow.admin`, `roles/dataflow.viewer`, `roles/resourcemanager.tagUser`, `roles/resourcemanager.tagViewer`, `roles/dataflow.developer`, `roles/dlp.orgdriver`, `roles/dlp.projectdriver`, `roles/iam.databasesAdmin`, `roles/iam.securityAuditor`, `roles/iam.supportUser` (+2 service agent roles) |
| `dataflow.streamingWorkItems.ImportState` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/dataflow.admin`, `roles/dataflow.worker` (+1 service agent role) |
| `dataflow.streamingWorkItems.commitWork` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/dataflow.admin`, `roles/dataflow.worker` (+1 service agent role) |
| `dataflow.streamingWorkItems.getData` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/dataflow.admin`, `roles/dataflow.worker` (+1 service agent role) |
| `dataflow.streamingWorkItems.getWork` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/dataflow.admin`, `roles/dataflow.worker` (+1 service agent role) |
| `dataflow.streamingWorkItems.getWorkerMetadata` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/dataflow.admin`, `roles/dataflow.worker` (+1 service agent role) |
| `dataflow.workItems.lease` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/dataflow.admin`, `roles/dataflow.worker` (+1 service agent role) |
| `dataflow.workItems.sendMessage` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/dataflow.admin`, `roles/dataflow.worker` (+1 service agent role) |
| `dataflow.workItems.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/dataflow.admin`, `roles/dataflow.worker` (+1 service agent role) |

## Notes

- Roles and permissions of the `dataflow` service from the IAM roles and permissions reference (retrieved 2026-11-14); role names, descriptions and permission lists are verbatim, regrouped per role. The `service.resource.*` group headings of the official page are omitted from the per-role lists and counts, because they are collapsible headings, not permissions.
- The permissions table lists role IDs only (role names and links are on the official page) and gives service agent roles as a count; service agent roles must not be granted to principals other than service agents.
- Source: https://docs.cloud.google.com/iam/docs/roles-permissions/dataflow (CC BY 4.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
