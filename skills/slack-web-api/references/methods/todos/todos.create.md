---
source: https://docs.slack.dev/reference/methods/todos.create
---

# todos.create

Creates a to-do for the authorizing user, from free text or from a Slack message.

## Signature / Usage

```http
POST https://slack.com/api/todos.create
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api todos.create` |
| JavaScript (Bolt) | `app.client.todos.create` |
| Python (Bolt) | `app.client.todos_create` |
| Java (Bolt) | `app.client().todosCreate` |

Example success response:

```json
{
    "ok": true,
    "todo": {
        "id": "bWVzc2FnZTpDMDEyMzQ1Njc4OToxNzUyOTY5NjAwLjAwMDIwMDo",
        "title": "Can we sync on the Q3 planning thread tomorrow?",
        "status": "pending",
        "date_created": 1753056000,
        "date_due": 1753142400,
        "source_type": "message",
        "channel_id": "C0123456789",
        "message_ts": "1752969600.000200",
        "permalink": "https://example.slack.com/archives/C0123456789/p1752969600000200"
    }
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | — |
| User token scopes | `todos:write` |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 2: 20+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `title` | string | no | — | Plain-text title, 1 to 500 characters. Required for free-text to-dos; ignored for message to-dos (`channel_id` with `message_ts`), which use the message preview. |
| `date_due` | integer | no | — | Due time in Unix seconds; omit for no due date. Allowed range is `2` to `4294967295`: lower values are reserved and higher ones (usually milliseconds) are rejected. |
| `channel_id` | — | no | — | Source message's channel. Send with `message_ts` for a message to-do; leave both out for free text. |
| `message_ts` | string | no | — | Source message's timestamp. Must accompany `channel_id`; sending just one of the pair gives `invalid_arguments`. Example: `1752969600.000200`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `already_saved` | A to-do for that message already exists for the user. |
| `channel_not_found` | `channel_id` is invalid or the user can't see that channel. |
| `feature_not_enabled` | `todos.create` is not available in this workspace. |
| `internal_error` | Creating the to-do failed. |
| `invalid_arguments` | Validation failed: `title` empty or over 500 characters, `date_due` under 2 or over 4294967295, malformed `channel_id` or `message_ts`, or only one of those two sent. |
| `message_not_found` | `channel_id` has no message at `message_ts`. |
| `team_access_not_granted` | `channel_id` does not exist, or the app has no grant in any workspace containing that channel. |
| `title_required` | Provide `title`, or `channel_id` plus `message_ts` to save a message; `title` is mandatory for to-dos not tied to a message. |

## Notes

- Requires a user token with `todos:write`.
- Free-text to-do: pass `title`; `source_type` becomes `manual`.
- Message to-do: pass `channel_id` with `message_ts`; `source_type` becomes `message` and the message preview is used as the title. The user needs access to the message, and an already saved one returns `already_saved`.
- `date_due` takes Unix seconds, not milliseconds.
- Edit or complete it later with `todos.update`. To-dos cannot be deleted through a method.
- A `—` in the Type column means the official page lists no type.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [todos methods](./README.md)
- [Scopes](../../scopes/README.md)
