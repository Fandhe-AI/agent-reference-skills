---
source: https://docs.cloud.google.com/iam/docs/roles-permissions/businessaicode
---

# Business AI Code IAM roles and permissions

## Signature / Usage

Predefined roles of `businessaicode` (role ID, description, included permissions) and, for each permission of this service, the roles that contain it. The permissions table covers only the permissions the official page lists for this service (the `businessaicode.*` namespace). Roles can also include permissions of other services (for example `cloudaicompanion.instances.exportMetrics` in `roles/businessaicode.user`); those appear only in the per-role Permissions lists, so a permission missing from the table is not evidence that no role grants it.

### Roles

#### User role for Business AI Code API (`roles/businessaicode.user`)

- A user who can use Business AI Code API
- Permissions (9): `businessaicode.locations.fetchQuotaStatus`, `businessaicode.locations.generateContent`, `businessaicode.locations.queryConfiguration`, `businessaicode.locations.selfAssignLicense`, `businessaicode.locations.sendTelemetry`, `cloudaicompanion.instances.exportMetrics`, `cloudaicompanion.instances.queryEffectiveSetting`, `cloudaicompanion.instances.queryEffectiveSettingBindings`, `cloudaicompanion.licenses.selfAssign`

#### Business AI Code Service Agent (`roles/businessaicode.serviceAgent`)

- Gives Business AI Code Assist the permissions to call Vertex and Discovery Engine Settings API.
- **Warning:** Do not grant service agent roles to any principals except service agents (https://docs.cloud.google.com/iam/docs/service-agents).
- Permissions (5): `aiplatform.endpoints.predict`, `discoveryengine.devToolsConfigs.get`, `discoveryengine.projectOverageConfigs.get`, `discoveryengine.projects.get`, `monitoring.timeSeries.list`

### Example: inspect a role

Generated example (not in the official docs) describing the first role on this page; it reads the role definition and does not change any IAM policy:

```bash
gcloud iam roles describe roles/businessaicode.user
```

This page gives no grant command: choose the least-privileged role that covers the task, and grant it on the narrowest resource the role supports (the role entries on this page do not list their lowest-level resources). To check whether a role can be granted on a specific resource narrower than the project, list the roles grantable on that resource with `gcloud iam list-grantable-roles RESOURCE`, where `RESOURCE` is the full resource name or URI (the command is covered by the gcp-foundation skill).

## Options / Props

### Permissions and the roles that contain them

| Permission | Roles |
|---|---|
| `businessaicode.locations.fetchQuotaStatus` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/discoveryengine.user`, `roles/businessaicode.user`, `roles/discoveryengine.agentspaceUser`, `roles/discoveryengine.podcastApiUser`, `roles/iam.supportUser` |
| `businessaicode.locations.generateContent` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/discoveryengine.user`, `roles/businessaicode.user`, `roles/discoveryengine.agentspaceUser`, `roles/discoveryengine.podcastApiUser`, `roles/iam.supportUser` |
| `businessaicode.locations.queryConfiguration` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/discoveryengine.user`, `roles/businessaicode.user`, `roles/discoveryengine.agentspaceUser`, `roles/discoveryengine.podcastApiUser`, `roles/iam.supportUser` |
| `businessaicode.locations.selfAssignLicense` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/discoveryengine.user`, `roles/businessaicode.user`, `roles/discoveryengine.agentspaceUser`, `roles/discoveryengine.podcastApiUser` |
| `businessaicode.locations.sendTelemetry` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/discoveryengine.user`, `roles/businessaicode.user`, `roles/discoveryengine.agentspaceUser`, `roles/discoveryengine.podcastApiUser` |

## Notes

- Roles and permissions of the `businessaicode` service from the IAM roles and permissions reference (retrieved 2026-12-23); role names, descriptions and permission lists are verbatim, regrouped per role. The `service.resource.*` group headings of the official page are omitted from the per-role lists and counts, because they are collapsible headings, not permissions.
- The permissions table lists role IDs only (role names and links are on the official page) and gives service agent roles as a count; service agent roles must not be granted to principals other than service agents.
- No product page was found that confirms `businessaicode` belongs to the scope of the `gcp-agent-platform` skill; its placement in this skill is an inference.
- Source: https://docs.cloud.google.com/iam/docs/roles-permissions/businessaicode (CC BY 4.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
