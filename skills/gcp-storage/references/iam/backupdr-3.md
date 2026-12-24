---
source: https://docs.cloud.google.com/iam/docs/roles-permissions/backupdr
---

# Backup and Disaster Recovery IAM roles and permissions (part 3/3)

## Signature / Usage

For each permission of `backupdr`, the roles that contain it (continued index). Role IDs, descriptions and included permissions are on [backupdr-1.md](./backupdr-1.md). The permissions table covers only the permissions the official page lists for this service (the `backupdr.*` namespace). Roles can also include permissions of other services (for example `cloudkms.keyHandles.create` in `roles/backupdr.admin`); those appear only in the per-role Permissions lists, so a permission missing from the table is not evidence that no role grants it.

### Example: inspect a role that contains these permissions

Generated example (not in the official docs) describing `roles/backupdr.admin`, the first role of this service listed in the table below; it reads the role definition and does not change any IAM policy:

```bash
gcloud iam roles describe roles/backupdr.admin
```

## Options / Props

### Permissions and the roles that contain them (continued)

| Permission | Roles |
|---|---|
| `backupdr.restoreVerificationPlanAssociations.createForCloudSqlInstance` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/backupdr.admin`, `roles/backupdr.editor`, `roles/backupdr.restoreUser`, `roles/backupdr.userv2` |
| `backupdr.restoreVerificationPlanAssociations.createForComputeDisk` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/backupdr.admin`, `roles/backupdr.editor`, `roles/backupdr.restoreUser`, `roles/backupdr.userv2` |
| `backupdr.restoreVerificationPlanAssociations.createForComputeInstance` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/backupdr.admin`, `roles/backupdr.editor`, `roles/backupdr.restoreUser`, `roles/backupdr.userv2` |
| `backupdr.restoreVerificationPlanAssociations.deleteForCloudSqlInstance` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/backupdr.admin`, `roles/backupdr.editor`, `roles/backupdr.restoreUser`, `roles/backupdr.userv2` |
| `backupdr.restoreVerificationPlanAssociations.deleteForComputeDisk` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/backupdr.admin`, `roles/backupdr.editor`, `roles/backupdr.restoreUser`, `roles/backupdr.userv2` |
| `backupdr.restoreVerificationPlanAssociations.deleteForComputeInstance` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/backupdr.admin`, `roles/backupdr.editor`, `roles/backupdr.restoreUser`, `roles/backupdr.userv2` |
| `backupdr.restoreVerificationPlanAssociations.getForCloudSqlInstance` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/backupdr.admin`, `roles/backupdr.editor`, `roles/backupdr.viewer`, `roles/backupdr.restoreUser`, `roles/backupdr.userv2`, `roles/iam.supportUser` |
| `backupdr.restoreVerificationPlanAssociations.getForComputeDisk` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/backupdr.admin`, `roles/backupdr.editor`, `roles/backupdr.viewer`, `roles/backupdr.restoreUser`, `roles/backupdr.userv2`, `roles/iam.supportUser` |
| `backupdr.restoreVerificationPlanAssociations.getForComputeInstance` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/backupdr.admin`, `roles/backupdr.editor`, `roles/backupdr.viewer`, `roles/backupdr.restoreUser`, `roles/backupdr.userv2`, `roles/iam.supportUser` |
| `backupdr.restoreVerificationPlanAssociations.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/backupdr.admin`, `roles/backupdr.editor`, `roles/backupdr.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/backupdr.restoreUser`, `roles/backupdr.userv2`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `backupdr.restoreVerificationPlanAssociations.triggerRestoreVerificationForCloudSqlInstance` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/backupdr.admin`, `roles/backupdr.editor`, `roles/backupdr.restoreUser`, `roles/backupdr.userv2` |
| `backupdr.restoreVerificationPlanAssociations.triggerRestoreVerificationForComputeDisk` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/backupdr.admin`, `roles/backupdr.editor`, `roles/backupdr.restoreUser`, `roles/backupdr.userv2` |
| `backupdr.restoreVerificationPlanAssociations.triggerRestoreVerificationForComputeInstance` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/backupdr.admin`, `roles/backupdr.editor`, `roles/backupdr.restoreUser`, `roles/backupdr.userv2` |
| `backupdr.restoreVerificationPlans.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/backupdr.admin`, `roles/backupdr.editor`, `roles/backupdr.restoreUser`, `roles/backupdr.userv2` |
| `backupdr.restoreVerificationPlans.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/backupdr.admin`, `roles/backupdr.editor`, `roles/backupdr.restoreUser`, `roles/backupdr.userv2` |
| `backupdr.restoreVerificationPlans.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/backupdr.admin`, `roles/backupdr.editor`, `roles/backupdr.viewer`, `roles/backupdr.restoreUser`, `roles/backupdr.userv2`, `roles/iam.supportUser` |
| `backupdr.restoreVerificationPlans.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/backupdr.admin`, `roles/backupdr.editor`, `roles/backupdr.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/backupdr.restoreUser`, `roles/backupdr.userv2`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `backupdr.serviceConfig.initialize` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/alloydb.admin`, `roles/backupdr.admin`, `roles/backupdr.editor`, `roles/cloudsql.admin`, `roles/compute.admin`, `roles/compute.instanceAdmin`, `roles/compute.instanceAdmin.v1`, `roles/file.admin`, `roles/file.editor`, `roles/netapp.admin`, `roles/alloydb.backupDrAdmin`, `roles/iam.databasesAdmin`, `roles/iam.infrastructureAdmin`, `roles/iam.networkAdmin`, `roles/iam.siteReliabilityEngineer`, `roles/notebooks.legacyAdmin` (+9 service agent roles) |
| `backupdr.trial.end` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/backupdr.admin`, `roles/backupdr.editor` |
| `backupdr.trial.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/backupdr.admin`, `roles/backupdr.editor`, `roles/backupdr.viewer`, `roles/backupdr.user`, `roles/backupdr.userv2`, `roles/iam.supportUser` |
| `backupdr.trial.subscribe` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/backupdr.admin`, `roles/backupdr.editor` |

## Notes

- Roles and permissions of the `backupdr` service from the IAM roles and permissions reference (retrieved 2026-12-23); role names, descriptions and permission lists are verbatim, regrouped per role. The `service.resource.*` group headings of the official page are omitted from the per-role lists and counts, because they are collapsible headings, not permissions.
- The permissions table lists role IDs only (role names and links are on the official page) and gives service agent roles as a count; service agent roles must not be granted to principals other than service agents.
- Source: https://docs.cloud.google.com/iam/docs/roles-permissions/backupdr (CC BY 4.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
