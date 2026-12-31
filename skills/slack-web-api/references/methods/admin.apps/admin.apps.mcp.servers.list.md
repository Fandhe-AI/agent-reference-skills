---
source: https://docs.slack.dev/reference/methods/admin.apps.mcp.servers.list
---

# admin.apps.mcp.servers.list

Lists third-party app MCP servers approved for an organization.

## Signature / Usage

```http
POST https://slack.com/api/admin.apps.mcp.servers.list
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.apps.mcp.servers.list` |
| JavaScript (Bolt) | `app.client.admin.apps.mcp.servers.list` |
| Python (Bolt) | `app.client.admin_apps_mcp_servers_list` |
| Java (Bolt) | `app.client().adminAppsMcpServersList` |

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | — |
| User token scopes | `admin.apps:read` |
| Plan | Enterprise plan only |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 3: 50+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `limit` | integer | no | `100` | Maximum items to return, from 1 to 1000 inclusive. |
| `cursor` | string | no | — | Pass the previous call's `next_cursor` to get the next page. Example: `5c3e53d5`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `feature_not_enabled` | The team lacks the MCP server admin API feature, or the workspace's plan excludes Admin APIs. |
| `internal_error` | An internal error occurred. |
| `invalid_auth` | The authorization token is invalid. |
| `invalid_cursor` | The `cursor` is invalid or has stopped being valid. |
| `not_an_admin` | Only org owners or Admins have access to this method. |
| `not_an_enterprise` | The feature requires an Enterprise Grid plan. |
| `restricted_action` | The user does not have rights to do this. |
| `two_factor_setup_required` | Two-factor authentication must be configured. |

## Notes

- The list comes from the org's MCP server allowlist and reflects allowlist state, not whether installs or scopes are live: servers of uninstalled (not deleted) apps still appear.
- Paginate with the `cursor` from `response_metadata`.
- Manage access with `admin.apps.mcp.servers.permissions.list` and `admin.apps.mcp.servers.permissions.set`.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.apps methods](./README.md)
- [Scopes](../../scopes/README.md)
