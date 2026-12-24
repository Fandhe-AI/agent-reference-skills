---
source: https://docs.cloud.google.com/iam/docs/roles-permissions/mcptoolbox
---

# MCP Toolbox IAM roles and permissions

## Signature / Usage

Predefined roles of `mcptoolbox` (role ID, description, included permissions). The official page lists no permissions of the `mcptoolbox` namespace, so this page has no permissions table; the role below contains only permissions of other services.

### Roles

#### MCP Toolbox Service Agent (`roles/mcptoolbox.serviceAgent`)

- Grants MCP Toolbox Service Agent permissions required to manage resources in the consumer project.
- **Warning:** Do not grant service agent roles to any principals except service agents (https://docs.cloud.google.com/iam/docs/service-agents).
- Permissions (13): `agentregistry.mcpServers.get`, `agentregistry.mcpServers.list`, `agentregistry.operations.get`, `agentregistry.services.create`, `agentregistry.services.delete`, `agentregistry.services.get`, `agentregistry.services.update`, `iam.serviceAccounts.get`, `modelarmor.floorSettings.computeEffectiveFloorSetting`, `modelarmor.floorSettings.get`, `resourcemanager.projects.get`, `serviceusage.services.get`, `serviceusage.services.use`

### Example: inspect a role

Generated example (not in the official docs) describing the first role on this page; every role on this page is a service agent role, which is granted to the service agent by Google Cloud and must not be granted to users:

```bash
gcloud iam roles describe roles/mcptoolbox.serviceAgent
```

## Notes

- Roles and permissions of the `mcptoolbox` service from the IAM roles and permissions reference (retrieved 2026-12-23); role names, descriptions and permission lists are verbatim, regrouped per role. The `service.resource.*` group headings of the official page are omitted from the per-role lists and counts, because they are collapsible headings, not permissions.
- This service has no permissions table on the official page; service agent roles must not be granted to principals other than service agents.
- No product page was found that confirms `mcptoolbox` belongs to the scope of the `gcp-databases-relational` skill; its placement in this skill is an inference.
- Source: https://docs.cloud.google.com/iam/docs/roles-permissions/mcptoolbox (CC BY 4.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
