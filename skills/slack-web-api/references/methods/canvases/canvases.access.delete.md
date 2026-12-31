---
source: https://docs.slack.dev/reference/methods/canvases.access.delete
---

# canvases.access.delete

Removes access to a canvas for the given channels or users.

## Signature / Usage

```http
POST https://slack.com/api/canvases.access.delete
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api canvases.access.delete` |
| JavaScript (Bolt) | `app.client.canvases.access.delete` |
| Python (Bolt) | `app.client.canvases_access_delete` |
| Java (Bolt) | `app.client().canvasesAccessDelete` |

Example success response:

```json
{
  "ok": true
}
```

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
| `channel_ids` | array | no | — | Channel whose access to remove (exactly 1 item). Example: `["C1234ABCD"]`. |
| `user_ids` | array | no | — | User whose access to remove (exactly 1 item). Example: `["U1234ABCD"]`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `canvas_disabled_user_team` | Canvas is turned off on the team the user belongs to. |
| `canvas_not_found` | The canvas targeted for permission revocation isn't available. |
| `channel_not_found` | No channel could be found. |
| `invalid_parameters` | Either `user_ids` or `channel_ids` has to be supplied. |
| `restricted_action` | The user does not have rights to do this. |
| `user_not_found` | Some user could not be located. |

## Notes

- Canvases require a paid Slack plan.
- Only regular channels are accepted; DM and MPDM channel IDs make the request fail.
- If a channel was granted write access, passing a member's user ID will not remove that person's access; change the channel-level permission, which affects all members.
- A `—` in the Type column means the official page lists no type.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [canvases methods](./README.md)
- [Scopes](../../scopes/README.md)
