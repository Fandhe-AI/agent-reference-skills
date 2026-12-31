---
source: https://docs.slack.dev/reference/methods/stars.add
---

# stars.add

Adds a legacy star, which end users can no longer see, for the authenticated user.

## Signature / Usage

```http
POST https://slack.com/api/stars.add
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api stars.add` |
| JavaScript (Bolt) | `app.client.stars.add` |
| Python (Bolt) | `app.client.stars_add` |
| Java (Bolt) | `app.client().starsAdd` |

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
| `channel` | string | no | — | Channel to star, or with `timestamp`, the channel holding the message to star. |
| `file` | string | no | — | The file to star. |
| `file_comment` | string | no | — | The file comment to star. |
| `timestamp` | string | no | — | Timestamp identifying the message to star. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `already_starred` | The authenticated user has starred this item already. |
| `bad_timestamp` | The `timestamp` value is invalid. |
| `channel_not_found` | No channel, private group or DM matches `channel`. |
| `external_channel_migrating` | The channel is being actively migrated. |
| `file_comment_not_found` | The `file_comment` value matches no existing file comment. |
| `file_not_found` | The `file` value refers to no existing file. |
| `message_not_found` | No message matches that `channel` and `timestamp`. |
| `no_item_specified` | None of `file`, `file_comment`, `channel`, and `timestamp` was given. |

## Notes

- Deprecated since March 2023. Do not use it to save items for a user: end users can no longer view or interact with stars, and [`star_added`](../../events/star_added.md) is no longer emitted.
- To save a message for later, call [`todos.create`](../todos/todos.create.md) with `channel_id` and `message_ts`. Files, file comments and channels have no replacement.
- Items can be messages, files, file comments, channels, private groups or DMs.
- Specify one of `file`, `file_comment`, `channel`, or `channel` together with `timestamp`.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [stars methods](./README.md)
- [Scopes](../../scopes/README.md)
