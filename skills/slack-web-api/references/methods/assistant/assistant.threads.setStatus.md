---
source: https://docs.slack.dev/reference/methods/assistant.threads.setStatus
---

# assistant.threads.setStatus

Sets the status shown in an AI assistant thread.

## Signature / Usage

```http
POST https://slack.com/api/assistant.threads.setStatus
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api assistant.threads.setStatus` |
| JavaScript (Bolt) | `app.client.assistant.threads.setStatus` |
| Python (Bolt) | `app.client.assistant_threads_setStatus` |
| Java (Bolt) | `app.client().assistantThreadsSetStatus` |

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
| Bot token scopes | `chat:write` |
| User token scopes | — |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Special rate limits apply. |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `channel_id` | string | yes | — | ID of the channel containing the assistant thread. |
| `thread_ts` | string | yes | — | Timestamp of the thread on which to set the status. |
| `status` | string | yes | — | Status text for the bot user, such as 'is thinking...'. It is removed after two minutes if no message is sent. |
| `loading_messages` | array | no | — | Loading messages to rotate through: 1 to 10 items, each 1 to 50 characters. |
| `icon_emoji` | string | no | — | Emoji used as the message icon; takes precedence over `icon_url`. Example: `:chart_with_upwards_trend:`. |
| `icon_url` | string | no | — | Image URL used as the message icon. Example: `http://lorempixel.com/48/48`. |
| `username` | string | no | — | Bot username to display. Example: `My Bot`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `channel_not_found` | An invalid `channel_id` was given. |
| `invalid_thread_ts` | The `thread_ts` given is not valid. |
| `method_not_supported_for_channel_type` | Unsupported conversation type; to set status in a session channel, use `agents.sessions.setStatus`. |
| `reserved_username` | Reserved usernames cannot be used. |

## Notes

- Slack recommends moving to agent sessions: `agents.sessions.setStatus` replaces this method.
- Accepts `assistant:write` or `chat:write` for now; soon only `chat:write`.
- Shown as `<App Name> <status>`, with the name added by Slack. It clears when the app replies or when `status` is an empty string; `loading_messages` are rotated as a loading indicator. Consider localizing both.
- In the Agent messaging experience, calling this after a new DM message auto-opens that thread for the user, so call it only if you will reply in the thread.
- Default rate limit: 600 requests per minute per app per team, with possible per-team overrides.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [assistant methods](./README.md)
- [Scopes](../../scopes/README.md)
