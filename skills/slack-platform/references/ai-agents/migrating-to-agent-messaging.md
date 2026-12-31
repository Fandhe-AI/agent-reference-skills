---
source: https://docs.slack.dev/ai/migrating-to-agent-messaging
---

# Migrating to Agent messaging

Moving an app from the Assistant messaging experience (`assistant_view`) to Agent messaging (`agent_view`).

## Signature / Usage

Detect a user opening the DM (replaces `assistant_thread_started`):

```js
if (event.tab === 'messages')
```

Legacy calls and their replacements:

```http
POST /api/assistant.threads.setStatus
{ "channel_id": "C123", "thread_ts": "1234123.232342", "status": "is typing..." }

POST /api/assistant.threads.setTitle
{ "channel_id": "C123", "thread_ts": "1234123.232342", "title": "Deep sea diving research" }
```

```http
POST /api/agents.sessions.setStatus
{
  "channel_id": "C123",
  "thread_ts": "1234123.232342",
  "status": "processing",
  "title": "Deep sea diving research"
}

POST /api/agents.sessions.rename
{
  "channel_id": "C123",
  "thread_ts": "1234123.232342",
  "title": "Deep sea diving research"
}
```

## Options / Props

| Before | After |
| --- | --- |
| `assistant_view` / `assistant_description` | `agent_view` / `agent_description` |
| `assistant_thread_started` | `app_home_opened` with `tab` `"messages"` |
| `assistant.threads.setStatus` (non-empty `status`) | `agents.sessions.setStatus` with `status: "processing"` |
| `assistant.threads.setStatus` (empty `status`) | `agents.sessions.setStatus` with `status: "active"` |
| `assistant.threads.setTitle` | `agents.sessions.rename` with `title` |
| Per-thread suggested prompts | Prompts at the top of the Messages tab |

## Notes

- `assistant_view` is scheduled for deprecation in [February 2027](https://docs.slack.dev/changelog/2026/08/20/agent-updates).
- The switch to `agent_view` is irreversible and applies to all users; they must hard refresh. Distributed apps need Marketplace review. It can be made in the **Agent** tab of app settings.
- After the switch, DM root messages come from the user, not an `assistant_app_thread` subtype message.
- Migrating adds the [Tasks tab](../surfaces-interactivity/app-home.md) for recurring work.
- Compatibility bridge: legacy `setStatus` / `setTitle` still map onto sessions, and `chat.startStream` / `chat.stopStream` create sessions automatically. Slack plans to deprecate the legacy methods.
- With `agents.sessions.setStatus`, posting a message no longer clears loading: send `active`, or it stays `processing` for up to one hour.
- Subscribe to `agent_session_stopped` to get the stop button, and leave `processing` when it arrives.
- The source also gives a Python check, `if event.get("tab") == "messages"`, which lacks the trailing colon.

## Related

- [Agent sessions](./agent-sessions.md)
- [Developing an agent](./developing-agents.md)
- [App manifest reference](https://docs.slack.dev/reference/app-manifest#features)
