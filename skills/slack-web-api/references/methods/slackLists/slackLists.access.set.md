---
source: https://docs.slack.dev/reference/methods/slackLists.access.set
---

# slackLists.access.set

Grants a chosen access level on a List to users or channels.

## Signature / Usage

```http
POST https://slack.com/api/slackLists.access.set
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api slackLists.access.set` |
| JavaScript (Bolt) | `app.client.slackLists.access.set` |
| Python (Bolt) | `app.client.slackLists_access_set` |
| Java (Bolt) | `app.client().slackListsAccessSet` |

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
| `access_level` | — | yes | — | The access level to grant. Example: `read`. |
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
- `access_level` `read` allows reading; `write` allows reading and writing.
- `owner` makes the user in `user_ids` the owner; with `channel_ids` it returns `invalid_arguments` since only users can own.
- Only the current file owner may hand ownership to another user, and users from a team other than the List's cannot be upgraded to owner.
- A `—` in the Type column means the official page lists no type.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [slackLists methods](./README.md)
- [Scopes](../../scopes/README.md)
