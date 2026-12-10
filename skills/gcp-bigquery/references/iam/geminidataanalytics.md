---
source: https://docs.cloud.google.com/iam/docs/roles-permissions/geminidataanalytics
---

# Gemini Data Analytics IAM roles and permissions

## Signature / Usage

Predefined roles of `geminidataanalytics` (role ID, description, included permissions) and, for each permission of this service, the roles that contain it. The permissions table covers only the permissions the official page lists for this service (the `geminidataanalytics.*` namespace). Roles can also include permissions of other services (for example `resourcemanager.projects.get` in `roles/geminidataanalytics.admin`); those appear only in the per-role Permissions lists, so a permission missing from the table is not evidence that no role grants it.

### Roles

#### Gemini Data Analytics Admin (`roles/geminidataanalytics.admin`)

- Admin role for Gemini Data Analytics
- Permissions (18): `geminidataanalytics.dataAgents.chat`, `geminidataanalytics.dataAgents.create`, `geminidataanalytics.dataAgents.delete`, `geminidataanalytics.dataAgents.get`, `geminidataanalytics.dataAgents.getIamPolicy`, `geminidataanalytics.dataAgents.list`, `geminidataanalytics.dataAgents.setIamPolicy`, `geminidataanalytics.dataAgents.update`, `geminidataanalytics.locations.chat`, `geminidataanalytics.locations.get`, `geminidataanalytics.locations.list`, `geminidataanalytics.locations.useDataEngineeringAgent`, `geminidataanalytics.operations.cancel`, `geminidataanalytics.operations.delete`, `geminidataanalytics.operations.get`, `geminidataanalytics.operations.list`, `resourcemanager.projects.get`, `resourcemanager.projects.list`

#### Gemini Data Analytics Viewer (`roles/geminidataanalytics.viewer`)

- Viewer role for Gemini Data Analytics
- Permissions (12): `geminidataanalytics.dataAgents.chat`, `geminidataanalytics.dataAgents.get`, `geminidataanalytics.dataAgents.getIamPolicy`, `geminidataanalytics.dataAgents.list`, `geminidataanalytics.locations.chat`, `geminidataanalytics.locations.get`, `geminidataanalytics.locations.list`, `geminidataanalytics.locations.useDataEngineeringAgent`, `geminidataanalytics.operations.get`, `geminidataanalytics.operations.list`, `resourcemanager.projects.get`, `resourcemanager.projects.list`

#### Gemini Data Analytics Data Agent Creator (`roles/geminidataanalytics.dataAgentCreator`)

- Create access to Gemini Data Analytics resources.
- Permissions (3): `geminidataanalytics.dataAgents.create`, `geminidataanalytics.locations.chat`, `geminidataanalytics.operations.get`

#### Gemini Data Analytics Data Agent Editor (`roles/geminidataanalytics.dataAgentEditor`)

- Chat and Edit access to Gemini Data Analytics resources.
- Permissions (5): `geminidataanalytics.dataAgents.chat`, `geminidataanalytics.dataAgents.get`, `geminidataanalytics.dataAgents.list`, `geminidataanalytics.dataAgents.update`, `geminidataanalytics.operations.get`

#### Gemini Data Analytics Data Agent Owner (`roles/geminidataanalytics.dataAgentOwner`)

- Full access to existing Gemini Data Analytics resources.
- Permissions (13): `geminidataanalytics.dataAgents.chat`, `geminidataanalytics.dataAgents.delete`, `geminidataanalytics.dataAgents.get`, `geminidataanalytics.dataAgents.getIamPolicy`, `geminidataanalytics.dataAgents.list`, `geminidataanalytics.dataAgents.setIamPolicy`, `geminidataanalytics.dataAgents.update`, `geminidataanalytics.locations.get`, `geminidataanalytics.locations.list`, `geminidataanalytics.operations.cancel`, `geminidataanalytics.operations.delete`, `geminidataanalytics.operations.get`, `geminidataanalytics.operations.list`

#### Gemini Data Analytics Stateless Chat User (`roles/geminidataanalytics.dataAgentStatelessUser`)

- Stateless access to Gemini Data Analytics chat.
- Permissions (2): `geminidataanalytics.locations.chat`, `geminidataanalytics.locations.useDataEngineeringAgent`

#### Gemini Data Analytics Data Agent User (`roles/geminidataanalytics.dataAgentUser`)

- Chat and View access to Gemini Data Analytics resources.
- Permissions (3): `geminidataanalytics.dataAgents.chat`, `geminidataanalytics.dataAgents.get`, `geminidataanalytics.dataAgents.list`

#### Gemini Data Analytics Data Agent Viewer (`roles/geminidataanalytics.dataAgentViewer`)

- Readonly access to Gemini Data Analytics resources.
- Permissions (2): `geminidataanalytics.dataAgents.get`, `geminidataanalytics.dataAgents.list`

#### Gemini Data Analytics Query Data User (`roles/geminidataanalytics.queryDataUser`)

- Launch stage: Beta
- Access to use Gemini Data Analytics query data.
- Permissions: none listed on the source page.

### Example: inspect a role

Generated example (not in the official docs) describing the first role on this page; it reads the role definition and does not change any IAM policy:

```bash
gcloud iam roles describe roles/geminidataanalytics.admin
```

This page gives no grant command: choose the least-privileged role that covers the task, and grant it on the narrowest resource the role supports (this role entry does not list its lowest-level resources). To check whether a role can be granted on a specific resource narrower than the project, list the roles grantable on that resource with `gcloud iam list-grantable-roles RESOURCE`, where `RESOURCE` is the full resource name or URI (the command is covered by the gcp-foundation skill).

## Options / Props

### Permissions and the roles that contain them

| Permission | Roles |
|---|---|
| `geminidataanalytics.dataAgents.chat` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/bigquery.studioAdmin`, `roles/geminidataanalytics.admin`, `roles/geminidataanalytics.viewer`, `roles/geminidataanalytics.dataAgentEditor`, `roles/geminidataanalytics.dataAgentOwner`, `roles/geminidataanalytics.dataAgentUser`, `roles/iam.supportUser` |
| `geminidataanalytics.dataAgents.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/bigquery.studioAdmin`, `roles/geminidataanalytics.admin`, `roles/geminidataanalytics.dataAgentCreator` |
| `geminidataanalytics.dataAgents.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/bigquery.studioAdmin`, `roles/geminidataanalytics.admin`, `roles/geminidataanalytics.dataAgentOwner` |
| `geminidataanalytics.dataAgents.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/bigquery.studioAdmin`, `roles/bigquery.studioUser`, `roles/geminidataanalytics.admin`, `roles/geminidataanalytics.viewer`, `roles/geminidataanalytics.dataAgentEditor`, `roles/geminidataanalytics.dataAgentOwner`, `roles/geminidataanalytics.dataAgentUser`, `roles/geminidataanalytics.dataAgentViewer`, `roles/iam.dataScientist`, `roles/iam.supportUser` |
| `geminidataanalytics.dataAgents.getIamPolicy` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/bigquery.studioAdmin`, `roles/geminidataanalytics.admin`, `roles/geminidataanalytics.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/geminidataanalytics.dataAgentOwner`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `geminidataanalytics.dataAgents.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/bigquery.studioAdmin`, `roles/bigquery.studioUser`, `roles/geminidataanalytics.admin`, `roles/geminidataanalytics.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/geminidataanalytics.dataAgentEditor`, `roles/geminidataanalytics.dataAgentOwner`, `roles/geminidataanalytics.dataAgentUser`, `roles/geminidataanalytics.dataAgentViewer`, `roles/iam.dataScientist`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `geminidataanalytics.dataAgents.setIamPolicy` | `roles/admin`, `roles/owner`, `roles/bigquery.studioAdmin`, `roles/geminidataanalytics.admin`, `roles/iam.securityAdmin`, `roles/geminidataanalytics.dataAgentOwner` |
| `geminidataanalytics.dataAgents.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/bigquery.studioAdmin`, `roles/geminidataanalytics.admin`, `roles/geminidataanalytics.dataAgentEditor`, `roles/geminidataanalytics.dataAgentOwner` |
| `geminidataanalytics.locations.chat` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/bigquery.jobUser`, `roles/bigquery.studioAdmin`, `roles/bigquery.studioUser`, `roles/bigquery.user`, `roles/geminidataanalytics.admin`, `roles/geminidataanalytics.viewer`, `roles/dlp.orgdriver`, `roles/dlp.projectdriver`, `roles/geminidataanalytics.dataAgentCreator`, `roles/geminidataanalytics.dataAgentStatelessUser`, `roles/iam.dataScientist`, `roles/iam.supportUser` (+6 service agent roles) |
| `geminidataanalytics.locations.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/bigquery.studioAdmin`, `roles/geminidataanalytics.admin`, `roles/geminidataanalytics.viewer`, `roles/geminidataanalytics.dataAgentOwner`, `roles/iam.supportUser` |
| `geminidataanalytics.locations.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/bigquery.studioAdmin`, `roles/geminidataanalytics.admin`, `roles/geminidataanalytics.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/geminidataanalytics.dataAgentOwner`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `geminidataanalytics.locations.useDataEngineeringAgent` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/bigquery.studioAdmin`, `roles/bigquery.studioUser`, `roles/geminidataanalytics.admin`, `roles/geminidataanalytics.viewer`, `roles/geminidataanalytics.dataAgentStatelessUser`, `roles/iam.dataScientist`, `roles/iam.supportUser` |
| `geminidataanalytics.operations.cancel` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/bigquery.studioAdmin`, `roles/geminidataanalytics.admin`, `roles/geminidataanalytics.dataAgentOwner` |
| `geminidataanalytics.operations.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/bigquery.studioAdmin`, `roles/geminidataanalytics.admin`, `roles/geminidataanalytics.dataAgentOwner` |
| `geminidataanalytics.operations.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/bigquery.studioAdmin`, `roles/geminidataanalytics.admin`, `roles/geminidataanalytics.viewer`, `roles/geminidataanalytics.dataAgentCreator`, `roles/geminidataanalytics.dataAgentEditor`, `roles/geminidataanalytics.dataAgentOwner`, `roles/iam.supportUser` |
| `geminidataanalytics.operations.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/bigquery.studioAdmin`, `roles/geminidataanalytics.admin`, `roles/geminidataanalytics.viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/geminidataanalytics.dataAgentOwner`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |

## Notes

- Roles and permissions of the `geminidataanalytics` service from the IAM roles and permissions reference (retrieved 2026-11-14); role names, descriptions and permission lists are verbatim, regrouped per role. The `service.resource.*` group headings of the official page are omitted from the per-role lists and counts, because they are collapsible headings, not permissions.
- The permissions table lists role IDs only (role names and links are on the official page) and gives service agent roles as a count; service agent roles must not be granted to principals other than service agents.
- Source: https://docs.cloud.google.com/iam/docs/roles-permissions/geminidataanalytics (CC BY 4.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
