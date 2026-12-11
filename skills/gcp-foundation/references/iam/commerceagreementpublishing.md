---
source: https://docs.cloud.google.com/iam/docs/roles-permissions/commerceagreementpublishing
---

# Commerce Agreement Publishing IAM roles and permissions

## Signature / Usage

Predefined roles of `commerceagreementpublishing` (role ID, description, included permissions) and, for each permission of this service, the roles that contain it. The permissions table covers only the permissions the official page lists for this service (the `commerceagreementpublishing.*` namespace). Roles can also include permissions of other services (for example `resourcemanager.projects.get` in `roles/commerceagreementpublishing.admin`); those appear only in the per-role Permissions lists, so a permission missing from the table is not evidence that no role grants it.

### Roles

#### Commerce Agreement Publishing Admin (`roles/commerceagreementpublishing.admin`)

- Launch stage: Beta
- Admin of Commerce Agreement Publishing service
- Permissions (12): `commerceagreementpublishing.agreements.create`, `commerceagreementpublishing.agreements.delete`, `commerceagreementpublishing.agreements.get`, `commerceagreementpublishing.agreements.list`, `commerceagreementpublishing.agreements.update`, `commerceagreementpublishing.documents.create`, `commerceagreementpublishing.documents.delete`, `commerceagreementpublishing.documents.get`, `commerceagreementpublishing.documents.list`, `commerceagreementpublishing.documents.update`, `resourcemanager.projects.get`, `resourcemanager.projects.list`

#### Commerce Agreement Publishing Viewer (`roles/commerceagreementpublishing.viewer`)

- Launch stage: Beta
- Viewer of Commerce Agreement Publishing service
- Permissions (6): `commerceagreementpublishing.agreements.get`, `commerceagreementpublishing.agreements.list`, `commerceagreementpublishing.documents.get`, `commerceagreementpublishing.documents.list`, `resourcemanager.projects.get`, `resourcemanager.projects.list`

### Example: inspect a role

Generated example (not in the official docs) describing the first role on this page; it reads the role definition and does not change any IAM policy:

```bash
gcloud iam roles describe roles/commerceagreementpublishing.admin
```

This page gives no grant command: choose the least-privileged role that covers the task, and grant it on the narrowest resource the role supports (this role entry does not list its lowest-level resources). To check whether a role can be granted on a specific resource narrower than the project, list the roles grantable on that resource with `gcloud iam list-grantable-roles RESOURCE`, where `RESOURCE` is the full resource name or URI (the command is covered by the gcp-foundation skill).

## Options / Props

### Permissions and the roles that contain them

| Permission | Roles |
|---|---|
| `commerceagreementpublishing.agreements.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/commerceagreementpublishing.admin`, `roles/commercepricemanagement.privateOffersAdmin` |
| `commerceagreementpublishing.agreements.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/commerceagreementpublishing.admin`, `roles/commercepricemanagement.privateOffersAdmin` |
| `commerceagreementpublishing.agreements.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/commerceagreementpublishing.admin`, `roles/commerceagreementpublishing.viewer`, `roles/commercepricemanagement.editor`, `roles/commercepricemanagement.viewer`, `roles/commercepricemanagement.privateOffersAdmin`, `roles/iam.supportUser` |
| `commerceagreementpublishing.agreements.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/commerceagreementpublishing.admin`, `roles/commerceagreementpublishing.viewer`, `roles/commercepricemanagement.editor`, `roles/commercepricemanagement.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/commercepricemanagement.privateOffersAdmin`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `commerceagreementpublishing.agreements.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/commerceagreementpublishing.admin`, `roles/commercepricemanagement.privateOffersAdmin` |
| `commerceagreementpublishing.documents.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/commerceagreementpublishing.admin`, `roles/commercepricemanagement.privateOffersAdmin` |
| `commerceagreementpublishing.documents.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/commerceagreementpublishing.admin`, `roles/commercepricemanagement.privateOffersAdmin` |
| `commerceagreementpublishing.documents.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/commerceagreementpublishing.admin`, `roles/commerceagreementpublishing.viewer`, `roles/commercepricemanagement.editor`, `roles/commercepricemanagement.viewer`, `roles/commercepricemanagement.privateOffersAdmin`, `roles/iam.supportUser` |
| `commerceagreementpublishing.documents.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/commerceagreementpublishing.admin`, `roles/commerceagreementpublishing.viewer`, `roles/commercepricemanagement.editor`, `roles/commercepricemanagement.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/commercepricemanagement.privateOffersAdmin`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `commerceagreementpublishing.documents.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/commerceagreementpublishing.admin`, `roles/commercepricemanagement.privateOffersAdmin` |

## Notes

- Roles and permissions of the `commerceagreementpublishing` service from the IAM roles and permissions reference (retrieved 2026-11-14); role names, descriptions and permission lists are verbatim, regrouped per role. The `service.resource.*` group headings of the official page are omitted from the per-role lists and counts, because they are collapsible headings, not permissions.
- The permissions table lists role IDs only (role names and links are on the official page) and gives service agent roles as a count; service agent roles must not be granted to principals other than service agents.
- Source: https://docs.cloud.google.com/iam/docs/roles-permissions/commerceagreementpublishing (CC BY 4.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
