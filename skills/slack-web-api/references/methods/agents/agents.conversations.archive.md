---
source: https://docs.slack.dev/reference/methods/agents.conversations.archive
---

# agents.conversations.archive

Archives a code channel, optionally recording a summary message on it.

## Signature / Usage

```http
POST https://slack.com/api/agents.conversations.archive
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api agents.conversations.archive` |
| JavaScript (Bolt) | `app.client.agents.conversations.archive` |
| Python (Bolt) | `app.client.agents_conversations_archive` |
| Java (Bolt) | `app.client().agentsConversationsArchive` |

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
| Bot token scopes | `code_channels:manage` |
| User token scopes | — |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Special rate limits apply. |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Auth token with the `code_channels:manage` scope; it has to be a granular bot token. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `channel_id` | string | yes | — | Code channel to archive. |
| `summary_message_ts` | string | no | — | Timestamp of a code channel message to share back as a threaded reply to the origin message; the channel must have `origin_link` set. Maximum length `32`. Example: `1234567890.123456`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `already_archived` | The channel is already in the archived state. |
| `channel_not_found` | The given `channel_id` doesn't match a valid channel. |
| `no_origin_link` | `summary_message_ts` was sent, but the code channel has no `origin_link`. |
| `not_agent_channel` | The channel given is not a code channel. |
| `not_authorized` | The caller is not an agent bot authorized for the channel. |
| `origin_channel_not_found` | The code channel's origin channel can no longer be accessed. |
| `origin_message_not_found` | The message behind the code channel's `origin_link` was not found. |
| `restricted_action` | The workspace does not permit the bot to archive channels. |
| `summary_message_not_found` | No message in the code channel matches the given `summary_message_ts`. |

## Notes

- Use it once the channel's work is finished; the channel and its history stay visible after archiving.
- `summary_message_ts` (typically your agent's final summary) is saved as the `summary_message` channel property before archiving, so it can still be found later. The official page disagrees with itself about a timestamp that matches no message: its usage text says the archive still succeeds without recording the property, while its error list has `summary_message_not_found`. Handle both outcomes.
- A timestamp that matches no message in the channel is not recorded, and the archive still succeeds.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [agents methods](./README.md)
- [Scopes](../../scopes/README.md)
