---
source: https://docs.cloud.google.com/iam/docs/roles-permissions/iamconnectors
---

# IAM Connectors IAM roles and permissions

## Signature / Usage

Predefined roles of `iamconnectors` (role ID, description, included permissions) and, for each permission of this service, the roles that contain it. The permissions table covers only the permissions the official page lists for this service (the `iamconnectors.*` namespace). Roles can also include permissions of other services (for example `agentidentity.accessSummaries.get` in `roles/iamconnectors.admin`); those appear only in the per-role Permissions lists, so a permission missing from the table is not evidence that no role grants it.

### Roles

#### Connector Admin (`roles/iamconnectors.admin`)

- Launch stage: Beta
- Grants access to manage connectors, authorizations, and access events.
- Permissions (41): `agentidentity.accessSummaries.get`, `agentidentity.accessSummaries.list`, `agentidentity.authProviders.create`, `agentidentity.authProviders.delete`, `agentidentity.authProviders.get`, `agentidentity.authProviders.getIamPolicy`, `agentidentity.authProviders.list`, `agentidentity.authProviders.queryWorkloads`, `agentidentity.authProviders.revokeAuthorizations`, `agentidentity.authProviders.setIamPolicy`, `agentidentity.authProviders.undelete`, `agentidentity.authProviders.update`, `agentidentity.authorizations.create`, `agentidentity.authorizations.delete`, `agentidentity.authorizations.get`, `agentidentity.authorizations.getIamPolicy`, `agentidentity.authorizations.list`, `agentidentity.authorizations.setIamPolicy`, `agentidentity.locations.get`, `agentidentity.locations.list`, `iamconnectors.accessEvents.get`, `iamconnectors.accessEvents.list`, `iamconnectors.authorizations.delete`, `iamconnectors.authorizations.get`, `iamconnectors.authorizations.list`, `iamconnectors.connectors.create`, `iamconnectors.connectors.delete`, `iamconnectors.connectors.get`, `iamconnectors.connectors.getIamPolicy`, `iamconnectors.connectors.list`, `iamconnectors.connectors.queryWorkloads`, `iamconnectors.connectors.revokeAuthorizations`, `iamconnectors.connectors.setIamPolicy`, `iamconnectors.connectors.undelete`, `iamconnectors.connectors.update`, `iamconnectors.locations.get`, `iamconnectors.locations.list`, `iamconnectors.operations.cancel`, `iamconnectors.operations.delete`, `iamconnectors.operations.get`, `iamconnectors.operations.list`

#### Connector Editor (`roles/iamconnectors.editor`)

- Launch stage: Beta
- Grants access to edit connectors, authorizations, and access events.
- Permissions (38): `agentidentity.accessSummaries.get`, `agentidentity.accessSummaries.list`, `agentidentity.authProviders.create`, `agentidentity.authProviders.delete`, `agentidentity.authProviders.get`, `agentidentity.authProviders.getIamPolicy`, `agentidentity.authProviders.list`, `agentidentity.authProviders.queryWorkloads`, `agentidentity.authProviders.revokeAuthorizations`, `agentidentity.authProviders.undelete`, `agentidentity.authProviders.update`, `agentidentity.authorizations.create`, `agentidentity.authorizations.delete`, `agentidentity.authorizations.get`, `agentidentity.authorizations.getIamPolicy`, `agentidentity.authorizations.list`, `agentidentity.locations.get`, `agentidentity.locations.list`, `iamconnectors.accessEvents.get`, `iamconnectors.accessEvents.list`, `iamconnectors.authorizations.delete`, `iamconnectors.authorizations.get`, `iamconnectors.authorizations.list`, `iamconnectors.connectors.create`, `iamconnectors.connectors.delete`, `iamconnectors.connectors.get`, `iamconnectors.connectors.getIamPolicy`, `iamconnectors.connectors.list`, `iamconnectors.connectors.queryWorkloads`, `iamconnectors.connectors.revokeAuthorizations`, `iamconnectors.connectors.undelete`, `iamconnectors.connectors.update`, `iamconnectors.locations.get`, `iamconnectors.locations.list`, `iamconnectors.operations.cancel`, `iamconnectors.operations.delete`, `iamconnectors.operations.get`, `iamconnectors.operations.list`

#### Connector Viewer (`roles/iamconnectors.viewer`)

- Launch stage: Beta
- Grants access to view connectors, authorizations, and access events.
- Permissions (23): `agentidentity.accessSummaries.get`, `agentidentity.accessSummaries.list`, `agentidentity.authProviders.get`, `agentidentity.authProviders.getIamPolicy`, `agentidentity.authProviders.list`, `agentidentity.authProviders.queryWorkloads`, `agentidentity.authorizations.get`, `agentidentity.authorizations.getIamPolicy`, `agentidentity.authorizations.list`, `agentidentity.locations.get`, `agentidentity.locations.list`, `iamconnectors.accessEvents.get`, `iamconnectors.accessEvents.list`, `iamconnectors.authorizations.get`, `iamconnectors.authorizations.list`, `iamconnectors.connectors.get`, `iamconnectors.connectors.getIamPolicy`, `iamconnectors.connectors.list`, `iamconnectors.connectors.queryWorkloads`, `iamconnectors.locations.get`, `iamconnectors.locations.list`, `iamconnectors.operations.get`, `iamconnectors.operations.list`

#### Connector User (`roles/iamconnectors.user`)

- Launch stage: Beta
- Grants access to retrieve credentials from connectors.
- Permissions (5): `agentidentity.authProviders.exchangeCredentials`, `agentidentity.authProviders.retrieveCredentials`, `agentidentity.authorizations.exchangeCredentials`, `agentidentity.authorizations.retrieveCredentials`, `iamconnectors.connectors.retrieveCredentials`

### Example: inspect a role

Generated example (not in the official docs) describing the first role on this page; it reads the role definition and does not change any IAM policy:

```bash
gcloud iam roles describe roles/iamconnectors.admin
```

This page gives no grant command: choose the least-privileged role that covers the task, and grant it on the narrowest resource the role supports (the role entries on this page do not list their lowest-level resources). To check whether a role can be granted on a specific resource narrower than the project, list the roles grantable on that resource with `gcloud iam list-grantable-roles RESOURCE`, where `RESOURCE` is the full resource name or URI (the command is covered by the gcp-foundation skill).

## Options / Props

### Permissions and the roles that contain them

| Permission | Roles |
|---|---|
| `iamconnectors.accessEvents.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iamconnectors.admin`, `roles/iamconnectors.editor`, `roles/iamconnectors.viewer`, `roles/iam.supportUser` |
| `iamconnectors.accessEvents.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/iamconnectors.admin`, `roles/iamconnectors.editor`, `roles/iamconnectors.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `iamconnectors.authorizations.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/iamconnectors.admin`, `roles/iamconnectors.editor` |
| `iamconnectors.authorizations.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iamconnectors.admin`, `roles/iamconnectors.editor`, `roles/iamconnectors.viewer`, `roles/iam.supportUser` |
| `iamconnectors.authorizations.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/iamconnectors.admin`, `roles/iamconnectors.editor`, `roles/iamconnectors.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `iamconnectors.connectors.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/iamconnectors.admin`, `roles/iamconnectors.editor` |
| `iamconnectors.connectors.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/iamconnectors.admin`, `roles/iamconnectors.editor` |
| `iamconnectors.connectors.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iamconnectors.admin`, `roles/iamconnectors.editor`, `roles/iamconnectors.viewer`, `roles/iam.supportUser` |
| `iamconnectors.connectors.getIamPolicy` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/iamconnectors.admin`, `roles/iamconnectors.editor`, `roles/iamconnectors.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `iamconnectors.connectors.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/iamconnectors.admin`, `roles/iamconnectors.editor`, `roles/iamconnectors.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `iamconnectors.connectors.queryWorkloads` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iamconnectors.admin`, `roles/iamconnectors.editor`, `roles/iamconnectors.viewer`, `roles/iam.supportUser` |
| `iamconnectors.connectors.retrieveCredentials` | `roles/iamconnectors.user` |
| `iamconnectors.connectors.revokeAuthorizations` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/iamconnectors.admin`, `roles/iamconnectors.editor` |
| `iamconnectors.connectors.setIamPolicy` | `roles/admin`, `roles/owner`, `roles/iam.securityAdmin`, `roles/iamconnectors.admin` |
| `iamconnectors.connectors.undelete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/iamconnectors.admin`, `roles/iamconnectors.editor` |
| `iamconnectors.connectors.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/iamconnectors.admin`, `roles/iamconnectors.editor` |
| `iamconnectors.locations.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iamconnectors.admin`, `roles/iamconnectors.editor`, `roles/iamconnectors.viewer`, `roles/iam.supportUser` |
| `iamconnectors.locations.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/iamconnectors.admin`, `roles/iamconnectors.editor`, `roles/iamconnectors.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `iamconnectors.operations.cancel` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/iamconnectors.admin`, `roles/iamconnectors.editor` |
| `iamconnectors.operations.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/iamconnectors.admin`, `roles/iamconnectors.editor` |
| `iamconnectors.operations.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iamconnectors.admin`, `roles/iamconnectors.editor`, `roles/iamconnectors.viewer`, `roles/iam.supportUser` |
| `iamconnectors.operations.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/iamconnectors.admin`, `roles/iamconnectors.editor`, `roles/iamconnectors.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |

## Notes

- Roles and permissions of the `iamconnectors` service from the IAM roles and permissions reference (retrieved 2026-12-23); role names, descriptions and permission lists are verbatim, regrouped per role. The `service.resource.*` group headings of the official page are omitted from the per-role lists and counts, because they are collapsible headings, not permissions.
- The permissions table lists role IDs only (role names and links are on the official page) and gives service agent roles as a count; service agent roles must not be granted to principals other than service agents.
- No product page was found that confirms `iamconnectors` belongs to the scope of the `gcp-agent-platform` skill; its placement in this skill is an inference.
- Source: https://docs.cloud.google.com/iam/docs/roles-permissions/iamconnectors (CC BY 4.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
