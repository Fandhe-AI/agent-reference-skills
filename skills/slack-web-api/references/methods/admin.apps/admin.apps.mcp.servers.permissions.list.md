---
source: https://docs.slack.dev/reference/methods/admin.apps.mcp.servers.permissions.list
---

# admin.apps.mcp.servers.permissions.list

Lists an app's MCP servers with their access control permissions.

## Signature / Usage

```http
POST https://slack.com/api/admin.apps.mcp.servers.permissions.list
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.apps.mcp.servers.permissions.list` |
| JavaScript (Bolt) | `app.client.admin.apps.mcp.servers.permissions.list` |
| Python (Bolt) | `app.client.admin_apps_mcp_servers_permissions_list` |
| Java (Bolt) | `app.client().adminAppsMcpServersPermissionsList` |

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
| `app_id` | string | yes | — | Encoded app ID. Example: `A0000000001`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `app_not_found` | No such app exists. |
| `internal_error` | Resolving the app's approved domains or ACLs failed internally; retry. |
| `invalid_auth` | The authorization token is invalid. |
| `not_an_enterprise` | The feature requires an Enterprise Grid plan. |
| `restricted_action` | The user does not have rights to do this. |

## Notes

- Change access with `admin.apps.mcp.servers.permissions.set`; list org-approved servers with `admin.apps.mcp.servers.list`.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.apps methods](./README.md)
- [Scopes](../../scopes/README.md)
