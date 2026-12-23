---
source: https://docs.cloud.google.com/iam/docs/roles-permissions/mcp
---

# Google Cloud MCP servers IAM roles and permissions

## Signature / Usage

Predefined roles of `mcp` (role ID, description, included permissions) and, for each permission of this service, the roles that contain it. The permissions table covers only the permissions the official page lists for this service (the `mcp.*` namespace). Roles can also include permissions of other services (for example `resourcemanager.projects.get` in `roles/mcp.admin`); those appear only in the per-role Permissions lists, so a permission missing from the table is not evidence that no role grants it.

### Roles

#### MCP Admin (`roles/mcp.admin`)

- Full access for interacting with Google-managed MCP servers.
- Permissions (3): `mcp.tools.call`, `resourcemanager.projects.get`, `resourcemanager.projects.list`

#### MCP Tool User (`roles/mcp.toolUser`)

- Gives permission to call tools on any MCP server enabled by the parent project.
- Permissions (3): `mcp.tools.call`, `resourcemanager.projects.get`, `resourcemanager.projects.list`

### Example: inspect a role

Generated example (not in the official docs) describing the first role on this page; it reads the role definition and does not change any IAM policy:

```bash
gcloud iam roles describe roles/mcp.admin
```

This page gives no grant command: choose the least-privileged role that covers the task, and grant it on the narrowest resource the role supports (the role entries on this page do not list their lowest-level resources). To check whether a role can be granted on a specific resource narrower than the project, list the roles grantable on that resource with `gcloud iam list-grantable-roles RESOURCE`, where `RESOURCE` is the full resource name or URI (the command is covered by the gcp-foundation skill).

## Options / Props

### Permissions and the roles that contain them

| Permission | Roles |
|---|---|
| `mcp.tools.call` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/geminicloudassist.admin`, `roles/geminicloudassist.editor`, `roles/geminicloudassist.user`, `roles/mcp.admin`, `roles/mcp.toolUser` (+1 service agent role) |

## Notes

- Roles and permissions of the `mcp` service from the IAM roles and permissions reference (retrieved 2026-12-23); role names, descriptions and permission lists are verbatim, regrouped per role. The `service.resource.*` group headings of the official page are omitted from the per-role lists and counts, because they are collapsible headings, not permissions.
- The permissions table lists role IDs only (role names and links are on the official page) and gives service agent roles as a count; service agent roles must not be granted to principals other than service agents.
- Source: https://docs.cloud.google.com/iam/docs/roles-permissions/mcp (CC BY 4.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
