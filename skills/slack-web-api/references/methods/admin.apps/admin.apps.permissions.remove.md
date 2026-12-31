---
source: https://docs.slack.dev/reference/methods/admin.apps.permissions.remove
---

# admin.apps.permissions.remove

Revokes entity access to an app whose permission type is `named_entities`.

## Signature / Usage

```http
POST https://slack.com/api/admin.apps.permissions.remove
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.apps.permissions.remove` |
| JavaScript (Bolt) | `app.client.admin.apps.permissions.remove` |
| Python (Bolt) | `app.client.admin_apps_permissions_remove` |
| Java (Bolt) | `app.client().adminAppsPermissionsRemove` |

Example success response:

```json
{
  "ok": true,
  "permission_type": "everyone",
  "channel_restriction_mode": "specific_channels",
  "channel_ids": [
    "C00000001"
  ]
}
```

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
| `user_ids` | array | no | — | User IDs whose `named_entities` access to revoke (max 50). Example: `['U00000001', 'U00000002', 'U00000003']`. |
| `usergroup_ids` | array | no | — | Encoded usergroup IDs. Example: `S00000001,S00000002`. |
| `channel_ids` | array | no | — | Encoded channel IDs (max 200) to remove from the restriction list; meaning depends on `channel_restriction_mode`, set via `admin.apps.permissions.set`. Example: `C00000001,C00000002`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `access_denied` | This actor can't access permissions on this resource. |
| `app_acl_not_found` | The app has no ACL. |
| `app_acl_write_failed` | A transient database error such as a deadlock kept the permission change from saving; nothing changed, so retry. |
| `app_not_found` | No such app exists. |
| `channel_not_found` | At least one channel ID is invalid. |
| `failed_to_update_channels` | Updating the channel restriction list failed. |
| `internal_error` | An internal error occurred. |
| `invalid_auth` | The authorization token is invalid. |
| `invalid_channel_restriction_mode` | Channels cannot be removed while `channel_restriction_mode` is `all_channels`. |
| `invalid_permission_type` | For this app, set `permission_type` to `named_entities` before removing users. |
| `named_entities_cannot_be_empty` | At least one valid named entity is required. |
| `not_an_enterprise` | The feature requires an Enterprise Grid plan. |
| `restricted_action` | The user does not have rights to do this. |
| `too_many_named_entities` | The app permissions setting received too many named entities. |
| `user_not_found` | The `user_ids` value is invalid. |

## Notes

- Also removes channels from the app's channel restriction list. At least one of `user_ids`, `usergroup_ids` or `channel_ids` is required.
- `channel_ids` edits the allowlist (`specific_channels`) or exclusion list (`all_channels_except`); channels cannot be removed in `all_channels` mode.
- Grant with `admin.apps.permissions.add`, change type with `admin.apps.permissions.set`, view with `admin.apps.permissions.list`.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.apps methods](./README.md)
- [Scopes](../../scopes/README.md)
