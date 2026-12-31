---
source:
  - https://docs.slack.dev/ai/slack-code
  - https://docs.slack.dev/ai/slack-code/slack-code-out-of-the-box
---

# Slack Code

Agents work with people in dedicated code channels whose title, status, context bar and view tabs the app controls.

## Signature / Usage

Enable code channels in the app manifest:

```yaml
features:
  code_channels:
    enabled: true
    slash_command_url: https://example.com/slack/code-channel-commands  # optional
```

On `app_mention`, create a channel from the triggering message:

```http
POST /api/agents.conversations.create
{
  "name": "Fix flaky login test",
  "session_id": "ses_abc123",
  "origin_channel_id": "C0123456789",
  "origin_message_ts": "1717171717.123456"
}
```

Then set status with `agents.sessions.setStatus`, context with `agents.conversations.setProperties`, show work with `agents.conversations.setView`, and finish with `agents.conversations.archive`.

## Options / Props

### Methods

| Method | Use | Scope |
| --- | --- | --- |
| `agents.sessions.rename` | Rename a thread or code channel session | `chat:write` |
| `agents.sessions.setStatus` | Set status (also creates thread sessions); no `loading_message` | `chat:write` |
| `agents.conversations.create` | Create a code channel | `code_channels:manage` |
| `agents.conversations.archive` | Archive, optionally with a summary | `code_channels:manage` |
| `agents.conversations.setProperties` | Context bar and external resource | `code_channels:manage` |
| `agents.conversations.setCommands` | Per-channel slash commands | `code_channels:manage` |
| `agents.conversations.setView` | Create/update a tab: `html`, `diff`, `block_kit`, `canvas`, `list`, `pull_request` | `code_channels:manage` |
| `agents.conversations.listViews` / `removeView` | List / remove tabs | `code_channels:manage` |
| `agents.conversations.getCanvas` | Canvas content and comment threads | `code_channels:manage` |
| `agents.conversations.setCanvasContent` | Replace content, keeping comment anchors | `code_channels:manage` |

For `agents.sessions.*`, pass `thread_ts` for a thread session and omit it for a code channel. A code channel is a single session, so its threads cannot hold separate sessions.

### Scopes and events

| Item | Detail |
| --- | --- |
| `code_channels:manage` | Request explicitly |
| `channels:manage` | Always includes it, even before reinstall (`x-oauth-scopes` will not list it) |
| `assistant:write` | Includes it by default, but admins can turn that off |
| Conversation scopes | `app_mentions:read`, `chat:write`, `channels:history` / `groups:history` |
| `message.session` | Messages from code channels only; same scopes and payloads as `message.channels`/`message.groups`, no duplicate delivery if both are subscribed |

### Authorization errors (methods other than `create`)

| Condition | Error |
| --- | --- |
| Not a code channel | `not_agent_channel` |
| Bot is not the channel's agent | `not_authorized` |

## Notes

- The caller must be the assigned agent bot or a channel member; the bot is invited automatically at creation.
- With code channels enabled, the app receives `app_mention` events and chooses to open a channel or reply in place.
- Socket Mode and hosted apps need no `slash_command_url`.
- To try it without an LLM, the [out-of-the-box prompt](https://docs.slack.dev/ai/slack-code/slack-code-out-of-the-box) builds a scripted Bolt app in a developer sandbox (Node.js 20 or later).
- Sample coding agent apps: [Bolt for JavaScript](https://github.com/slack-samples/bolt-js-coding-agent), [Bolt for Python](https://github.com/slack-samples/bolt-python-coding-agent).

## Related

- [Lifecycle](./slack-code-lifecycle.md)
- [Channel properties](./slack-code-properties.md)
- [PR tabs](./slack-code-pr-tabs.md)
- [Slash commands](./slack-code-slash-commands.md)
