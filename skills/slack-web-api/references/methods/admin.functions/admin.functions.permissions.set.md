---
source: https://docs.slack.dev/reference/methods/admin.functions.permissions.set
---

# admin.functions.permissions.set

Sets a function's visibility and, for `named_entities`, which users or workspaces can use it.

## Signature / Usage

```http
POST https://slack.com/api/admin.functions.permissions.set
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.functions.permissions.set` |
| JavaScript (Bolt) | `app.client.admin.functions.permissions.set` |
| Python (Bolt) | `app.client.admin_functions_permissions_set` |
| Java (Bolt) | `app.client().adminFunctionsPermissionsSet` |

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | — |
| User token scopes | `admin.workflows:read` |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 3: 50+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `function_id` | string | yes | — | ID of the function whose permissions to set. |
| `visibility` | string | no | — | Visibility of the function. Values: `everyone`, `app_collaborators`, `named_entities`, `no_one`. |
| `user_ids` | array | no | — | User IDs allowed when visibility is `named_entities`; at most `200`. Example: `['U00000001', 'U00000002', 'U00000003']`. |
| `permissions` | array | no | — | The function's permissions, given as an array. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `access_denied` | This actor can't access permissions on this resource. |
| `function_not_found` | The function being referenced does not exist. |
| `invalid_permission` | The permission value is not valid. |
| `invalid_permission_type` | The permission type value is not valid. |
| `invalid_setting` | `app_collaborators` cannot be set for apps your team/org does not own. |
| `invalid_visibility` | The visibility value is not valid. |
| `restricted_action` | The actor cannot access this resource's permissions. |
| `unknown_method` | No such API method. |

## Notes

- Replaces the existing permissions.
- Admins can only tighten the permissions set by the function itself, never broaden them.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.functions methods](./README.md)
- [Scopes](../../scopes/README.md)
