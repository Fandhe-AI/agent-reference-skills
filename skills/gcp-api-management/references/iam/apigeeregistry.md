---
source: https://docs.cloud.google.com/iam/docs/roles-permissions/apigeeregistry
---

# Apigee Registry IAM roles and permissions

## Signature / Usage

Predefined roles of `apigeeregistry` (role ID, description, included permissions) and, for each permission of this service, the roles that contain it. The permissions table covers only the permissions the official page lists for this service (the `apigeeregistry.*` namespace). Roles can also include permissions of other services (for example `resourcemanager.projects.get` in `roles/apigeeregistry.admin`); those appear only in the per-role Permissions lists, so a permission missing from the table is not evidence that no role grants it.

### Roles

#### Cloud Apigee Registry Admin (`roles/apigeeregistry.admin`)

- Launch stage: Beta
- Full access to Cloud Apigee Registry Registry and Runtime resources.
- Permissions (43): `apigeeregistry.apis.create`, `apigeeregistry.apis.delete`, `apigeeregistry.apis.get`, `apigeeregistry.apis.getIamPolicy`, `apigeeregistry.apis.list`, `apigeeregistry.apis.setIamPolicy`, `apigeeregistry.apis.update`, `apigeeregistry.artifacts.create`, `apigeeregistry.artifacts.delete`, `apigeeregistry.artifacts.get`, `apigeeregistry.artifacts.getIamPolicy`, `apigeeregistry.artifacts.list`, `apigeeregistry.artifacts.setIamPolicy`, `apigeeregistry.artifacts.update`, `apigeeregistry.deployments.create`, `apigeeregistry.deployments.delete`, `apigeeregistry.deployments.get`, `apigeeregistry.deployments.list`, `apigeeregistry.deployments.update`, `apigeeregistry.instances.get`, `apigeeregistry.instances.update`, `apigeeregistry.locations.get`, `apigeeregistry.locations.list`, `apigeeregistry.operations.cancel`, `apigeeregistry.operations.delete`, `apigeeregistry.operations.get`, `apigeeregistry.operations.list`, `apigeeregistry.specs.create`, `apigeeregistry.specs.delete`, `apigeeregistry.specs.get`, `apigeeregistry.specs.getIamPolicy`, `apigeeregistry.specs.list`, `apigeeregistry.specs.setIamPolicy`, `apigeeregistry.specs.update`, `apigeeregistry.versions.create`, `apigeeregistry.versions.delete`, `apigeeregistry.versions.get`, `apigeeregistry.versions.getIamPolicy`, `apigeeregistry.versions.list`, `apigeeregistry.versions.setIamPolicy`, `apigeeregistry.versions.update`, `resourcemanager.projects.get`, `resourcemanager.projects.list`

#### Cloud Apigee Registry Editor (`roles/apigeeregistry.editor`)

- Launch stage: Beta
- Edit access to Cloud Apigee Registry Registry resources.
- Permissions (31): `apigeeregistry.apis.create`, `apigeeregistry.apis.delete`, `apigeeregistry.apis.get`, `apigeeregistry.apis.getIamPolicy`, `apigeeregistry.apis.list`, `apigeeregistry.apis.update`, `apigeeregistry.artifacts.create`, `apigeeregistry.artifacts.delete`, `apigeeregistry.artifacts.get`, `apigeeregistry.artifacts.getIamPolicy`, `apigeeregistry.artifacts.list`, `apigeeregistry.artifacts.update`, `apigeeregistry.deployments.create`, `apigeeregistry.deployments.delete`, `apigeeregistry.deployments.get`, `apigeeregistry.deployments.list`, `apigeeregistry.deployments.update`, `apigeeregistry.specs.create`, `apigeeregistry.specs.delete`, `apigeeregistry.specs.get`, `apigeeregistry.specs.getIamPolicy`, `apigeeregistry.specs.list`, `apigeeregistry.specs.update`, `apigeeregistry.versions.create`, `apigeeregistry.versions.delete`, `apigeeregistry.versions.get`, `apigeeregistry.versions.getIamPolicy`, `apigeeregistry.versions.list`, `apigeeregistry.versions.update`, `resourcemanager.projects.get`, `resourcemanager.projects.list`

#### Cloud Apigee Registry Viewer (`roles/apigeeregistry.viewer`)

- Launch stage: Beta
- Read-only access to Cloud Apigee Registry Registry resources.
- Permissions (12): `apigeeregistry.apis.get`, `apigeeregistry.apis.list`, `apigeeregistry.artifacts.get`, `apigeeregistry.artifacts.list`, `apigeeregistry.deployments.get`, `apigeeregistry.deployments.list`, `apigeeregistry.specs.get`, `apigeeregistry.specs.list`, `apigeeregistry.versions.get`, `apigeeregistry.versions.list`, `resourcemanager.projects.get`, `resourcemanager.projects.list`

#### Cloud Apigee Registry Worker (`roles/apigeeregistry.worker`)

- Launch stage: Beta
- The role used by Apigee Registry application workers to read and update Apigee Registry Artifacts.
- Permissions (19): `apigeeregistry.apis.get`, `apigeeregistry.apis.list`, `apigeeregistry.apis.update`, `apigeeregistry.artifacts.create`, `apigeeregistry.artifacts.delete`, `apigeeregistry.artifacts.get`, `apigeeregistry.artifacts.list`, `apigeeregistry.artifacts.update`, `apigeeregistry.deployments.get`, `apigeeregistry.deployments.list`, `apigeeregistry.deployments.update`, `apigeeregistry.specs.get`, `apigeeregistry.specs.list`, `apigeeregistry.specs.update`, `apigeeregistry.versions.get`, `apigeeregistry.versions.list`, `apigeeregistry.versions.update`, `resourcemanager.projects.get`, `resourcemanager.projects.list`

### Example: inspect a role

Generated example (not in the official docs) describing the first role on this page; it reads the role definition and does not change any IAM policy:

```bash
gcloud iam roles describe roles/apigeeregistry.admin
```

This page gives no grant command: choose the least-privileged role that covers the task, and grant it on the narrowest resource the role supports (this role entry does not list its lowest-level resources). To check whether a role can be granted on a specific resource narrower than the project, list the roles grantable on that resource with `gcloud iam list-grantable-roles RESOURCE`, where `RESOURCE` is the full resource name or URI (the command is covered by the gcp-foundation skill).

## Options / Props

### Permissions and the roles that contain them

| Permission | Roles |
|---|---|
| `apigeeregistry.apis.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/apigeeregistry.admin`, `roles/apigeeregistry.editor` |
| `apigeeregistry.apis.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/apigeeregistry.admin`, `roles/apigeeregistry.editor` |
| `apigeeregistry.apis.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/apigeeregistry.admin`, `roles/apigeeregistry.editor`, `roles/apigeeregistry.viewer`, `roles/apigeeregistry.worker`, `roles/iam.supportUser` |
| `apigeeregistry.apis.getIamPolicy` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/apigeeregistry.admin`, `roles/apigeeregistry.editor`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `apigeeregistry.apis.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/apigeeregistry.admin`, `roles/apigeeregistry.editor`, `roles/apigeeregistry.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/apigeeregistry.worker`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `apigeeregistry.apis.setIamPolicy` | `roles/admin`, `roles/owner`, `roles/apigeeregistry.admin`, `roles/iam.securityAdmin` |
| `apigeeregistry.apis.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/apigeeregistry.admin`, `roles/apigeeregistry.editor`, `roles/apigeeregistry.worker` |
| `apigeeregistry.artifacts.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/apigeeregistry.admin`, `roles/apigeeregistry.editor`, `roles/apigeeregistry.worker` |
| `apigeeregistry.artifacts.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/apigeeregistry.admin`, `roles/apigeeregistry.editor`, `roles/apigeeregistry.worker` |
| `apigeeregistry.artifacts.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/apigeeregistry.admin`, `roles/apigeeregistry.editor`, `roles/apigeeregistry.viewer`, `roles/apigeeregistry.worker`, `roles/iam.supportUser` |
| `apigeeregistry.artifacts.getIamPolicy` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/apigeeregistry.admin`, `roles/apigeeregistry.editor`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `apigeeregistry.artifacts.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/apigeeregistry.admin`, `roles/apigeeregistry.editor`, `roles/apigeeregistry.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/apigeeregistry.worker`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `apigeeregistry.artifacts.setIamPolicy` | `roles/admin`, `roles/owner`, `roles/apigeeregistry.admin`, `roles/iam.securityAdmin` |
| `apigeeregistry.artifacts.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/apigeeregistry.admin`, `roles/apigeeregistry.editor`, `roles/apigeeregistry.worker` |
| `apigeeregistry.deployments.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/apigeeregistry.admin`, `roles/apigeeregistry.editor` |
| `apigeeregistry.deployments.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/apigeeregistry.admin`, `roles/apigeeregistry.editor` |
| `apigeeregistry.deployments.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/apigeeregistry.admin`, `roles/apigeeregistry.editor`, `roles/apigeeregistry.viewer`, `roles/apigeeregistry.worker`, `roles/iam.supportUser` |
| `apigeeregistry.deployments.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/apigeeregistry.admin`, `roles/apigeeregistry.editor`, `roles/apigeeregistry.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/apigeeregistry.worker`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `apigeeregistry.deployments.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/apigeeregistry.admin`, `roles/apigeeregistry.editor`, `roles/apigeeregistry.worker` |
| `apigeeregistry.instances.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/apigeeregistry.admin`, `roles/iam.supportUser` |
| `apigeeregistry.instances.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/apigeeregistry.admin` |
| `apigeeregistry.locations.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/apigeeregistry.admin`, `roles/iam.supportUser` |
| `apigeeregistry.locations.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/apigeeregistry.admin`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `apigeeregistry.operations.cancel` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/apigeeregistry.admin` |
| `apigeeregistry.operations.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/apigeeregistry.admin` |
| `apigeeregistry.operations.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/apigeeregistry.admin`, `roles/iam.supportUser` |
| `apigeeregistry.operations.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/apigeeregistry.admin`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `apigeeregistry.specs.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/apigeeregistry.admin`, `roles/apigeeregistry.editor` |
| `apigeeregistry.specs.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/apigeeregistry.admin`, `roles/apigeeregistry.editor` |
| `apigeeregistry.specs.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/apigeeregistry.admin`, `roles/apigeeregistry.editor`, `roles/apigeeregistry.viewer`, `roles/apigeeregistry.worker`, `roles/iam.supportUser` |
| `apigeeregistry.specs.getIamPolicy` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/apigeeregistry.admin`, `roles/apigeeregistry.editor`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `apigeeregistry.specs.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/apigeeregistry.admin`, `roles/apigeeregistry.editor`, `roles/apigeeregistry.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/apigeeregistry.worker`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `apigeeregistry.specs.setIamPolicy` | `roles/admin`, `roles/owner`, `roles/apigeeregistry.admin`, `roles/iam.securityAdmin` |
| `apigeeregistry.specs.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/apigeeregistry.admin`, `roles/apigeeregistry.editor`, `roles/apigeeregistry.worker` |
| `apigeeregistry.versions.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/apigeeregistry.admin`, `roles/apigeeregistry.editor` |
| `apigeeregistry.versions.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/apigeeregistry.admin`, `roles/apigeeregistry.editor` |
| `apigeeregistry.versions.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/apigeeregistry.admin`, `roles/apigeeregistry.editor`, `roles/apigeeregistry.viewer`, `roles/apigeeregistry.worker`, `roles/iam.supportUser` |
| `apigeeregistry.versions.getIamPolicy` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/apigeeregistry.admin`, `roles/apigeeregistry.editor`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `apigeeregistry.versions.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/apigeeregistry.admin`, `roles/apigeeregistry.editor`, `roles/apigeeregistry.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/apigeeregistry.worker`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `apigeeregistry.versions.setIamPolicy` | `roles/admin`, `roles/owner`, `roles/apigeeregistry.admin`, `roles/iam.securityAdmin` |
| `apigeeregistry.versions.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/apigeeregistry.admin`, `roles/apigeeregistry.editor`, `roles/apigeeregistry.worker` |

## Notes

- Roles and permissions of the `apigeeregistry` service from the IAM roles and permissions reference (retrieved 2026-11-14); role names, descriptions and permission lists are verbatim, regrouped per role. The `service.resource.*` group headings of the official page are omitted from the per-role lists and counts, because they are collapsible headings, not permissions.
- The permissions table lists role IDs only (role names and links are on the official page) and gives service agent roles as a count; service agent roles must not be granted to principals other than service agents.
- Source: https://docs.cloud.google.com/iam/docs/roles-permissions/apigeeregistry (CC BY 4.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
