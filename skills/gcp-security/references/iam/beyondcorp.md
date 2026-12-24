---
source: https://docs.cloud.google.com/iam/docs/roles-permissions/beyondcorp
---

# Chrome Enterprise Premium IAM roles and permissions

## Signature / Usage

Predefined roles of `beyondcorp` (role ID, description, included permissions) and, for each permission of this service, the roles that contain it. The permissions table covers only the permissions the official page lists for this service (the `beyondcorp.*` namespace). Roles can also include permissions of other services (for example `resourcemanager.projects.get` in `roles/beyondcorp.admin`); those appear only in the per-role Permissions lists, so a permission missing from the table is not evidence that no role grants it.

### Roles

#### Cloud BeyondCorp Admin (`roles/beyondcorp.admin`)

- Launch stage: Beta
- Full access to all Cloud BeyondCorp resources.
- Permissions (61): `beyondcorp.appConnections.create`, `beyondcorp.appConnections.createTagBinding`, `beyondcorp.appConnections.delete`, `beyondcorp.appConnections.deleteTagBinding`, `beyondcorp.appConnections.get`, `beyondcorp.appConnections.getIamPolicy`, `beyondcorp.appConnections.list`, `beyondcorp.appConnections.listEffectiveTags`, `beyondcorp.appConnections.listTagBindings`, `beyondcorp.appConnections.setIamPolicy`, `beyondcorp.appConnections.update`, `beyondcorp.appConnectors.create`, `beyondcorp.appConnectors.createTagBinding`, `beyondcorp.appConnectors.delete`, `beyondcorp.appConnectors.deleteTagBinding`, `beyondcorp.appConnectors.get`, `beyondcorp.appConnectors.getIamPolicy`, `beyondcorp.appConnectors.list`, `beyondcorp.appConnectors.listEffectiveTags`, `beyondcorp.appConnectors.listTagBindings`, `beyondcorp.appConnectors.reportStatus`, `beyondcorp.appConnectors.setIamPolicy`, `beyondcorp.appConnectors.update`, `beyondcorp.appGateways.create`, `beyondcorp.appGateways.createTagBinding`, `beyondcorp.appGateways.delete`, `beyondcorp.appGateways.deleteTagBinding`, `beyondcorp.appGateways.get`, `beyondcorp.appGateways.getIamPolicy`, `beyondcorp.appGateways.list`, `beyondcorp.appGateways.listEffectiveTags`, `beyondcorp.appGateways.listTagBindings`, `beyondcorp.appGateways.setIamPolicy`, `beyondcorp.appGateways.update`, `beyondcorp.locations.get`, `beyondcorp.locations.list`, `beyondcorp.operations.cancel`, `beyondcorp.operations.delete`, `beyondcorp.operations.get`, `beyondcorp.operations.list`, `beyondcorp.securityGateways.create`, `beyondcorp.securityGateways.delete`, `beyondcorp.securityGateways.get`, `beyondcorp.securityGateways.getIamPolicy`, `beyondcorp.securityGateways.list`, `beyondcorp.securityGateways.setIamPolicy`, `beyondcorp.securityGateways.update`, `beyondcorp.sgApplications.create`, `beyondcorp.sgApplications.delete`, `beyondcorp.sgApplications.get`, `beyondcorp.sgApplications.getIamPolicy`, `beyondcorp.sgApplications.list`, `beyondcorp.sgApplications.setIamPolicy`, `beyondcorp.sgApplications.update`, `beyondcorp.subscriptions.create`, `beyondcorp.subscriptions.get`, `beyondcorp.subscriptions.list`, `beyondcorp.subscriptions.terminate`, `beyondcorp.subscriptions.update`, `resourcemanager.projects.get`, `resourcemanager.projects.list`

#### Cloud BeyondCorp Editor (`roles/beyondcorp.editor`)

- Launch stage: Beta
- Editor role for Cloud BeyondCorp
- Permissions (54): `beyondcorp.appConnections.create`, `beyondcorp.appConnections.delete`, `beyondcorp.appConnections.get`, `beyondcorp.appConnections.getIamPolicy`, `beyondcorp.appConnections.list`, `beyondcorp.appConnections.listEffectiveTags`, `beyondcorp.appConnections.listTagBindings`, `beyondcorp.appConnections.update`, `beyondcorp.appConnectors.create`, `beyondcorp.appConnectors.delete`, `beyondcorp.appConnectors.get`, `beyondcorp.appConnectors.getIamPolicy`, `beyondcorp.appConnectors.list`, `beyondcorp.appConnectors.listEffectiveTags`, `beyondcorp.appConnectors.listTagBindings`, `beyondcorp.appConnectors.reportStatus`, `beyondcorp.appConnectors.update`, `beyondcorp.appGateways.create`, `beyondcorp.appGateways.delete`, `beyondcorp.appGateways.get`, `beyondcorp.appGateways.getIamPolicy`, `beyondcorp.appGateways.list`, `beyondcorp.appGateways.listEffectiveTags`, `beyondcorp.appGateways.listTagBindings`, `beyondcorp.appGateways.update`, `beyondcorp.locations.get`, `beyondcorp.locations.list`, `beyondcorp.operations.cancel`, `beyondcorp.operations.delete`, `beyondcorp.operations.get`, `beyondcorp.operations.list`, `beyondcorp.securityGateways.create`, `beyondcorp.securityGateways.delete`, `beyondcorp.securityGateways.get`, `beyondcorp.securityGateways.getIamPolicy`, `beyondcorp.securityGateways.list`, `beyondcorp.securityGateways.networkAccess`, `beyondcorp.securityGateways.routeDiscovery`, `beyondcorp.securityGateways.update`, `beyondcorp.sgApplications.access`, `beyondcorp.sgApplications.create`, `beyondcorp.sgApplications.delete`, `beyondcorp.sgApplications.get`, `beyondcorp.sgApplications.getIamPolicy`, `beyondcorp.sgApplications.list`, `beyondcorp.sgApplications.update`, `beyondcorp.subscriptions.create`, `beyondcorp.subscriptions.get`, `beyondcorp.subscriptions.list`, `beyondcorp.subscriptions.terminate`, `beyondcorp.subscriptions.update`, `resourcemanager.organizations.get`, `resourcemanager.projects.get`, `resourcemanager.projects.list`

#### Cloud BeyondCorp Viewer (`roles/beyondcorp.viewer`)

- Launch stage: Beta
- Read-only access to all Cloud BeyondCorp resources.
- Permissions (33): `beyondcorp.appConnections.get`, `beyondcorp.appConnections.getIamPolicy`, `beyondcorp.appConnections.list`, `beyondcorp.appConnections.listEffectiveTags`, `beyondcorp.appConnections.listTagBindings`, `beyondcorp.appConnectors.get`, `beyondcorp.appConnectors.getIamPolicy`, `beyondcorp.appConnectors.list`, `beyondcorp.appConnectors.listEffectiveTags`, `beyondcorp.appConnectors.listTagBindings`, `beyondcorp.appGateways.get`, `beyondcorp.appGateways.getIamPolicy`, `beyondcorp.appGateways.list`, `beyondcorp.appGateways.listEffectiveTags`, `beyondcorp.appGateways.listTagBindings`, `beyondcorp.locations.get`, `beyondcorp.locations.list`, `beyondcorp.operations.get`, `beyondcorp.operations.list`, `beyondcorp.securityGateways.get`, `beyondcorp.securityGateways.getIamPolicy`, `beyondcorp.securityGateways.list`, `beyondcorp.securityGateways.networkAccess`, `beyondcorp.securityGateways.routeDiscovery`, `beyondcorp.sgApplications.access`, `beyondcorp.sgApplications.get`, `beyondcorp.sgApplications.getIamPolicy`, `beyondcorp.sgApplications.list`, `beyondcorp.subscriptions.get`, `beyondcorp.subscriptions.list`, `resourcemanager.organizations.get`, `resourcemanager.projects.get`, `resourcemanager.projects.list`

#### Cloud BeyondCorp SecurityGateway Service Discovery User (`roles/beyondcorp.serviceDiscoveryUser`)

- Launch stage: Beta
- Security Gateway Service Discovery User
- Permissions (1): `beyondcorp.securityGateways.routeDiscovery`

#### Cloud BeyondCorp SecurityGateway Application resource User (`roles/beyondcorp.sgApplicationUser`)

- Launch stage: Beta
- Access SecurityGateway Application resource
- Permissions (1): `beyondcorp.sgApplications.access`

#### Cloud BeyondCorp Subscription Admin (`roles/beyondcorp.subscriptionAdmin`)

- Launch stage: Beta
- Full access to all BeyondCorp Subscription resources.
- Permissions (6): `beyondcorp.subscriptions.create`, `beyondcorp.subscriptions.get`, `beyondcorp.subscriptions.list`, `beyondcorp.subscriptions.terminate`, `beyondcorp.subscriptions.update`, `resourcemanager.organizations.get`

#### Cloud BeyondCorp Subscription Viewer (`roles/beyondcorp.subscriptionViewer`)

- Launch stage: Beta
- Read-only access to all BeyondCorp Subscription resources.
- Permissions (3): `beyondcorp.subscriptions.get`, `beyondcorp.subscriptions.list`, `resourcemanager.organizations.get`

#### Cloud BeyondCorp SecurityGateway Upstream Access (`roles/beyondcorp.upstreamAccess`)

- Launch stage: Beta
- Access Security Gateway upstreams
- Permissions (1): `beyondcorp.securityGateways.networkAccess`

### Example: inspect a role

Generated example (not in the official docs) describing the first role on this page; it reads the role definition and does not change any IAM policy:

```bash
gcloud iam roles describe roles/beyondcorp.admin
```

This page gives no grant command: choose the least-privileged role that covers the task, and grant it on the narrowest resource the role supports (this role entry does not list its lowest-level resources). To check whether a role can be granted on a specific resource narrower than the project, list the roles grantable on that resource with `gcloud iam list-grantable-roles RESOURCE`, where `RESOURCE` is the full resource name or URI (the command is covered by the gcp-foundation skill).

## Options / Props

### Permissions and the roles that contain them

| Permission | Roles |
|---|---|
| `beyondcorp.appConnections.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/beyondcorp.admin`, `roles/beyondcorp.editor` |
| `beyondcorp.appConnections.createTagBinding` | `roles/admin`, `roles/owner`, `roles/beyondcorp.admin`, `roles/resourcemanager.tagUser`, `roles/dlp.orgdriver`, `roles/dlp.projectdriver` |
| `beyondcorp.appConnections.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/beyondcorp.admin`, `roles/beyondcorp.editor` |
| `beyondcorp.appConnections.deleteTagBinding` | `roles/admin`, `roles/owner`, `roles/beyondcorp.admin`, `roles/resourcemanager.tagUser`, `roles/dlp.orgdriver`, `roles/dlp.projectdriver` |
| `beyondcorp.appConnections.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/beyondcorp.admin`, `roles/beyondcorp.editor`, `roles/beyondcorp.viewer`, `roles/iam.supportUser` |
| `beyondcorp.appConnections.getIamPolicy` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/beyondcorp.admin`, `roles/beyondcorp.editor`, `roles/beyondcorp.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `beyondcorp.appConnections.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/beyondcorp.admin`, `roles/beyondcorp.editor`, `roles/beyondcorp.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `beyondcorp.appConnections.listEffectiveTags` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/beyondcorp.admin`, `roles/beyondcorp.editor`, `roles/beyondcorp.viewer`, `roles/resourcemanager.tagUser`, `roles/resourcemanager.tagViewer`, `roles/dlp.orgdriver`, `roles/dlp.projectdriver`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `beyondcorp.appConnections.listTagBindings` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/beyondcorp.admin`, `roles/beyondcorp.editor`, `roles/beyondcorp.viewer`, `roles/resourcemanager.tagUser`, `roles/resourcemanager.tagViewer`, `roles/dlp.orgdriver`, `roles/dlp.projectdriver`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `beyondcorp.appConnections.setIamPolicy` | `roles/admin`, `roles/owner`, `roles/beyondcorp.admin`, `roles/iam.securityAdmin` |
| `beyondcorp.appConnections.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/beyondcorp.admin`, `roles/beyondcorp.editor` |
| `beyondcorp.appConnectors.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/beyondcorp.admin`, `roles/beyondcorp.editor` |
| `beyondcorp.appConnectors.createTagBinding` | `roles/admin`, `roles/owner`, `roles/beyondcorp.admin`, `roles/resourcemanager.tagUser`, `roles/dlp.orgdriver`, `roles/dlp.projectdriver` |
| `beyondcorp.appConnectors.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/beyondcorp.admin`, `roles/beyondcorp.editor` |
| `beyondcorp.appConnectors.deleteTagBinding` | `roles/admin`, `roles/owner`, `roles/beyondcorp.admin`, `roles/resourcemanager.tagUser`, `roles/dlp.orgdriver`, `roles/dlp.projectdriver` |
| `beyondcorp.appConnectors.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/beyondcorp.admin`, `roles/beyondcorp.editor`, `roles/beyondcorp.viewer`, `roles/iam.supportUser` |
| `beyondcorp.appConnectors.getIamPolicy` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/beyondcorp.admin`, `roles/beyondcorp.editor`, `roles/beyondcorp.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `beyondcorp.appConnectors.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/beyondcorp.admin`, `roles/beyondcorp.editor`, `roles/beyondcorp.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `beyondcorp.appConnectors.listEffectiveTags` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/beyondcorp.admin`, `roles/beyondcorp.editor`, `roles/beyondcorp.viewer`, `roles/resourcemanager.tagUser`, `roles/resourcemanager.tagViewer`, `roles/dlp.orgdriver`, `roles/dlp.projectdriver`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `beyondcorp.appConnectors.listTagBindings` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/beyondcorp.admin`, `roles/beyondcorp.editor`, `roles/beyondcorp.viewer`, `roles/resourcemanager.tagUser`, `roles/resourcemanager.tagViewer`, `roles/dlp.orgdriver`, `roles/dlp.projectdriver`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `beyondcorp.appConnectors.reportStatus` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/beyondcorp.admin`, `roles/beyondcorp.editor` |
| `beyondcorp.appConnectors.setIamPolicy` | `roles/admin`, `roles/owner`, `roles/beyondcorp.admin`, `roles/iam.securityAdmin` |
| `beyondcorp.appConnectors.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/beyondcorp.admin`, `roles/beyondcorp.editor` |
| `beyondcorp.appGateways.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/beyondcorp.admin`, `roles/beyondcorp.editor` |
| `beyondcorp.appGateways.createTagBinding` | `roles/admin`, `roles/owner`, `roles/beyondcorp.admin`, `roles/resourcemanager.tagUser`, `roles/dlp.orgdriver`, `roles/dlp.projectdriver` |
| `beyondcorp.appGateways.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/beyondcorp.admin`, `roles/beyondcorp.editor` |
| `beyondcorp.appGateways.deleteTagBinding` | `roles/admin`, `roles/owner`, `roles/beyondcorp.admin`, `roles/resourcemanager.tagUser`, `roles/dlp.orgdriver`, `roles/dlp.projectdriver` |
| `beyondcorp.appGateways.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/beyondcorp.admin`, `roles/beyondcorp.editor`, `roles/beyondcorp.viewer`, `roles/iam.supportUser` |
| `beyondcorp.appGateways.getIamPolicy` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/beyondcorp.admin`, `roles/beyondcorp.editor`, `roles/beyondcorp.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `beyondcorp.appGateways.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/beyondcorp.admin`, `roles/beyondcorp.editor`, `roles/beyondcorp.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `beyondcorp.appGateways.listEffectiveTags` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/beyondcorp.admin`, `roles/beyondcorp.editor`, `roles/beyondcorp.viewer`, `roles/resourcemanager.tagUser`, `roles/resourcemanager.tagViewer`, `roles/dlp.orgdriver`, `roles/dlp.projectdriver`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `beyondcorp.appGateways.listTagBindings` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/beyondcorp.admin`, `roles/beyondcorp.editor`, `roles/beyondcorp.viewer`, `roles/resourcemanager.tagUser`, `roles/resourcemanager.tagViewer`, `roles/dlp.orgdriver`, `roles/dlp.projectdriver`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `beyondcorp.appGateways.setIamPolicy` | `roles/admin`, `roles/owner`, `roles/beyondcorp.admin`, `roles/iam.securityAdmin` |
| `beyondcorp.appGateways.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/beyondcorp.admin`, `roles/beyondcorp.editor` |
| `beyondcorp.locations.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/beyondcorp.admin`, `roles/beyondcorp.editor`, `roles/beyondcorp.viewer`, `roles/iam.supportUser` |
| `beyondcorp.locations.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/beyondcorp.admin`, `roles/beyondcorp.editor`, `roles/beyondcorp.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `beyondcorp.operations.cancel` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/beyondcorp.admin`, `roles/beyondcorp.editor` |
| `beyondcorp.operations.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/beyondcorp.admin`, `roles/beyondcorp.editor` |
| `beyondcorp.operations.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/beyondcorp.admin`, `roles/beyondcorp.editor`, `roles/beyondcorp.viewer`, `roles/iam.supportUser` |
| `beyondcorp.operations.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/beyondcorp.admin`, `roles/beyondcorp.editor`, `roles/beyondcorp.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `beyondcorp.securityGateways.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/beyondcorp.admin`, `roles/beyondcorp.editor` |
| `beyondcorp.securityGateways.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/beyondcorp.admin`, `roles/beyondcorp.editor` |
| `beyondcorp.securityGateways.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/beyondcorp.admin`, `roles/beyondcorp.editor`, `roles/beyondcorp.viewer`, `roles/iam.supportUser` |
| `beyondcorp.securityGateways.getIamPolicy` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/beyondcorp.admin`, `roles/beyondcorp.editor`, `roles/beyondcorp.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `beyondcorp.securityGateways.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/beyondcorp.admin`, `roles/beyondcorp.editor`, `roles/beyondcorp.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `beyondcorp.securityGateways.networkAccess` | `roles/beyondcorp.editor`, `roles/beyondcorp.viewer`, `roles/beyondcorp.upstreamAccess` |
| `beyondcorp.securityGateways.routeDiscovery` | `roles/beyondcorp.editor`, `roles/beyondcorp.viewer`, `roles/beyondcorp.serviceDiscoveryUser` |
| `beyondcorp.securityGateways.setIamPolicy` | `roles/admin`, `roles/owner`, `roles/beyondcorp.admin`, `roles/iam.securityAdmin` |
| `beyondcorp.securityGateways.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/beyondcorp.admin`, `roles/beyondcorp.editor` |
| `beyondcorp.sgApplications.access` | `roles/beyondcorp.editor`, `roles/beyondcorp.viewer`, `roles/beyondcorp.sgApplicationUser` |
| `beyondcorp.sgApplications.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/beyondcorp.admin`, `roles/beyondcorp.editor` |
| `beyondcorp.sgApplications.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/beyondcorp.admin`, `roles/beyondcorp.editor` |
| `beyondcorp.sgApplications.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/beyondcorp.admin`, `roles/beyondcorp.editor`, `roles/beyondcorp.viewer`, `roles/iam.supportUser` |
| `beyondcorp.sgApplications.getIamPolicy` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/beyondcorp.admin`, `roles/beyondcorp.editor`, `roles/beyondcorp.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `beyondcorp.sgApplications.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/beyondcorp.admin`, `roles/beyondcorp.editor`, `roles/beyondcorp.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `beyondcorp.sgApplications.setIamPolicy` | `roles/admin`, `roles/owner`, `roles/beyondcorp.admin`, `roles/iam.securityAdmin` |
| `beyondcorp.sgApplications.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/beyondcorp.admin`, `roles/beyondcorp.editor` |
| `beyondcorp.subscriptions.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/beyondcorp.admin`, `roles/beyondcorp.editor`, `roles/beyondcorp.subscriptionAdmin` |
| `beyondcorp.subscriptions.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/beyondcorp.admin`, `roles/beyondcorp.editor`, `roles/beyondcorp.viewer`, `roles/beyondcorp.subscriptionAdmin`, `roles/beyondcorp.subscriptionViewer`, `roles/iam.supportUser` |
| `beyondcorp.subscriptions.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/beyondcorp.admin`, `roles/beyondcorp.editor`, `roles/beyondcorp.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/beyondcorp.subscriptionAdmin`, `roles/beyondcorp.subscriptionViewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `beyondcorp.subscriptions.terminate` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/beyondcorp.admin`, `roles/beyondcorp.editor`, `roles/beyondcorp.subscriptionAdmin` |
| `beyondcorp.subscriptions.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/beyondcorp.admin`, `roles/beyondcorp.editor`, `roles/beyondcorp.subscriptionAdmin` |

## Notes

- Roles and permissions of the `beyondcorp` service from the IAM roles and permissions reference (retrieved 2026-12-23); role names, descriptions and permission lists are verbatim, regrouped per role. The `service.resource.*` group headings of the official page are omitted from the per-role lists and counts, because they are collapsible headings, not permissions.
- The permissions table lists role IDs only (role names and links are on the official page) and gives service agent roles as a count; service agent roles must not be granted to principals other than service agents.
- Source: https://docs.cloud.google.com/iam/docs/roles-permissions/beyondcorp (CC BY 4.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
