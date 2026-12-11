---
source: https://docs.cloud.google.com/iam/docs/roles-permissions/commerceorggovernance
---

# Commerce Org Governance IAM roles and permissions

## Signature / Usage

Predefined roles of `commerceorggovernance` (role ID, description, included permissions) and, for each permission of this service, the roles that contain it. The permissions table covers only the permissions the official page lists for this service (the `commerceorggovernance.*` namespace). Roles can also include permissions of other services (for example `consumerprocurement.entitlements.get` in `roles/commerceorggovernance.admin`); those appear only in the per-role Permissions lists, so a permission missing from the table is not evidence that no role grants it.

### Roles

#### Commerce Organization Governance Admin (`roles/commerceorggovernance.admin`)

- Launch stage: Beta
- Full access to Organization Governance APIs
- Permissions (22): `commerceorggovernance.collectionRequestApprovals.list`, `commerceorggovernance.collectionRequestApprovals.review`, `commerceorggovernance.collections.create`, `commerceorggovernance.collections.delete`, `commerceorggovernance.collections.get`, `commerceorggovernance.collections.list`, `commerceorggovernance.collections.update`, `commerceorggovernance.consumerSharingPolicies.get`, `commerceorggovernance.consumerSharingPolicies.update`, `commerceorggovernance.organizationSettings.get`, `commerceorggovernance.organizationSettings.update`, `commerceorggovernance.populateCollectionJobs.create`, `commerceorggovernance.populateCollectionJobs.list`, `commerceorggovernance.populateCollectionJobs.run`, `commerceorggovernance.populateCollectionJobs.update`, `commerceorggovernance.services.get`, `commerceorggovernance.services.list`, `commerceorggovernance.services.request`, `consumerprocurement.entitlements.get`, `consumerprocurement.entitlements.list`, `resourcemanager.projects.get`, `resourcemanager.projects.list`

#### Commerce Organization Governance Viewer (`roles/commerceorggovernance.viewer`)

- Launch stage: Beta
- Full access to Organization Governance read-only APIs.
- Permissions (11): `commerceorggovernance.collections.get`, `commerceorggovernance.collections.list`, `commerceorggovernance.consumerSharingPolicies.get`, `commerceorggovernance.organizationSettings.get`, `commerceorggovernance.populateCollectionJobs.list`, `commerceorggovernance.services.get`, `commerceorggovernance.services.list`, `consumerprocurement.entitlements.get`, `consumerprocurement.entitlements.list`, `resourcemanager.projects.get`, `resourcemanager.projects.list`

#### Governed Marketplace User (`roles/commerceorggovernance.user`)

- Launch stage: Beta
- Full access to Governed Marketplace features.
- Permissions (7): `commerceorggovernance.services.get`, `commerceorggovernance.services.list`, `commerceorggovernance.services.request`, `consumerprocurement.entitlements.get`, `consumerprocurement.entitlements.list`, `resourcemanager.projects.get`, `resourcemanager.projects.list`

### Example: inspect a role

Generated example (not in the official docs) describing the first role on this page; it reads the role definition and does not change any IAM policy:

```bash
gcloud iam roles describe roles/commerceorggovernance.admin
```

This page gives no grant command: choose the least-privileged role that covers the task, and grant it on the narrowest resource the role supports (this role entry does not list its lowest-level resources). To check whether a role can be granted on a specific resource narrower than the project, list the roles grantable on that resource with `gcloud iam list-grantable-roles RESOURCE`, where `RESOURCE` is the full resource name or URI (the command is covered by the gcp-foundation skill).

## Options / Props

### Permissions and the roles that contain them

| Permission | Roles |
|---|---|
| `commerceorggovernance.collectionRequestApprovals.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/commerceorggovernance.admin`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/iam.securityAuditor` |
| `commerceorggovernance.collectionRequestApprovals.review` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/commerceorggovernance.admin` |
| `commerceorggovernance.collections.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/commerceorggovernance.admin` |
| `commerceorggovernance.collections.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/commerceorggovernance.admin` |
| `commerceorggovernance.collections.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/commerceorggovernance.admin`, `roles/commerceorggovernance.viewer`, `roles/iam.supportUser` |
| `commerceorggovernance.collections.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/commerceorggovernance.admin`, `roles/commerceorggovernance.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `commerceorggovernance.collections.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/commerceorggovernance.admin` |
| `commerceorggovernance.consumerSharingPolicies.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/commerceorggovernance.admin`, `roles/commerceorggovernance.viewer`, `roles/iam.supportUser` |
| `commerceorggovernance.consumerSharingPolicies.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/commerceorggovernance.admin` |
| `commerceorggovernance.organizationSettings.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/commerceorggovernance.admin`, `roles/commerceorggovernance.viewer`, `roles/cloudprivatecatalogproducer.orgAdmin`, `roles/iam.supportUser` |
| `commerceorggovernance.organizationSettings.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/commerceorggovernance.admin`, `roles/cloudprivatecatalogproducer.orgAdmin` |
| `commerceorggovernance.populateCollectionJobs.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/commerceorggovernance.admin` |
| `commerceorggovernance.populateCollectionJobs.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/commerceorggovernance.admin`, `roles/commerceorggovernance.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `commerceorggovernance.populateCollectionJobs.run` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/commerceorggovernance.admin` |
| `commerceorggovernance.populateCollectionJobs.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/commerceorggovernance.admin` |
| `commerceorggovernance.services.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/commerceorggovernance.admin`, `roles/commerceorggovernance.viewer`, `roles/commerceorggovernance.user`, `roles/iam.supportUser` |
| `commerceorggovernance.services.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/commerceorggovernance.admin`, `roles/commerceorggovernance.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/commerceorggovernance.user`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `commerceorggovernance.services.request` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/commerceorggovernance.admin`, `roles/commerceorggovernance.user` |

## Notes

- Roles and permissions of the `commerceorggovernance` service from the IAM roles and permissions reference (retrieved 2026-11-14); role names, descriptions and permission lists are verbatim, regrouped per role. The `service.resource.*` group headings of the official page are omitted from the per-role lists and counts, because they are collapsible headings, not permissions.
- The permissions table lists role IDs only (role names and links are on the official page) and gives service agent roles as a count; service agent roles must not be granted to principals other than service agents.
- Source: https://docs.cloud.google.com/iam/docs/roles-permissions/commerceorggovernance (CC BY 4.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
