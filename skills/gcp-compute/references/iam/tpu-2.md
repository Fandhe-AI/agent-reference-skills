---
source: https://docs.cloud.google.com/iam/docs/roles-permissions/tpu
---

# Cloud TPU IAM roles and permissions (part 2/2)

## Signature / Usage

For each permission of `tpu`, the roles that contain it (continued index). Role IDs, descriptions and included permissions are on [tpu-1.md](./tpu-1.md). The permissions table covers only the permissions the official page lists for this service (the `tpu.*` namespace). Roles can also include permissions of other services (for example `resourcemanager.projects.get` in `roles/tpu.admin`); those appear only in the per-role Permissions lists, so a permission missing from the table is not evidence that no role grants it.

### Example: inspect a role that contains these permissions

Generated example (not in the official docs) describing `roles/tpu.admin`, the first role of this service listed in the table below; it reads the role definition and does not change any IAM policy:

```bash
gcloud iam roles describe roles/tpu.admin
```

## Options / Props

### Permissions and the roles that contain them (continued)

| Permission | Roles |
|---|---|
| `tpu.runtimeversions.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/tpu.admin`, `roles/tpu.editor`, `roles/tpu.viewer`, `roles/iam.supportUser` |
| `tpu.runtimeversions.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/tpu.admin`, `roles/tpu.editor`, `roles/tpu.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `tpu.tensorflowversions.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/tpu.admin`, `roles/tpu.editor`, `roles/tpu.viewer`, `roles/iam.supportUser` |
| `tpu.tensorflowversions.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/tpu.admin`, `roles/tpu.editor`, `roles/tpu.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |

## Notes

- Roles and permissions of the `tpu` service from the IAM roles and permissions reference (retrieved 2026-12-23); role names, descriptions and permission lists are verbatim, regrouped per role. The `service.resource.*` group headings of the official page are omitted from the per-role lists and counts, because they are collapsible headings, not permissions.
- The permissions table lists role IDs only (role names and links are on the official page) and gives service agent roles as a count; service agent roles must not be granted to principals other than service agents.
- Source: https://docs.cloud.google.com/iam/docs/roles-permissions/tpu (CC BY 4.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
