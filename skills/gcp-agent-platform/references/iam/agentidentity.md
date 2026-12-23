---
source: https://docs.cloud.google.com/iam/docs/roles-permissions/agentidentity
---

# Agent Identity API IAM roles and permissions

## Signature / Usage

Predefined roles of `agentidentity` (role ID, description, included permissions) and, for each permission of this service, the roles that contain it. The permissions table covers only the permissions the official page lists for this service (the `agentidentity.*` namespace).

### Roles

#### Agent Identity Admin (`roles/agentidentity.admin`)

- Grants access to manage auth providers, authorizations, and access summaries.
- Permissions (20): `agentidentity.accessSummaries.get`, `agentidentity.accessSummaries.list`, `agentidentity.authProviders.create`, `agentidentity.authProviders.delete`, `agentidentity.authProviders.get`, `agentidentity.authProviders.getIamPolicy`, `agentidentity.authProviders.list`, `agentidentity.authProviders.queryWorkloads`, `agentidentity.authProviders.revokeAuthorizations`, `agentidentity.authProviders.setIamPolicy`, `agentidentity.authProviders.undelete`, `agentidentity.authProviders.update`, `agentidentity.authorizations.create`, `agentidentity.authorizations.delete`, `agentidentity.authorizations.get`, `agentidentity.authorizations.getIamPolicy`, `agentidentity.authorizations.list`, `agentidentity.authorizations.setIamPolicy`, `agentidentity.locations.get`, `agentidentity.locations.list`

#### Agent Identity Editor (`roles/agentidentity.editor`)

- Grants access to edit auth providers, authorizations, and access summaries.
- Permissions (18): `agentidentity.accessSummaries.get`, `agentidentity.accessSummaries.list`, `agentidentity.authProviders.create`, `agentidentity.authProviders.delete`, `agentidentity.authProviders.get`, `agentidentity.authProviders.getIamPolicy`, `agentidentity.authProviders.list`, `agentidentity.authProviders.queryWorkloads`, `agentidentity.authProviders.revokeAuthorizations`, `agentidentity.authProviders.undelete`, `agentidentity.authProviders.update`, `agentidentity.authorizations.create`, `agentidentity.authorizations.delete`, `agentidentity.authorizations.get`, `agentidentity.authorizations.getIamPolicy`, `agentidentity.authorizations.list`, `agentidentity.locations.get`, `agentidentity.locations.list`

#### Agent Identity Viewer (`roles/agentidentity.viewer`)

- Grants access to view auth providers, authorizations, and access summaries.
- Permissions (11): `agentidentity.accessSummaries.get`, `agentidentity.accessSummaries.list`, `agentidentity.authProviders.get`, `agentidentity.authProviders.getIamPolicy`, `agentidentity.authProviders.list`, `agentidentity.authProviders.queryWorkloads`, `agentidentity.authorizations.get`, `agentidentity.authorizations.getIamPolicy`, `agentidentity.authorizations.list`, `agentidentity.locations.get`, `agentidentity.locations.list`

#### Agent Identity User (`roles/agentidentity.user`)

- Grants access to retrieve and exchange credentials from auth providers and authorizations.
- Permissions (4): `agentidentity.authProviders.exchangeCredentials`, `agentidentity.authProviders.retrieveCredentials`, `agentidentity.authorizations.exchangeCredentials`, `agentidentity.authorizations.retrieveCredentials`

### Example: inspect a role

Generated example (not in the official docs) describing the first role on this page; it reads the role definition and does not change any IAM policy:

```bash
gcloud iam roles describe roles/agentidentity.admin
```

This page gives no grant command: choose the least-privileged role that covers the task, and grant it on the narrowest resource the role supports (the role entries on this page do not list their lowest-level resources). To check whether a role can be granted on a specific resource narrower than the project, list the roles grantable on that resource with `gcloud iam list-grantable-roles RESOURCE`, where `RESOURCE` is the full resource name or URI (the command is covered by the gcp-foundation skill).

## Options / Props

### Permissions and the roles that contain them

| Permission | Roles |
|---|---|
| `agentidentity.accessSummaries.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/agentidentity.admin`, `roles/agentidentity.editor`, `roles/agentidentity.viewer`, `roles/iamconnectors.admin`, `roles/iamconnectors.editor`, `roles/iamconnectors.viewer`, `roles/iam.supportUser` |
| `agentidentity.accessSummaries.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/agentidentity.admin`, `roles/agentidentity.editor`, `roles/agentidentity.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/iamconnectors.admin`, `roles/iamconnectors.editor`, `roles/iamconnectors.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `agentidentity.authProviders.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/agentidentity.admin`, `roles/agentidentity.editor`, `roles/iamconnectors.admin`, `roles/iamconnectors.editor` (+1 service agent role) |
| `agentidentity.authProviders.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/agentidentity.admin`, `roles/agentidentity.editor`, `roles/iamconnectors.admin`, `roles/iamconnectors.editor` (+1 service agent role) |
| `agentidentity.authProviders.exchangeCredentials` | `roles/agentidentity.user`, `roles/iamconnectors.user` |
| `agentidentity.authProviders.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/agentidentity.admin`, `roles/agentidentity.editor`, `roles/agentidentity.viewer`, `roles/iamconnectors.admin`, `roles/iamconnectors.editor`, `roles/iamconnectors.viewer`, `roles/aiplatform.agentsAdmin`, `roles/aiplatform.agentsCreator`, `roles/iam.supportUser` (+1 service agent role) |
| `agentidentity.authProviders.getIamPolicy` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/agentidentity.admin`, `roles/agentidentity.editor`, `roles/agentidentity.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/iamconnectors.admin`, `roles/iamconnectors.editor`, `roles/iamconnectors.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `agentidentity.authProviders.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/agentidentity.admin`, `roles/agentidentity.editor`, `roles/agentidentity.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/iamconnectors.admin`, `roles/iamconnectors.editor`, `roles/iamconnectors.viewer`, `roles/aiplatform.agentsAdmin`, `roles/aiplatform.agentsCreator`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `agentidentity.authProviders.queryWorkloads` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/agentidentity.admin`, `roles/agentidentity.editor`, `roles/agentidentity.viewer`, `roles/iamconnectors.admin`, `roles/iamconnectors.editor`, `roles/iamconnectors.viewer`, `roles/iam.supportUser` |
| `agentidentity.authProviders.retrieveCredentials` | `roles/agentidentity.user`, `roles/iamconnectors.user` |
| `agentidentity.authProviders.revokeAuthorizations` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/agentidentity.admin`, `roles/agentidentity.editor`, `roles/iamconnectors.admin`, `roles/iamconnectors.editor` |
| `agentidentity.authProviders.setIamPolicy` | `roles/admin`, `roles/owner`, `roles/agentidentity.admin`, `roles/iam.securityAdmin`, `roles/iamconnectors.admin` |
| `agentidentity.authProviders.undelete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/agentidentity.admin`, `roles/agentidentity.editor`, `roles/iamconnectors.admin`, `roles/iamconnectors.editor` |
| `agentidentity.authProviders.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/agentidentity.admin`, `roles/agentidentity.editor`, `roles/iamconnectors.admin`, `roles/iamconnectors.editor` (+1 service agent role) |
| `agentidentity.authorizations.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/agentidentity.admin`, `roles/agentidentity.editor`, `roles/iamconnectors.admin`, `roles/iamconnectors.editor` (+1 service agent role) |
| `agentidentity.authorizations.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/agentidentity.admin`, `roles/agentidentity.editor`, `roles/iamconnectors.admin`, `roles/iamconnectors.editor` |
| `agentidentity.authorizations.exchangeCredentials` | `roles/agentidentity.user`, `roles/iamconnectors.user` |
| `agentidentity.authorizations.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/agentidentity.admin`, `roles/agentidentity.editor`, `roles/agentidentity.viewer`, `roles/iamconnectors.admin`, `roles/iamconnectors.editor`, `roles/iamconnectors.viewer`, `roles/iam.supportUser` |
| `agentidentity.authorizations.getIamPolicy` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/agentidentity.admin`, `roles/agentidentity.editor`, `roles/agentidentity.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/iamconnectors.admin`, `roles/iamconnectors.editor`, `roles/iamconnectors.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` (+1 service agent role) |
| `agentidentity.authorizations.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/agentidentity.admin`, `roles/agentidentity.editor`, `roles/agentidentity.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/iamconnectors.admin`, `roles/iamconnectors.editor`, `roles/iamconnectors.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `agentidentity.authorizations.retrieveCredentials` | `roles/agentidentity.user`, `roles/iamconnectors.user` |
| `agentidentity.authorizations.setIamPolicy` | `roles/admin`, `roles/owner`, `roles/agentidentity.admin`, `roles/iam.securityAdmin`, `roles/iamconnectors.admin` (+1 service agent role) |
| `agentidentity.locations.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/agentidentity.admin`, `roles/agentidentity.editor`, `roles/agentidentity.viewer`, `roles/iamconnectors.admin`, `roles/iamconnectors.editor`, `roles/iamconnectors.viewer`, `roles/iam.supportUser` |
| `agentidentity.locations.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/agentidentity.admin`, `roles/agentidentity.editor`, `roles/agentidentity.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/iamconnectors.admin`, `roles/iamconnectors.editor`, `roles/iamconnectors.viewer`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |

## Notes

- Roles and permissions of the `agentidentity` service from the IAM roles and permissions reference (retrieved 2026-12-23); role names, descriptions and permission lists are verbatim, regrouped per role. The `service.resource.*` group headings of the official page are omitted from the per-role lists and counts, because they are collapsible headings, not permissions.
- The permissions table lists role IDs only (role names and links are on the official page) and gives service agent roles as a count; service agent roles must not be granted to principals other than service agents.
- Source: https://docs.cloud.google.com/iam/docs/roles-permissions/agentidentity (CC BY 4.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
