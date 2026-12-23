---
source: https://docs.cloud.google.com/iam/docs/roles-permissions/agentregistry
---

# Agent Registry IAM roles and permissions

## Signature / Usage

Predefined roles of `agentregistry` (role ID, description, included permissions) and, for each permission of this service, the roles that contain it. The permissions table covers only the permissions the official page lists for this service (the `agentregistry.*` namespace).

### Roles

#### Agent Registry API Admin (`roles/agentregistry.admin`)

- Full access to Agent Registry API resources.
- Permissions (47): `agentregistry.agents.get`, `agentregistry.agents.list`, `agentregistry.agents.search`, `agentregistry.aiApplications.createPolicyBinding`, `agentregistry.aiApplications.deletePolicyBinding`, `agentregistry.aiApplications.get`, `agentregistry.aiApplications.getIamPolicy`, `agentregistry.aiApplications.list`, `agentregistry.aiApplications.searchPolicyBindings`, `agentregistry.aiApplications.setIamPolicy`, `agentregistry.aiApplications.updatePolicyBinding`, `agentregistry.bindings.create`, `agentregistry.bindings.delete`, `agentregistry.bindings.fetchAvailable`, `agentregistry.bindings.get`, `agentregistry.bindings.list`, `agentregistry.bindings.update`, `agentregistry.endpoints.get`, `agentregistry.endpoints.list`, `agentregistry.locations.get`, `agentregistry.locations.list`, `agentregistry.mcpServers.get`, `agentregistry.mcpServers.list`, `agentregistry.mcpServers.search`, `agentregistry.operations.cancel`, `agentregistry.operations.delete`, `agentregistry.operations.get`, `agentregistry.operations.list`, `agentregistry.publishers.get`, `agentregistry.publishers.list`, `agentregistry.services.create`, `agentregistry.services.delete`, `agentregistry.services.get`, `agentregistry.services.list`, `agentregistry.services.update`, `agentregistry.skillRevisions.create`, `agentregistry.skillRevisions.delete`, `agentregistry.skillRevisions.get`, `agentregistry.skillRevisions.list`, `agentregistry.skills.create`, `agentregistry.skills.delete`, `agentregistry.skills.get`, `agentregistry.skills.getIamPolicy`, `agentregistry.skills.list`, `agentregistry.skills.search`, `agentregistry.skills.setIamPolicy`, `agentregistry.skills.update`

#### Agent Registry API Editor (`roles/agentregistry.editor`)

- Edit access to Agent Registry API resources.
- Permissions (37): `agentregistry.agents.get`, `agentregistry.agents.list`, `agentregistry.agents.search`, `agentregistry.aiApplications.get`, `agentregistry.aiApplications.list`, `agentregistry.aiApplications.searchPolicyBindings`, `agentregistry.bindings.fetchAvailable`, `agentregistry.bindings.get`, `agentregistry.bindings.list`, `agentregistry.endpoints.get`, `agentregistry.endpoints.list`, `agentregistry.locations.get`, `agentregistry.locations.list`, `agentregistry.mcpServers.get`, `agentregistry.mcpServers.list`, `agentregistry.mcpServers.search`, `agentregistry.operations.cancel`, `agentregistry.operations.delete`, `agentregistry.operations.get`, `agentregistry.operations.list`, `agentregistry.publishers.get`, `agentregistry.publishers.list`, `agentregistry.services.create`, `agentregistry.services.delete`, `agentregistry.services.get`, `agentregistry.services.list`, `agentregistry.services.update`, `agentregistry.skillRevisions.create`, `agentregistry.skillRevisions.delete`, `agentregistry.skillRevisions.get`, `agentregistry.skillRevisions.list`, `agentregistry.skills.create`, `agentregistry.skills.delete`, `agentregistry.skills.get`, `agentregistry.skills.list`, `agentregistry.skills.search`, `agentregistry.skills.update`

#### Agent Registry API Viewer (`roles/agentregistry.viewer`)

- Readonly access to Agent Registry API resources.
- Permissions (27): `agentregistry.agents.get`, `agentregistry.agents.list`, `agentregistry.agents.search`, `agentregistry.aiApplications.get`, `agentregistry.aiApplications.list`, `agentregistry.aiApplications.searchPolicyBindings`, `agentregistry.bindings.fetchAvailable`, `agentregistry.bindings.get`, `agentregistry.bindings.list`, `agentregistry.endpoints.get`, `agentregistry.endpoints.list`, `agentregistry.locations.get`, `agentregistry.locations.list`, `agentregistry.mcpServers.get`, `agentregistry.mcpServers.list`, `agentregistry.mcpServers.search`, `agentregistry.operations.get`, `agentregistry.operations.list`, `agentregistry.publishers.get`, `agentregistry.publishers.list`, `agentregistry.services.get`, `agentregistry.services.list`, `agentregistry.skillRevisions.get`, `agentregistry.skillRevisions.list`, `agentregistry.skills.get`, `agentregistry.skills.list`, `agentregistry.skills.search`

#### Agent Registry User (`roles/agentregistry.user`)

- Create, update, and delete skills and skill revisions.
- Permissions (32): `agentregistry.agents.get`, `agentregistry.agents.list`, `agentregistry.agents.search`, `agentregistry.aiApplications.get`, `agentregistry.aiApplications.list`, `agentregistry.aiApplications.searchPolicyBindings`, `agentregistry.bindings.fetchAvailable`, `agentregistry.bindings.get`, `agentregistry.bindings.list`, `agentregistry.endpoints.get`, `agentregistry.endpoints.list`, `agentregistry.locations.get`, `agentregistry.locations.list`, `agentregistry.mcpServers.get`, `agentregistry.mcpServers.list`, `agentregistry.mcpServers.search`, `agentregistry.operations.get`, `agentregistry.operations.list`, `agentregistry.publishers.get`, `agentregistry.publishers.list`, `agentregistry.services.get`, `agentregistry.services.list`, `agentregistry.skillRevisions.create`, `agentregistry.skillRevisions.delete`, `agentregistry.skillRevisions.get`, `agentregistry.skillRevisions.list`, `agentregistry.skills.create`, `agentregistry.skills.delete`, `agentregistry.skills.get`, `agentregistry.skills.list`, `agentregistry.skills.search`, `agentregistry.skills.update`

### Example: inspect a role

Generated example (not in the official docs) describing the first role on this page; it reads the role definition and does not change any IAM policy:

```bash
gcloud iam roles describe roles/agentregistry.admin
```

This page gives no grant command: choose the least-privileged role that covers the task, and grant it on the narrowest resource the role supports (the role entries on this page do not list their lowest-level resources). To check whether a role can be granted on a specific resource narrower than the project, list the roles grantable on that resource with `gcloud iam list-grantable-roles RESOURCE`, where `RESOURCE` is the full resource name or URI (the command is covered by the gcp-foundation skill).

## Options / Props

### Permissions and the roles that contain them

| Permission | Roles |
|---|---|
| `agentregistry.agents.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/agentregistry.admin`, `roles/agentregistry.editor`, `roles/agentregistry.viewer`, `roles/agentregistry.user`, `roles/iam.supportUser` (+2 service agent roles) |
| `agentregistry.agents.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/agentregistry.admin`, `roles/agentregistry.editor`, `roles/agentregistry.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/agentregistry.user`, `roles/iam.securityAuditor`, `roles/iam.supportUser` (+2 service agent roles) |
| `agentregistry.agents.search` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/agentregistry.admin`, `roles/agentregistry.editor`, `roles/agentregistry.viewer`, `roles/agentregistry.user`, `roles/iam.supportUser` (+1 service agent role) |
| `agentregistry.aiApplications.createPolicyBinding` | `roles/admin`, `roles/owner`, `roles/agentregistry.admin` |
| `agentregistry.aiApplications.deletePolicyBinding` | `roles/admin`, `roles/owner`, `roles/agentregistry.admin` |
| `agentregistry.aiApplications.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/agentregistry.admin`, `roles/agentregistry.editor`, `roles/agentregistry.viewer`, `roles/agentregistry.user`, `roles/iam.supportUser` (+3 service agent roles) |
| `agentregistry.aiApplications.getIamPolicy` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/agentregistry.admin`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `agentregistry.aiApplications.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/agentregistry.admin`, `roles/agentregistry.editor`, `roles/agentregistry.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/agentregistry.user`, `roles/iam.securityAuditor`, `roles/iam.supportUser` (+2 service agent roles) |
| `agentregistry.aiApplications.searchPolicyBindings` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/agentregistry.admin`, `roles/agentregistry.editor`, `roles/agentregistry.viewer`, `roles/agentregistry.user`, `roles/iam.supportUser` |
| `agentregistry.aiApplications.setIamPolicy` | `roles/admin`, `roles/owner`, `roles/agentregistry.admin`, `roles/iam.securityAdmin` |
| `agentregistry.aiApplications.updatePolicyBinding` | `roles/admin`, `roles/owner`, `roles/agentregistry.admin` |
| `agentregistry.bindings.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/agentregistry.admin` (+1 service agent role) |
| `agentregistry.bindings.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/agentregistry.admin` (+1 service agent role) |
| `agentregistry.bindings.fetchAvailable` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/agentregistry.admin`, `roles/agentregistry.editor`, `roles/agentregistry.viewer`, `roles/agentregistry.user`, `roles/iam.supportUser` (+3 service agent roles) |
| `agentregistry.bindings.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/agentregistry.admin`, `roles/agentregistry.editor`, `roles/agentregistry.viewer`, `roles/agentregistry.user`, `roles/iam.supportUser` (+2 service agent roles) |
| `agentregistry.bindings.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/agentregistry.admin`, `roles/agentregistry.editor`, `roles/agentregistry.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/agentregistry.user`, `roles/iam.securityAuditor`, `roles/iam.supportUser` (+2 service agent roles) |
| `agentregistry.bindings.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/agentregistry.admin` (+1 service agent role) |
| `agentregistry.endpoints.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/agentregistry.admin`, `roles/agentregistry.editor`, `roles/agentregistry.viewer`, `roles/agentregistry.user`, `roles/iam.supportUser` (+2 service agent roles) |
| `agentregistry.endpoints.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/agentregistry.admin`, `roles/agentregistry.editor`, `roles/agentregistry.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/agentregistry.user`, `roles/iam.securityAuditor`, `roles/iam.supportUser` (+2 service agent roles) |
| `agentregistry.locations.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/agentregistry.admin`, `roles/agentregistry.editor`, `roles/agentregistry.viewer`, `roles/agentregistry.user`, `roles/iam.supportUser` |
| `agentregistry.locations.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/agentregistry.admin`, `roles/agentregistry.editor`, `roles/agentregistry.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/agentregistry.user`, `roles/iam.securityAuditor`, `roles/iam.supportUser`, `roles/wiz.cloudInventoryViewer` |
| `agentregistry.mcpServers.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/agentregistry.admin`, `roles/agentregistry.editor`, `roles/agentregistry.viewer`, `roles/agentregistry.user`, `roles/iam.supportUser` (+3 service agent roles) |
| `agentregistry.mcpServers.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/agentregistry.admin`, `roles/agentregistry.editor`, `roles/agentregistry.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/agentregistry.user`, `roles/iam.securityAuditor`, `roles/iam.supportUser` (+3 service agent roles) |
| `agentregistry.mcpServers.search` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/agentregistry.admin`, `roles/agentregistry.editor`, `roles/agentregistry.viewer`, `roles/agentregistry.user`, `roles/iam.supportUser` (+1 service agent role) |
| `agentregistry.operations.cancel` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/agentregistry.admin`, `roles/agentregistry.editor` (+2 service agent roles) |
| `agentregistry.operations.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/agentregistry.admin`, `roles/agentregistry.editor` (+2 service agent roles) |
| `agentregistry.operations.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/agentregistry.admin`, `roles/agentregistry.editor`, `roles/agentregistry.viewer`, `roles/agentregistry.user`, `roles/iam.supportUser` (+3 service agent roles) |
| `agentregistry.operations.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/agentregistry.admin`, `roles/agentregistry.editor`, `roles/agentregistry.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/agentregistry.user`, `roles/iam.securityAuditor`, `roles/iam.supportUser` (+2 service agent roles) |
| `agentregistry.publishers.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/agentregistry.admin`, `roles/agentregistry.editor`, `roles/agentregistry.viewer`, `roles/agentregistry.user`, `roles/iam.supportUser` |
| `agentregistry.publishers.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/agentregistry.admin`, `roles/agentregistry.editor`, `roles/agentregistry.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/agentregistry.user`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `agentregistry.services.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/agentregistry.admin`, `roles/agentregistry.editor` (+2 service agent roles) |
| `agentregistry.services.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/agentregistry.admin`, `roles/agentregistry.editor` (+2 service agent roles) |
| `agentregistry.services.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/agentregistry.admin`, `roles/agentregistry.editor`, `roles/agentregistry.viewer`, `roles/agentregistry.user`, `roles/iam.supportUser` (+2 service agent roles) |
| `agentregistry.services.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/agentregistry.admin`, `roles/agentregistry.editor`, `roles/agentregistry.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/agentregistry.user`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `agentregistry.services.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/agentregistry.admin`, `roles/agentregistry.editor` (+2 service agent roles) |
| `agentregistry.skillRevisions.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/agentregistry.admin`, `roles/agentregistry.editor`, `roles/agentregistry.user` (+1 service agent role) |
| `agentregistry.skillRevisions.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/agentregistry.admin`, `roles/agentregistry.editor`, `roles/agentregistry.user` (+1 service agent role) |
| `agentregistry.skillRevisions.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/agentregistry.admin`, `roles/agentregistry.editor`, `roles/agentregistry.viewer`, `roles/agentregistry.user`, `roles/iam.supportUser` (+1 service agent role) |
| `agentregistry.skillRevisions.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/agentregistry.admin`, `roles/agentregistry.editor`, `roles/agentregistry.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/agentregistry.user`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `agentregistry.skills.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/agentregistry.admin`, `roles/agentregistry.editor`, `roles/discoveryengine.user`, `roles/agentregistry.user`, `roles/discoveryengine.agentspaceUser`, `roles/discoveryengine.podcastApiUser` (+2 service agent roles) |
| `agentregistry.skills.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/agentregistry.admin`, `roles/agentregistry.editor`, `roles/agentregistry.user` (+2 service agent roles) |
| `agentregistry.skills.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/agentregistry.admin`, `roles/agentregistry.editor`, `roles/agentregistry.viewer`, `roles/agentregistry.user`, `roles/iam.supportUser` (+2 service agent roles) |
| `agentregistry.skills.getIamPolicy` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/agentregistry.admin`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` (+1 service agent role) |
| `agentregistry.skills.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/agentregistry.admin`, `roles/agentregistry.editor`, `roles/agentregistry.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/agentregistry.user`, `roles/iam.securityAuditor`, `roles/iam.supportUser` (+2 service agent roles) |
| `agentregistry.skills.search` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/agentregistry.admin`, `roles/agentregistry.editor`, `roles/agentregistry.viewer`, `roles/discoveryengine.user`, `roles/agentregistry.user`, `roles/discoveryengine.agentspaceUser`, `roles/discoveryengine.podcastApiUser`, `roles/iam.supportUser` |
| `agentregistry.skills.setIamPolicy` | `roles/admin`, `roles/owner`, `roles/agentregistry.admin`, `roles/iam.securityAdmin` |
| `agentregistry.skills.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/agentregistry.admin`, `roles/agentregistry.editor`, `roles/agentregistry.user` (+1 service agent role) |

## Notes

- Roles and permissions of the `agentregistry` service from the IAM roles and permissions reference (retrieved 2026-12-23); role names, descriptions and permission lists are verbatim, regrouped per role. The `service.resource.*` group headings of the official page are omitted from the per-role lists and counts, because they are collapsible headings, not permissions.
- The permissions table lists role IDs only (role names and links are on the official page) and gives service agent roles as a count; service agent roles must not be granted to principals other than service agents.
- Source: https://docs.cloud.google.com/iam/docs/roles-permissions/agentregistry (CC BY 4.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
