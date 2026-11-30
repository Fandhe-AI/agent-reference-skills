---
source: https://docs.cloud.google.com/iam/docs/roles-permissions/vmwareengine
---

# Google Cloud VMware Engine IAM roles and permissions (part 2/2)

## Signature / Usage

For each permission of `vmwareengine`, the roles that contain it (continued index). Role IDs, descriptions and included permissions are on [vmwareengine-1.md](./vmwareengine-1.md). The permissions table covers only the permissions the official page lists for this service (the `vmwareengine.*` namespace). Roles can also include permissions of other services (for example `resourcemanager.projects.get` in `roles/vmwareengine.admin`); those appear only in the per-role Permissions lists, so a permission missing from the table is not evidence that no role grants it.

### Example: inspect a role that contains these permissions

Generated example (not in the official docs) describing `roles/vmwareengine.admin`, the first role of this service listed in the table below; it reads the role definition and does not change any IAM policy:

```bash
gcloud iam roles describe roles/vmwareengine.admin
```

## Options / Props

### Permissions and the roles that contain them (continued)

| Permission | Roles |
|---|---|
| `vmwareengine.vmwareEngineNetworks.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/vmwareengine.admin`, `roles/vmwareengine.editor`, `roles/vmwareengine.vmwareengineAdmin` |
| `vmwareengine.vmwareEngineNetworks.deleteTagBinding` | `roles/admin`, `roles/owner`, `roles/resourcemanager.tagUser`, `roles/vmwareengine.admin`, `roles/dlp.orgdriver`, `roles/dlp.projectdriver`, `roles/vmwareengine.vmwareengineAdmin` |
| `vmwareengine.vmwareEngineNetworks.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/vmwareengine.admin`, `roles/vmwareengine.editor`, `roles/vmwareengine.viewer`, `roles/iam.supportUser`, `roles/vmwareengine.vmwareengineAdmin`, `roles/vmwareengine.vmwareenginePrivilegedUser`, `roles/vmwareengine.vmwareengineViewer` |
| `vmwareengine.vmwareEngineNetworks.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/vmwareengine.admin`, `roles/vmwareengine.editor`, `roles/vmwareengine.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser`, `roles/vmwareengine.vmwareengineAdmin`, `roles/vmwareengine.vmwareenginePrivilegedUser`, `roles/vmwareengine.vmwareengineViewer` |
| `vmwareengine.vmwareEngineNetworks.listEffectiveTags` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/resourcemanager.tagUser`, `roles/resourcemanager.tagViewer`, `roles/vmwareengine.admin`, `roles/vmwareengine.editor`, `roles/vmwareengine.viewer`, `roles/dlp.orgdriver`, `roles/dlp.projectdriver`, `roles/iam.securityAuditor`, `roles/iam.supportUser`, `roles/vmwareengine.vmwareengineAdmin`, `roles/vmwareengine.vmwareenginePrivilegedUser`, `roles/vmwareengine.vmwareengineViewer` |
| `vmwareengine.vmwareEngineNetworks.listTagBindings` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/resourcemanager.tagUser`, `roles/resourcemanager.tagViewer`, `roles/vmwareengine.admin`, `roles/vmwareengine.editor`, `roles/vmwareengine.viewer`, `roles/dlp.orgdriver`, `roles/dlp.projectdriver`, `roles/iam.securityAuditor`, `roles/iam.supportUser`, `roles/vmwareengine.vmwareengineAdmin`, `roles/vmwareengine.vmwareenginePrivilegedUser`, `roles/vmwareengine.vmwareengineViewer` |
| `vmwareengine.vmwareEngineNetworks.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/vmwareengine.admin`, `roles/vmwareengine.editor`, `roles/vmwareengine.vmwareengineAdmin` |

## Notes

- Roles and permissions of the `vmwareengine` service from the IAM roles and permissions reference (retrieved 2026-11-14); role names, descriptions and permission lists are verbatim, regrouped per role. The `service.resource.*` group headings of the official page are omitted from the per-role lists and counts, because they are collapsible headings, not permissions.
- The permissions table lists role IDs only (role names and links are on the official page) and gives service agent roles as a count; service agent roles must not be granted to principals other than service agents.
- Source: https://docs.cloud.google.com/iam/docs/roles-permissions/vmwareengine (CC BY 4.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
