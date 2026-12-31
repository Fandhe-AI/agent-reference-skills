---
source: https://docs.slack.dev/reference/methods/stars.remove
---

# stars.remove

Removes a legacy star, which end users can no longer see, for the authenticated user.

## Signature / Usage

```http
POST https://slack.com/api/stars.remove
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api stars.remove` |
| JavaScript (Bolt) | `app.client.stars.remove` |
| Python (Bolt) | `app.client.stars_remove` |
| Java (Bolt) | `app.client().starsRemove` |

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
| Bot token scopes | — |
| User token scopes | `stars:write` |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 2: 20+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `channel` | string | no | — | Channel to unstar, or with `timestamp`, the channel holding the message to unstar. |
| `file` | string | no | — | The file to unstar. |
| `file_comment` | string | no | — | The file comment to unstar. |
| `timestamp` | string | no | — | Timestamp identifying the message to unstar. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `bad_timestamp` | The `timestamp` value is invalid. |
| `channel_not_found` | No channel, private group or DM matches `channel`. |
| `file_comment_not_found` | The `file_comment` value matches no existing file comment. |
| `file_not_found` | The `file` value refers to no existing file. |
| `message_not_found` | No message matches that `channel` and `timestamp`. |
| `no_item_specified` | None of `file`, `file_comment`, `channel`, and `timestamp` was given. |
| `not_starred` | The authenticated user has not starred the item. |

## Notes

- Deprecated since March 2023. End users can no longer view or interact with stars.
- A saved item cannot be removed through the API. To complete one, call [`todos.update`](../todos/todos.update.md) with the `id` from [`todos.list`](../todos/todos.list.md) as `todo_id` and `status` set to `completed`.
- Works on messages, files, file comments, channels, private groups or DMs.
- Specify one of `file`, `file_comment`, `channel`, or `channel` together with `timestamp`.
- A `star_removed` event is then sent over the RTM API for the calling user.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [stars methods](./README.md)
- [Scopes](../../scopes/README.md)
