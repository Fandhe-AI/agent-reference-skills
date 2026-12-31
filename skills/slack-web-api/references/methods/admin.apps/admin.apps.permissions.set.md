---
source: https://docs.slack.dev/reference/methods/admin.apps.permissions.set
---

# admin.apps.permissions.set

Sets the permission type governing who can access an app.

## Signature / Usage

```http
POST https://slack.com/api/admin.apps.permissions.set
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.apps.permissions.set` |
| JavaScript (Bolt) | `app.client.admin.apps.permissions.set` |
| Python (Bolt) | `app.client.admin_apps_permissions_set` |
| Java (Bolt) | `app.client().adminAppsPermissionsSet` |

Example success response:

```json
{
  "ok": true,
  "permission_type": "everyone",
  "channel_restriction_mode": "specific_channels",
  "channel_ids": [
    "C00000001",
    "C00000002"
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
| `permission_type` | string | yes | — | Permission type determining who can access the app. Values: `everyone`, `named_entities`, `named_entities_exclude`, `no_one`. |
| `user_ids` | array | no | — | User IDs to allow under `named_entities` visibility (max 200). Example: `['U00000001', 'U00000002', 'U00000003']`. |
| `usergroup_ids` | array | no | — | Encoded usergroup IDs the permission applies to: allowed under `named_entities`, denied under `named_entities_exclude`. Example: `S00000001,S00000002`. |
| `channel_restriction_mode` | string | no | — | Mode defining where the app can be used in channels. Values: `all_channels`, `specific_channels`, `all_channels_except`. |
| `channel_ids` | array | no | — | Encoded channel IDs (max 200) for restrictions: an allowlist for `specific_channels`, an exclusion list for `all_channels_except`. Example: `C00000001,C00000002`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `access_denied` | This actor can't access permissions on this resource. |
| `app_acl_write_failed` | A transient database error such as a deadlock kept the permission change from saving; nothing changed, so retry. |
| `app_not_found` | No such app exists. |
| `channel_ids_required` | `channel_ids` is mandatory if `channel_restriction_mode` is `specific_channels` or `all_channels_except`. |
| `channel_not_found` | Some channel ID is invalid, outside this organization, or a private channel not already set on the app that the caller neither belongs to nor may manage. |
| `channel_restriction_requires_app_access` | Channel access can't be configured while the app is set to `no_one`, as it's unusable in any channel. |
| `channel_restrictions_not_available` | This workspace doesn't have channel restrictions available. |
| `invalid_auth` | The authorization token is invalid. |
| `invalid_channel_restriction_mode` | The `channel_restriction_mode` value is invalid. |
| `invalid_permission_type` | For this app, set `permission_type` to `named_entities` before adding users. |
| `named_entities_cannot_be_empty` | Supply at least one valid named entity. |
| `no_valid_named_entities` | Not one of the given named entities was valid. |
| `not_an_enterprise` | The feature requires an Enterprise Grid plan. |
| `restricted_action` | The user does not have rights to do this. |
| `too_many_named_entities` | Too many `named_entities` for the app permissions setting. |
| `user_not_found` | The actor cannot access at least one valid named entity. A user ID already set on the app under the same `permission_type` is retained even if it no longer resolves (e.g. deactivated). |
| `usergroup_not_found` | The usergroup is invalid. |

## Notes

- With `permission_type` `named_entities`, supply `user_ids`, `usergroup_ids` or both to name who gets access.
- `permission_type` governs users; `channel_restriction_mode` governs channels: `all_channels` (anywhere), `specific_channels` (only `channel_ids`), `all_channels_except` (everywhere but `channel_ids`).
- `channel_ids` is required for `specific_channels` and `all_channels_except`, not `all_channels`.
- Channel restrictions cannot be set while `permission_type` is `no_one`.
- Adjust channels or entities incrementally with `admin.apps.permissions.add` and `admin.apps.permissions.remove`; view with `admin.apps.permissions.list`.
- If restrictions are configured, the response includes `channel_restriction_mode`, plus `channel_ids` for `specific_channels` or `all_channels_except`. A `no_one` permission type reports the mode as `no_one`, since no channel can use the app.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.apps methods](./README.md)
- [Scopes](../../scopes/README.md)
