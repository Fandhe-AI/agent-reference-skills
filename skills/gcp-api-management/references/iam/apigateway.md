---
source: https://docs.cloud.google.com/iam/docs/roles-permissions/apigateway
---

# API Gateway IAM roles and permissions

## Signature / Usage

Predefined roles of `apigateway` (role ID, description, included permissions) and, for each permission of this service, the roles that contain it. The permissions table covers only the permissions the official page lists for this service (the `apigateway.*` namespace). Roles can also include permissions of other services (for example `apihub.runTimeProjectAttachments.list` in `roles/apigateway.admin`); those appear only in the per-role Permissions lists, so a permission missing from the table is not evidence that no role grants it.

### Roles

#### ApiGateway Admin (`roles/apigateway.admin`)

- Full access to ApiGateway and related resources.
- Permissions (54): `apigateway.apiconfigs.create`, `apigateway.apiconfigs.delete`, `apigateway.apiconfigs.get`, `apigateway.apiconfigs.getIamPolicy`, `apigateway.apiconfigs.list`, `apigateway.apiconfigs.setIamPolicy`, `apigateway.apiconfigs.update`, `apigateway.apis.create`, `apigateway.apis.createTagBinding`, `apigateway.apis.delete`, `apigateway.apis.deleteTagBinding`, `apigateway.apis.get`, `apigateway.apis.getIamPolicy`, `apigateway.apis.list`, `apigateway.apis.listEffectiveTags`, `apigateway.apis.listTagBindings`, `apigateway.apis.setIamPolicy`, `apigateway.apis.update`, `apigateway.gateways.create`, `apigateway.gateways.createTagBinding`, `apigateway.gateways.delete`, `apigateway.gateways.deleteTagBinding`, `apigateway.gateways.get`, `apigateway.gateways.getIamPolicy`, `apigateway.gateways.list`, `apigateway.gateways.listEffectiveTags`, `apigateway.gateways.listTagBindings`, `apigateway.gateways.setIamPolicy`, `apigateway.gateways.update`, `apigateway.locations.get`, `apigateway.locations.list`, `apigateway.operations.cancel`, `apigateway.operations.delete`, `apigateway.operations.get`, `apigateway.operations.list`, `apihub.runTimeProjectAttachments.list`, `monitoring.metricDescriptors.list`, `monitoring.monitoredResourceDescriptors.get`, `monitoring.timeSeries.list`, `resourcemanager.projects.get`, `resourcemanager.projects.list`, `servicemanagement.services.get`, `serviceusage.catalogs.listMembers`, `serviceusage.consumerpolicy.analyze`, `serviceusage.consumerpolicy.get`, `serviceusage.effectivepolicy.get`, `serviceusage.groups.list`, `serviceusage.groups.listExpandedMembers`, `serviceusage.groups.listMembers`, `serviceusage.services.get`, `serviceusage.services.list`, `serviceusage.services.listApis`, `serviceusage.services.listDependentServices`, `serviceusage.values.test`

#### ApiGateway Editor (`roles/apigateway.editor`)

- Editor role for ApiGateway
- Permissions (47): `apigateway.apiconfigs.create`, `apigateway.apiconfigs.delete`, `apigateway.apiconfigs.get`, `apigateway.apiconfigs.getIamPolicy`, `apigateway.apiconfigs.list`, `apigateway.apiconfigs.update`, `apigateway.apis.create`, `apigateway.apis.delete`, `apigateway.apis.get`, `apigateway.apis.getIamPolicy`, `apigateway.apis.list`, `apigateway.apis.listEffectiveTags`, `apigateway.apis.listTagBindings`, `apigateway.apis.update`, `apigateway.gateways.create`, `apigateway.gateways.delete`, `apigateway.gateways.get`, `apigateway.gateways.getIamPolicy`, `apigateway.gateways.list`, `apigateway.gateways.listEffectiveTags`, `apigateway.gateways.listTagBindings`, `apigateway.gateways.update`, `apigateway.locations.get`, `apigateway.locations.list`, `apigateway.operations.cancel`, `apigateway.operations.delete`, `apigateway.operations.get`, `apigateway.operations.list`, `apihub.runTimeProjectAttachments.list`, `monitoring.metricDescriptors.list`, `monitoring.monitoredResourceDescriptors.get`, `monitoring.timeSeries.list`, `resourcemanager.projects.get`, `resourcemanager.projects.list`, `servicemanagement.services.get`, `serviceusage.catalogs.listMembers`, `serviceusage.consumerpolicy.analyze`, `serviceusage.consumerpolicy.get`, `serviceusage.effectivepolicy.get`, `serviceusage.groups.list`, `serviceusage.groups.listExpandedMembers`, `serviceusage.groups.listMembers`, `serviceusage.services.get`, `serviceusage.services.list`, `serviceusage.services.listApis`, `serviceusage.services.listDependentServices`, `serviceusage.values.test`

#### ApiGateway Viewer (`roles/apigateway.viewer`)

- Read-only access to ApiGateway and related resources.
- Permissions (36): `apigateway.apiconfigs.get`, `apigateway.apiconfigs.getIamPolicy`, `apigateway.apiconfigs.list`, `apigateway.apis.get`, `apigateway.apis.getIamPolicy`, `apigateway.apis.list`, `apigateway.apis.listEffectiveTags`, `apigateway.apis.listTagBindings`, `apigateway.gateways.get`, `apigateway.gateways.getIamPolicy`, `apigateway.gateways.list`, `apigateway.gateways.listEffectiveTags`, `apigateway.gateways.listTagBindings`, `apigateway.locations.get`, `apigateway.locations.list`, `apigateway.operations.get`, `apigateway.operations.list`, `apihub.runTimeProjectAttachments.list`, `monitoring.metricDescriptors.list`, `monitoring.monitoredResourceDescriptors.get`, `monitoring.timeSeries.list`, `resourcemanager.projects.get`, `resourcemanager.projects.list`, `servicemanagement.services.get`, `serviceusage.catalogs.listMembers`, `serviceusage.consumerpolicy.analyze`, `serviceusage.consumerpolicy.get`, `serviceusage.effectivepolicy.get`, `serviceusage.groups.list`, `serviceusage.groups.listExpandedMembers`, `serviceusage.groups.listMembers`, `serviceusage.services.get`, `serviceusage.services.list`, `serviceusage.services.listApis`, `serviceusage.services.listDependentServices`, `serviceusage.values.test`

#### Cloud API Gateway Service Agent (`roles/apigateway.serviceAgent`)

- Gives Cloud API Gateway service account access to Service Management check and reports as well as impersonation on user-specified service accounts.
- **Warning:** Do not grant service agent roles to any principals except service agents (https://docs.cloud.google.com/iam/docs/service-agents).
- Permissions (5): `iam.serviceAccounts.getAccessToken`, `iam.serviceAccounts.getOpenIdToken`, `servicemanagement.services.check`, `servicemanagement.services.quota`, `servicemanagement.services.report`

#### Cloud API Gateway Management Service Agent (`roles/apigateway_management.serviceAgent`)

- Gives Cloud API Gateway service account access to retrieve a Service configuration.
- **Warning:** Do not grant service agent roles to any principals except service agents (https://docs.cloud.google.com/iam/docs/service-agents).
- Permissions (17): `iam.serviceAccounts.get`, `servicemanagement.services.create`, `servicemanagement.services.delete`, `servicemanagement.services.get`, `servicemanagement.services.list`, `servicemanagement.services.update`, `serviceusage.catalogs.listMembers`, `serviceusage.consumerpolicy.analyze`, `serviceusage.consumerpolicy.get`, `serviceusage.effectivepolicy.get`, `serviceusage.groups.list`, `serviceusage.groups.listExpandedMembers`, `serviceusage.groups.listMembers`, `serviceusage.services.get`, `serviceusage.services.listApis`, `serviceusage.services.listDependentServices`, `serviceusage.values.test`

### Example: inspect a role

Generated example (not in the official docs) describing the first role on this page; it reads the role definition and does not change any IAM policy:

```bash
gcloud iam roles describe roles/apigateway.admin
```

This page gives no grant command: choose the least-privileged role that covers the task, and grant it on the narrowest resource the role supports (this role entry does not list its lowest-level resources). To check whether a role can be granted on a specific resource narrower than the project, list the roles grantable on that resource with `gcloud iam list-grantable-roles RESOURCE`, where `RESOURCE` is the full resource name or URI (the command is covered by the gcp-foundation skill).

## Options / Props

### Permissions and the roles that contain them

| Permission | Roles |
|---|---|
| `apigateway.apiconfigs.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/apigateway.admin`, `roles/apigateway.editor` |
| `apigateway.apiconfigs.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/apigateway.admin`, `roles/apigateway.editor` |
| `apigateway.apiconfigs.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/apigateway.admin`, `roles/apigateway.editor`, `roles/apigateway.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser`, `roles/wiz.cloudInventoryViewer` (+1 service agent role) |
| `apigateway.apiconfigs.getIamPolicy` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/apigateway.admin`, `roles/apigateway.editor`, `roles/apigateway.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `apigateway.apiconfigs.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/apigateway.admin`, `roles/apigateway.editor`, `roles/apigateway.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser`, `roles/wiz.cloudInventoryViewer` |
| `apigateway.apiconfigs.setIamPolicy` | `roles/admin`, `roles/owner`, `roles/apigateway.admin`, `roles/iam.securityAdmin` |
| `apigateway.apiconfigs.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/apigateway.admin`, `roles/apigateway.editor` |
| `apigateway.apis.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/apigateway.admin`, `roles/apigateway.editor` |
| `apigateway.apis.createTagBinding` | `roles/admin`, `roles/owner`, `roles/apigateway.admin`, `roles/resourcemanager.tagUser`, `roles/dlp.orgdriver`, `roles/dlp.projectdriver` |
| `apigateway.apis.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/apigateway.admin`, `roles/apigateway.editor` |
| `apigateway.apis.deleteTagBinding` | `roles/admin`, `roles/owner`, `roles/apigateway.admin`, `roles/resourcemanager.tagUser`, `roles/dlp.orgdriver`, `roles/dlp.projectdriver` |
| `apigateway.apis.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/apigateway.admin`, `roles/apigateway.editor`, `roles/apigateway.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `apigateway.apis.getIamPolicy` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/apigateway.admin`, `roles/apigateway.editor`, `roles/apigateway.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `apigateway.apis.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/apigateway.admin`, `roles/apigateway.editor`, `roles/apigateway.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser`, `roles/wiz.cloudInventoryViewer` |
| `apigateway.apis.listEffectiveTags` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/apigateway.admin`, `roles/apigateway.editor`, `roles/apigateway.viewer`, `roles/resourcemanager.tagUser`, `roles/resourcemanager.tagViewer`, `roles/dlp.orgdriver`, `roles/dlp.projectdriver`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `apigateway.apis.listTagBindings` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/apigateway.admin`, `roles/apigateway.editor`, `roles/apigateway.viewer`, `roles/resourcemanager.tagUser`, `roles/resourcemanager.tagViewer`, `roles/dlp.orgdriver`, `roles/dlp.projectdriver`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `apigateway.apis.setIamPolicy` | `roles/admin`, `roles/owner`, `roles/apigateway.admin`, `roles/iam.securityAdmin` |
| `apigateway.apis.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/apigateway.admin`, `roles/apigateway.editor` |
| `apigateway.gateways.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/apigateway.admin`, `roles/apigateway.editor` |
| `apigateway.gateways.createTagBinding` | `roles/admin`, `roles/owner`, `roles/apigateway.admin`, `roles/resourcemanager.tagUser`, `roles/dlp.orgdriver`, `roles/dlp.projectdriver` |
| `apigateway.gateways.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/apigateway.admin`, `roles/apigateway.editor` |
| `apigateway.gateways.deleteTagBinding` | `roles/admin`, `roles/owner`, `roles/apigateway.admin`, `roles/resourcemanager.tagUser`, `roles/dlp.orgdriver`, `roles/dlp.projectdriver` |
| `apigateway.gateways.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/apigateway.admin`, `roles/apigateway.editor`, `roles/apigateway.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `apigateway.gateways.getIamPolicy` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/apigateway.admin`, `roles/apigateway.editor`, `roles/apigateway.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `apigateway.gateways.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/apigateway.admin`, `roles/apigateway.editor`, `roles/apigateway.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser`, `roles/wiz.cloudInventoryViewer` |
| `apigateway.gateways.listEffectiveTags` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/apigateway.admin`, `roles/apigateway.editor`, `roles/apigateway.viewer`, `roles/resourcemanager.tagUser`, `roles/resourcemanager.tagViewer`, `roles/dlp.orgdriver`, `roles/dlp.projectdriver`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `apigateway.gateways.listTagBindings` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/apigateway.admin`, `roles/apigateway.editor`, `roles/apigateway.viewer`, `roles/resourcemanager.tagUser`, `roles/resourcemanager.tagViewer`, `roles/dlp.orgdriver`, `roles/dlp.projectdriver`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `apigateway.gateways.setIamPolicy` | `roles/admin`, `roles/owner`, `roles/apigateway.admin`, `roles/iam.securityAdmin` |
| `apigateway.gateways.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/apigateway.admin`, `roles/apigateway.editor` |
| `apigateway.locations.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/apigateway.admin`, `roles/apigateway.editor`, `roles/apigateway.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `apigateway.locations.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/apigateway.admin`, `roles/apigateway.editor`, `roles/apigateway.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `apigateway.operations.cancel` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/apigateway.admin`, `roles/apigateway.editor` |
| `apigateway.operations.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/apigateway.admin`, `roles/apigateway.editor` |
| `apigateway.operations.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/apigateway.admin`, `roles/apigateway.editor`, `roles/apigateway.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `apigateway.operations.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/apigateway.admin`, `roles/apigateway.editor`, `roles/apigateway.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |

## Notes

- Roles and permissions of the `apigateway` service from the IAM roles and permissions reference (retrieved 2026-12-23); role names, descriptions and permission lists are verbatim, regrouped per role. The `service.resource.*` group headings of the official page are omitted from the per-role lists and counts, because they are collapsible headings, not permissions.
- The permissions table lists role IDs only (role names and links are on the official page) and gives service agent roles as a count; service agent roles must not be granted to principals other than service agents.
- Source: https://docs.cloud.google.com/iam/docs/roles-permissions/apigateway (CC BY 4.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
