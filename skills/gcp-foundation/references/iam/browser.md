---
source: https://docs.cloud.google.com/iam/docs/roles-permissions/browser
---

# Browser IAM roles and permissions

## Signature / Usage

Predefined roles of `browser` (role ID, description, included permissions). The official page lists no permissions of the `browser` namespace, so this page has no permissions table; the role below contains only permissions of other services.

### Roles

#### Browser (`roles/browser`)

- Read access to browse the hierarchy for a project, including the folder, organization, and allow policy. This role doesn't include permission to view resources in the project. Lowest-level resources where you can grant this role: - Project
- Permissions (6): `resourcemanager.folders.get`, `resourcemanager.folders.list`, `resourcemanager.organizations.get`, `resourcemanager.projects.get`, `resourcemanager.projects.getIamPolicy`, `resourcemanager.projects.list`

### Example: inspect a role

Generated example (not in the official docs) describing the first role on this page; it reads the role definition and does not change any IAM policy:

```bash
gcloud iam roles describe roles/browser
```

This page gives no grant command: choose the least-privileged role that covers the task, and grant it at its lowest-level resource (Project) with `gcloud projects add-iam-policy-binding`. To check whether a role can be granted on a specific resource narrower than the project, list the roles grantable on that resource with `gcloud iam list-grantable-roles RESOURCE`, where `RESOURCE` is the full resource name or URI (the command is covered by the gcp-foundation skill).

## Notes

- Roles and permissions of the `browser` service from the IAM roles and permissions reference (retrieved 2026-12-23); role names, descriptions and permission lists are verbatim, regrouped per role. The `service.resource.*` group headings of the official page are omitted from the per-role lists and counts, because they are collapsible headings, not permissions.
- This service has no permissions table on the official page; service agent roles must not be granted to principals other than service agents.
- Source: https://docs.cloud.google.com/iam/docs/roles-permissions/browser (CC BY 4.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
