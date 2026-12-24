---
source: https://docs.cloud.google.com/iam/docs/roles-permissions/designcenter
---

# Application Design Center IAM roles and permissions (part 2/2)

## Signature / Usage

For each permission of `designcenter`, the roles that contain it (continued index). Role IDs, descriptions and included permissions are on [designcenter-1.md](./designcenter-1.md). The permissions table covers only the permissions the official page lists for this service (the `designcenter.*` namespace). Roles can also include permissions of other services (for example `apphub.applications.create` in `roles/designcenter.admin`); those appear only in the per-role Permissions lists, so a permission missing from the table is not evidence that no role grants it.

### Example: inspect a role that contains these permissions

Generated example (not in the official docs) describing `roles/designcenter.admin`, the first role of this service listed in the table below; it reads the role definition and does not change any IAM policy:

```bash
gcloud iam roles describe roles/designcenter.admin
```

## Options / Props

### Permissions and the roles that contain them (continued)

| Permission | Roles |
|---|---|
| `designcenter.spaces.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/designcenter.admin`, `roles/designcenter.editor` |

## Notes

- Roles and permissions of the `designcenter` service from the IAM roles and permissions reference (retrieved 2026-12-23); role names, descriptions and permission lists are verbatim, regrouped per role. The `service.resource.*` group headings of the official page are omitted from the per-role lists and counts, because they are collapsible headings, not permissions.
- The permissions table lists role IDs only (role names and links are on the official page) and gives service agent roles as a count; service agent roles must not be granted to principals other than service agents.
- Source: https://docs.cloud.google.com/iam/docs/roles-permissions/designcenter (CC BY 4.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
