---
source: https://docs.slack.dev/reference/methods/canvases.access.set
---

# canvases.access.set

Sets the access level of channels or users on a canvas.

## Signature / Usage

```http
POST https://slack.com/api/canvases.access.set
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api canvases.access.set` |
| JavaScript (Bolt) | `app.client.canvases.access.set` |
| Python (Bolt) | `app.client.canvases_access_set` |
| Java (Bolt) | `app.client().canvasesAccessSet` |

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | `canvases:write` |
| User token scopes | `canvases:write` |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 3: 50+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `canvas_id` | — | yes | — | Encoded canvas ID. Example: `F1234ABCD`. |
| `access_level` | — | yes | — | Access level to grant. Values: `read`, `write`, `owner`. |
| `channel_ids` | array | no | — | Channels to update (1 to 20); only when `user_ids` is not given. Example: `["C1234ABCD"]`. |
| `user_ids` | array | no | — | Users to update (1 to 20); only when `channel_ids` is not given. Example: `["U1234ABCD"]`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `canvas_disabled_user_team` | The user's team has Canvas disabled. |
| `canvas_not_found` | The canvas targeted for a permission update isn't available. |
| `channel_not_found` | No channel could be found. |
| `failed_to_update_user_ids` | Updating the given `user_ids` failed. |
| `invalid_parameters` | Define either `user_ids` or `channel_ids`, never both. |
| `restricted_action` | The user does not have rights to do this. |
| `user_not_found` | Some user could not be located. |

## Notes

- Requires a paid plan. `channel_ids` and `user_ids` cannot be passed together.
- `access_level`: `read`, `write` (read and write) or `owner`. `owner` is for users only (`channel_ids` gives `invalid_arguments`), can be granted only by the current owner, and not to users from a team other than the canvas's.
- Share the canvas link with the channel or user first. A `user_ids` update fails unless the canvas was sent to that user directly, even if they belong to a channel where it was shared; channel-level permissions must be changed per channel.
- DM and MPDM channel IDs are rejected; to share into them, use individual user IDs.
- A `—` in the Type column means the official page lists no type.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [canvases methods](./README.md)
- [Scopes](../../scopes/README.md)
