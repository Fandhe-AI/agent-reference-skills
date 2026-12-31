---
source: https://docs.slack.dev/reference/methods/admin.apps.permissions.add
---

# admin.apps.permissions.add

Grants entities access to an app whose permission type is `named_entities`.

## Signature / Usage

```http
POST https://slack.com/api/admin.apps.permissions.add
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.apps.permissions.add` |
| JavaScript (Bolt) | `app.client.admin.apps.permissions.add` |
| Python (Bolt) | `app.client.admin_apps_permissions_add` |
| Java (Bolt) | `app.client().adminAppsPermissionsAdd` |

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | — |
| User token scopes | `admin.apps:write` |
| Plan | Enterprise plan only |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 2: 20+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `app_id` | string | yes | — | Encoded app ID. Example: `A0000000001`. |
| `user_ids` | array | no | — | User IDs to allow under `named_entities` visibility (max 50). Example: `['U00000001', 'U00000002', 'U00000003']`. |
| `usergroup_ids` | array | no | — | Encoded usergroup IDs. Example: `S00000001,S00000002`. |
| `channel_ids` | array | no | — | Encoded channel IDs (max 200) to add to the channel restriction list; meaning depends on the app's `channel_restriction_mode`, set via `admin.apps.permissions.set`. Example: `C00000001,C00000002`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `access_denied` | This actor can't access permissions on this resource. |
| `app_acl_not_found` | The app has no ACL. |
| `app_not_found` | No such app exists. |
| `channel_not_found` | Some channel ID is invalid, outside this organization, or a private channel the caller neither belongs to nor may manage. |
| `failed_to_update_channels` | Updating the channel restriction list failed. |
| `internal_error` | An internal error occurred. |
| `invalid_auth` | The authorization token is invalid. |
| `invalid_channel_restriction_mode` | Channels cannot be added while `channel_restriction_mode` is `all_channels`; configure a restriction mode with set first. |
| `invalid_entities` | The entities are invalid. |
| `invalid_permission_type` | For this app, set `permission_type` to `named_entities` before adding users. |
| `no_valid_named_entities` | Not one of the given named entities was valid. |
| `not_an_enterprise` | The feature requires an Enterprise Grid plan. |
| `restricted_action` | The user does not have rights to do this. |
| `too_many_named_entities` | The app permissions setting received too many named entities. |
| `user_not_found` | The `user_ids` value is invalid. |

## Notes

- Pass `user_ids`, `usergroup_ids` or both to add them to the access list. `channel_ids` adds channels to the channel restriction list, which is refused while the mode is `all_channels`.
- `permission_type` must already be `named_entities`; set it with `admin.apps.permissions.set`.
- Revoke with `admin.apps.permissions.remove` and inspect with `admin.apps.permissions.list`.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.apps methods](./README.md)
- [Scopes](../../scopes/README.md)
