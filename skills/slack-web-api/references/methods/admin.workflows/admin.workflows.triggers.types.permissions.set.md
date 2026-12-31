---
source: https://docs.slack.dev/reference/methods/admin.workflows.triggers.types.permissions.set
---

# admin.workflows.triggers.types.permissions.set

Sets who is permitted to use a trigger type.

## Signature / Usage

```http
POST https://slack.com/api/admin.workflows.triggers.types.permissions.set
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.workflows.triggers.types.permissions.set` |
| JavaScript (Bolt) | `app.client.admin.workflows.triggers.types.permissions.set` |
| Python (Bolt) | `app.client.admin_workflows_triggers_types_permissions_set` |
| Java (Bolt) | `app.client().adminWorkflowsTriggersTypesPermissionsSet` |

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | — |
| User token scopes | `client` |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 3: 50+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `id` | — | yes | — | ID of the trigger type being configured. Example: `['FTT01', 'FTT02', 'FTT03']`. |
| `visibility` | string | no | — | Top-level access setting, described as the function visibility: `everyone`, `named_entities` or `no_one`. Not to be combined with `permissions`. Values: `everyone`, `named_entities`, `no_one`. |
| `user_ids` | array | no | — | User IDs to allow under `named_entities` visibility (max 50). Example: `['U00000001', 'U00000002', 'U00000003']`. |
| `permissions` | object | no | — | Per-type permission objects (the usage text defines an array), each with `type` and `visibility`; an alternative to the top-level `visibility`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `invalid_named_entities` | Named entities visibility needs a valid set of named entities. |
| `invalid_permission_set` | The permission set is not valid. |
| `invalid_permission_type` | That permission type is not valid. |
| `required_visibility` | The resource requires a visibility setting. |
| `restricted_action` | The actor cannot access this resource's permissions. |
| `trigger_type_id_not_found` | The referenced trigger type ID is nonexistent. |
| `user_not_found` | An entry in `user_ids` is invalid. |
| `visibility_is_not_named_entities` | Visibility must be named entities when `user_ids`, `team_ids` or `org_ids` is set. |

## Notes

- `token` (described as a session or cookie authentication token) and `id` are always required.
- Configure either a top-level `visibility` or a `permissions` array, never both. `visibility` is `everyone`, `named_entities` or `no_one`; only `named_entities` needs extra properties.
- Each `permissions` item requires `type` (`trigger_type`, `private_channel_access` or `private_channel_message_access`) and its own `visibility`.
- For `named_entities`, supply at least one non-empty array of `user_ids`, `team_ids` or `org_ids` (enterprise IDs), per item when using the array.
- `user_ids` and `team_ids` are limited to 50 items each. Duplicate values are not allowed in any ID array.
- `team_ids` and `org_ids` are described only in the usage text, not in the argument list.
- The official page conflicts with itself: the argument list types `permissions` as object, while the usage text defines it as an array.
- A `—` in the Type column means the official page lists no type.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.workflows methods](./README.md)
- [Scopes](../../scopes/README.md)
