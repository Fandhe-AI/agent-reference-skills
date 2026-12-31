---
source: https://docs.slack.dev/reference/methods/admin.apps.mcp.servers.permissions.set
---

# admin.apps.mcp.servers.permissions.set

Sets who in the organization can use an MCP server.

## Signature / Usage

```http
POST https://slack.com/api/admin.apps.mcp.servers.permissions.set
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.apps.mcp.servers.permissions.set` |
| JavaScript (Bolt) | `app.client.admin.apps.mcp.servers.permissions.set` |
| Python (Bolt) | `app.client.admin_apps_mcp_servers_permissions_set` |
| Java (Bolt) | `app.client().adminAppsMcpServersPermissionsSet` |

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | — |
| User token scopes | `admin.apps:write` |
| Plan | Enterprise plan only |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 3: 50+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `app_id` | string | yes | — | Encoded app ID. Example: `A0000000001`. |
| `server_id` | string | yes | — | Encoded MCP server ID. Example: `Amcp0000000001`. |
| `permission_type` | string | yes | — | Permission type that determines who can use the MCP server. Values: `everyone`, `no_one`, `named_entities`, `named_entities_exclude`. |
| `user_ids` | array | no | — | User IDs for `named_entities` or `named_entities_exclude` (max 200). Example: `['U00000001', 'U00000002']`. |
| `usergroup_ids` | array | no | — | Encoded usergroup IDs (max 200). Example: `S00000001,S00000002`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `app_not_found` | No such app exists. |
| `entities_not_supported` | `user_ids` or `usergroup_ids` were sent with a `permission_type` that takes no named entities; only `named_entities` and `named_entities_exclude` accept them. |
| `invalid_auth` | The authorization token is invalid. |
| `invalid_permission_type` | `permission_type` has an invalid value. |
| `named_entities_cannot_be_empty` | A `permission_type` of `named_entities` or `named_entities_exclude` needs at least one valid named entity. |
| `no_valid_named_entities` | All supplied named entities were invalid. |
| `not_an_enterprise` | The feature requires an Enterprise Grid plan. |
| `restricted_action` | The user does not have rights to do this. |
| `server_acl_entities_not_in_scope` | Some server ACL entities fall outside the app-level ACL's scope. |
| `server_acl_type_broader_than_app` | The selected permission type is broader than the app-level ACL permits. |
| `server_not_found` | This app has no such MCP server. |
| `user_not_found` | One or more user IDs are invalid. |
| `usergroup_not_found` | One or more usergroup IDs are invalid. |

## Notes

- For `permission_type` of `named_entities` or `named_entities_exclude`, pass `user_ids`, `usergroup_ids` or both to name the affected entities.
- View current permissions with `admin.apps.mcp.servers.permissions.list`; list org-approved servers with `admin.apps.mcp.servers.list`.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.apps methods](./README.md)
- [Scopes](../../scopes/README.md)
