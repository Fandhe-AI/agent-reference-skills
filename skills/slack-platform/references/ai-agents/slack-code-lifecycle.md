---
source:
  - https://docs.slack.dev/ai/slack-code/lifecycle
  - https://docs.slack.dev/ai/slack-code/slack-code-out-of-the-box
---

# Code channel lifecycle

Create a channel for multi-step work, keep it updated while working, then archive it with a summary.

## Signature / Usage

While working, set status (`processing`, then `active` when the turn ends):

```http
POST /api/agents.sessions.setStatus
{
  "channel_id": "C9876543210",
  "status": "processing"
}
```

Send a diff when no pull request is involved (no `view_key` fills the Code tab):

```http
POST /api/agents.conversations.setView
{
    "channel_id": "C9876543210",
    "type": "diff",
    "content": "diff --git a/cron.py b/cron.py\n--- a/cron.py\n+++ b/cron.py\n@@ ...",
    "base_branch": "main",
    "head_branch": "agent/migrate-cron"
}
```

Close:

```http
POST /api/agents.conversations.archive
{
  "channel_id": "C9876543210",
  "summary_message_ts": "1717182000.456789"
}
```

Handle user or system stops:

```yaml
event_subscriptions:
  bot_events:
    - agent_session_stopped
```

## Options / Props

### Channel or in-place reply

| Open a code channel | Reply in place |
| --- | --- |
| Multi-step or back-and-forth work | A single message suffices |
| Code changes, builds, tests, PRs | Discussion rather than changes |
| Long output or progress updates | Thread participants want it where they are |
| Explicit request for a session or workspace | If ambiguous, offer a code channel |

### `create` behavior

| Item | Behavior |
| --- | --- |
| Omit `is_private` with an origin | Privacy matches the origin channel; its members can join |
| Omit `name` | Named from the origin message |
| Origin channel and `ts` given | A code channel card unfurls in the origin conversation |
| `session_id` | Idempotency key: retries return the same channel |

### Status

| Status | When |
| --- | --- |
| `active` | Initial state; turn finished with nothing outstanding |
| `processing` | Agent is computing (Slack shows "Working…") |
| `suspended` | Waiting on a user answer |
| `closed` | Does not archive the channel |

### `agent_session_stopped`

| Field | Meaning |
| --- | --- |
| `event.channel` | Affected channel |
| `event.thread_ts` | Set when only a thread is stopped; absent means all channel work |
| `event.streaming_message_ts` | Your in-progress streaming messages |

## Notes

- Post top-level messages (omit `thread_ts`) unless the user threaded first or you answer a specific message. Respond to relevant messages without an @-mention; subscribe to `message.session` or `message.channels`/`message.groups`.
- `chat.startStream` streams at top level when `thread_ts` is omitted (`"0"` still works).
- On stop: halt work, post nothing and call no `agents.sessions.*` / `agents.conversations.*` methods for that context; Slack updates status.
- An `app_mention` can arrive from a code channel you did not create. Confirm with `conversations.info` (see [properties](./slack-code-properties.md)), read the origin link and state, and start work there. Do not create another channel.
- Views: `canvas` (use `access_level: "comment"` to stay sole author), `list`, `block_kit`, `html`. Tabs are keyed by `view_key`, except canvas (`canvas_id`), list (`list_id`) and the Code tab diff. Repeating `setView` with the same key updates it.
- `agents.sessions.rename` renames both channel and session.
- Archiving keeps history, views and context bar, is searchable and reversible; a second archive returns `already_archived`.
- From the starter prompt: the first `setView` on a new channel may fail with `view_creation_failed` (wait 2 seconds, retry once); an `html` view must be a complete document without external scripts or stylesheets; a `rich_text` channel element with `tab_id` (the returned `view_id`, or `"code"`) links to a tab. Skip `app_mention` from code channels if you also handle `message.session`, and ignore bot and subtype messages.

## Related

- [Slack Code overview](./slack-code-overview.md)
- [PR tabs](./slack-code-pr-tabs.md)
