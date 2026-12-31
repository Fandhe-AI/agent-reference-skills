---
source: https://docs.slack.dev/reference/methods/chat.getPermalink
---

# chat.getPermalink

Returns a permalink URL for an existing message.

## Signature / Usage

```http
GET https://slack.com/api/chat.getPermalink
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api chat.getPermalink` |
| JavaScript (Bolt) | `app.client.chat.getPermalink` |
| Python (Bolt) | `app.client.chat_getPermalink` |
| Java (Bolt) | `app.client().chatGetPermalink` |

Example success response:

```json
{
  "ok": true,
  "channel": "C123ABC456",
  "permalink": "https://ghostbusters.slack.com/archives/C1H9RESGA/p135854651500008"
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | — |
| User token scopes | — |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded` |
| Rate limit | Special rate limits apply. |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `channel` | string | yes | — | ID of the conversation or channel that holds the message. |
| `message_ts` | string | yes | — | The message's `ts`, which identifies it uniquely within the channel. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `channel_not_found` | An invalid `channel` was passed. |
| `message_not_found` | No message was found for `message_ts`. |

## Notes

- Turns a channel ID and message timestamp into an HTTP permalink; works with threads and every conversation type.
- For a threaded message the permalink format differs: the path points to the reply, while the query parameters refer to the parent message.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [chat methods](./README.md)
- [Scopes](../../scopes/README.md)
