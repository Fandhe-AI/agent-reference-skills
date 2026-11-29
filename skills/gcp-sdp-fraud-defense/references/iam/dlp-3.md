---
source: https://docs.cloud.google.com/iam/docs/roles-permissions/dlp
---

# Sensitive Data Protection IAM roles and permissions (part 3/5)

## Signature / Usage

Predefined roles of `dlp` (role ID, description, included permissions). The index of permissions and the roles that contain them is on [dlp-5.md](./dlp-5.md). The permissions table covers only the permissions the official page lists for this service (the `dlp.*` namespace). Roles can also include permissions of other services (for example `resourcemanager.projects.get` in `roles/dlp.admin`); those appear only in the per-role Permissions lists, so a permission missing from the table is not evidence that no role grants it.

### Roles

#### DLP Project Data Profiles Reader (`roles/dlp.projectDataProfilesReader`)

- Read DLP project profiles.
- Permissions (2): `dlp.projectDataProfiles.get`, `dlp.projectDataProfiles.list`

### Example: inspect a role

Generated example (not in the official docs) describing the first role on this page; it reads the role definition and does not change any IAM policy:

```bash
gcloud iam roles describe roles/dlp.projectDataProfilesReader
```

This page gives no grant command: choose the least-privileged role that covers the task, and grant it on the narrowest resource the role supports (this role entry does not list its lowest-level resources). To check whether a role can be granted on a specific resource narrower than the project, list the roles grantable on that resource with `gcloud iam list-grantable-roles RESOURCE`, where `RESOURCE` is the full resource name or URI (the command is covered by the gcp-foundation skill).

## Notes

- Roles and permissions of the `dlp` service from the IAM roles and permissions reference (retrieved 2026-11-14); role names, descriptions and permission lists are verbatim, regrouped per role. The `service.resource.*` group headings of the official page are omitted from the per-role lists and counts, because they are collapsible headings, not permissions.
- The permissions table lists role IDs only (role names and links are on the official page) and gives service agent roles as a count; service agent roles must not be granted to principals other than service agents.
- Source: https://docs.cloud.google.com/iam/docs/roles-permissions/dlp (CC BY 4.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
