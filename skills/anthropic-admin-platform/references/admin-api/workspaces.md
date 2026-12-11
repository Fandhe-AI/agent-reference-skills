<!-- source: https://platform.claude.com/docs/en/manage-claude/workspaces / last verified: 2026-12-10 -->

# Workspaces

Organize API keys, manage team access, and control costs with workspaces.

## Signature / Usage

```bash
# Create a workspace
curl -X POST "https://api.anthropic.com/v1/organizations/workspaces" \
  -H "anthropic-version: 2026-10-21" \
  -H "x-api-key: $ANTHROPIC_ADMIN_KEY" \
  -d '{"name": "Production"}'

# List workspaces
curl "https://api.anthropic.com/v1/organizations/workspaces?limit=10&include_archived=false" \
  -H "anthropic-version: 2026-10-21" \
  -H "x-api-key: $ANTHROPIC_ADMIN_KEY"

# Archive a workspace
curl -X POST "https://api.anthropic.com/v1/organizations/workspaces/{workspace_id}/archive" \
  -H "anthropic-version: 2026-10-21" \
  -H "x-api-key: $ANTHROPIC_ADMIN_KEY"
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| Workspace User | role | Use the Anthropic Workbench only |
| Workspace Limited Developer | role | Create/manage API keys, use the API; no session tracing or file download |
| Workspace Developer | role | Create/manage API keys, use the API |
| Workspace Admin | role | Full control over workspace settings and members |
| Workspace Billing | role | View billing info; inherited from organization billing role, cannot be manually assigned |
| Default Workspace | concept | Cannot be renamed, archived, or deleted; has a `wrkspc_` ID; returned by List Workspaces only with `include_default=true` |
| Claude Code workspace | concept | Auto-created on first Claude Code sign-in; per-user keys; archiving disables Claude Code sign-in org-wide |

## Notes

- `wrkspc_` prefix; maximum 1,000 workspaces per organization by default (archived workspaces and the default workspace don't count); creating one at the limit returns 400 `Workspace limit reached`
- API keys are scoped to a single workspace and can only access resources within it (Files, Message Batches, Skills)
- MCP tunnels are managed with a `workspace:manage_tunnels` OAuth token via Workload Identity Federation, not a workspace API key
- Workspace limits can keep a workspace below the organization's limits but cannot raise them; organization-wide limits always apply. For workspace rate limits the API stores a value above the organization's limit but enforces the lower of the two (see endpoints-admin/workspaces.md)
- Archiving a workspace immediately and irreversibly revokes all its API keys
- Default workspace ID: it appears in the `anthropic-workspace-id` response header, is accepted by Get Workspace and Update Workspace (Update rejects a new name), and is the `scope` of a Developer API key scoped to it. The Usage and Cost Analytics API reports its usage under that ID; the legacy Usage and Cost API shows `workspace_id: null`
- The `anthropic-workspace-id` response header carries the `wrkspc_` ID that the request's key or token resolved to (absent on Admin API requests and on failures before authentication such as 401); on Claude Platform on AWS a request names its workspace in that header and IAM policies on the workspace ARN control access
- Role inheritance: organization admins get Workspace Admin on all workspaces, organization billing members get Workspace Billing; users and developers must be added explicitly. In the Admin API the Workspace Limited Developer role is `workspace_restricted_developer`
- Admin API auth: an Admin API key, an `org:admin` OAuth token, or a personal/service-account key scoped to the organization (workspace-scoped keys do not work)
- Create / Update Workspace accept an optional `user_profile_id` (`uprof_...`) that attaches a user profile; List Workspaces can filter with `user_profile_ids[]` (see user-profiles; per the Admin API reference pages and the user profiles guide, retrieved 2026-12-10)
- Source: https://platform.claude.com/docs/en/manage-claude/workspaces (retrieved 2026-12-10)

## Related

- [admin-api](./admin-api.md)
- [rate-limits-api](../usage-cost/rate-limits-api.md)
- [usage-cost-api](../usage-cost/usage-cost-api.md)
