---
source: https://docs.cloud.google.com/iam/docs/roles-permissions/essentialcontacts
---

# Essential Contacts IAM roles and permissions

## Signature / Usage

Predefined roles of `essentialcontacts` (role ID, description, included permissions) and, for each permission of this service, the roles that contain it. The permissions table covers only the permissions the official page lists for this service (the `essentialcontacts.*` namespace).

### Roles

#### Essential Contacts Admin (`roles/essentialcontacts.admin`)

- Full access to all essential contacts
- Permissions (6): `essentialcontacts.contacts.create`, `essentialcontacts.contacts.delete`, `essentialcontacts.contacts.get`, `essentialcontacts.contacts.list`, `essentialcontacts.contacts.send`, `essentialcontacts.contacts.update`

#### Essential Contacts Viewer (`roles/essentialcontacts.viewer`)

- Viewer for all essential contacts
- Permissions (2): `essentialcontacts.contacts.get`, `essentialcontacts.contacts.list`

### Example: inspect a role

Generated example (not in the official docs) describing the first role on this page; it reads the role definition and does not change any IAM policy:

```bash
gcloud iam roles describe roles/essentialcontacts.admin
```

This page gives no grant command: choose the least-privileged role that covers the task, and grant it on the narrowest resource the role supports (this role entry does not list its lowest-level resources). To check whether a role can be granted on a specific resource narrower than the project, list the roles grantable on that resource with `gcloud iam list-grantable-roles RESOURCE`, where `RESOURCE` is the full resource name or URI (the command is covered by the gcp-foundation skill).

## Options / Props

### Permissions and the roles that contain them

| Permission | Roles |
|---|---|
| `essentialcontacts.contacts.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/essentialcontacts.admin`, `roles/resourcemanager.folderAdmin`, `roles/resourcemanager.organizationAdmin` |
| `essentialcontacts.contacts.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/essentialcontacts.admin`, `roles/resourcemanager.folderAdmin`, `roles/resourcemanager.organizationAdmin` |
| `essentialcontacts.contacts.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/essentialcontacts.admin`, `roles/essentialcontacts.viewer`, `roles/resourcemanager.folderAdmin`, `roles/resourcemanager.organizationAdmin`, `roles/iam.supportUser`, `roles/resourcemanager.folderCreator`, `roles/resourcemanager.folderEditor`, `roles/resourcemanager.folderViewer` |
| `essentialcontacts.contacts.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/essentialcontacts.admin`, `roles/essentialcontacts.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/resourcemanager.folderAdmin`, `roles/resourcemanager.organizationAdmin`, `roles/iam.securityAuditor`, `roles/iam.supportUser`, `roles/resourcemanager.folderCreator`, `roles/resourcemanager.folderEditor`, `roles/resourcemanager.folderViewer`, `roles/wiz.cloudInventoryViewer` |
| `essentialcontacts.contacts.send` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/essentialcontacts.admin`, `roles/resourcemanager.folderAdmin`, `roles/resourcemanager.organizationAdmin` |
| `essentialcontacts.contacts.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/essentialcontacts.admin`, `roles/resourcemanager.folderAdmin`, `roles/resourcemanager.organizationAdmin` |

## Notes

- Roles and permissions of the `essentialcontacts` service from the IAM roles and permissions reference (retrieved 2026-11-14); role names, descriptions and permission lists are verbatim, regrouped per role. The `service.resource.*` group headings of the official page are omitted from the per-role lists and counts, because they are collapsible headings, not permissions.
- The permissions table lists role IDs only (role names and links are on the official page) and gives service agent roles as a count; service agent roles must not be granted to principals other than service agents.
- Source: https://docs.cloud.google.com/iam/docs/roles-permissions/essentialcontacts (CC BY 4.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
