---
source: https://docs.slack.dev/reference/methods/slackLists.access.delete
---

# slackLists.access.delete

Revokes List access from the given channels or users.

## Signature / Usage

```http
POST https://slack.com/api/slackLists.access.delete
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api slackLists.access.delete` |
| JavaScript (Bolt) | `app.client.slackLists.access.delete` |
| Python (Bolt) | `app.client.slackLists_access_delete` |
| Java (Bolt) | `app.client().slackListsAccessDelete` |

Example success response:

```json
{
  "ok": true,
  "failed_to_update_channel_ids": [
    "C12345678"
  ]
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | `lists:write` |
| User token scopes | `lists:write` |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 3: 50+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Authentication token. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `list_id` | — | yes | — | The List's encoded ID. Example: `F1234ABCD`. |
| `channel_ids` | array | no | — | Channels whose access to update; only when `user_ids` is absent. Example: `["C1234ABCD"]`. |
| `user_ids` | array | no | — | Users whose access to update; only when `channel_ids` is absent. Example: `["U1234ABCD"]`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `channel_not_found` | No channel could be found. |
| `failed_to_update_user_ids` | The specified user IDs could not be updated. |
| `invalid_parameters` | Provide exactly one of `user_ids` or `channel_ids`. |
| `list_not_found` | The List whose permissions you want to change is unavailable. |
| `lists_disabled_user_team` | The user's team has Lists disabled. |
| `restricted_action` | The user does not have rights to do this. |
| `user_not_found` | Some user could not be located. |

## Notes

- Lists require a paid Slack plan.
- Pass at least one of `channel_ids` or `user_ids`, never both.
- Error responses exist for cases where access could not be revoked for some channels or some users.
- A `—` in the Type column means the official page lists no type.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [slackLists methods](./README.md)
- [Scopes](../../scopes/README.md)
