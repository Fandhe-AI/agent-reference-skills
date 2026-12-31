---
source:
  - https://docs.slack.dev/ai/developing-agents
  - https://docs.slack.dev/ai/agent-sessions
  - https://docs.slack.dev/tools/bolt-js/concepts/message-sending
---

# Agent response streaming and session status

Answer a mention with a streamed reply and set the session status from `processing` to `active`.

The steps below are excerpts from the `app_mention` handler in [developing an agent](../references/ai-agents/developing-agents.md). Workspace search, the model call and the Block Kit formatting between them are omitted.

(excerpt) Read the mention and show the working state:

```javascript
  const channel = event.channel;
  const threadTs = event.thread_ts ?? event.ts;
  const userQuery = (event.text || '').trim();

  // 1. Set status immediately for instant feedback
  await client.agents.sessions.setStatus({
    channel_id: channel,
    thread_ts: threadTs,
    status: 'processing'
  });
```

(excerpt) Open the stream and send the plan. `context` comes from the listener arguments:

Adapted (not in the official docs): `recipient_user_id` and `recipient_team_id` are added, and the chunks are `task_update` objects with `title`.

```javascript
  // 2. Open stream with plan mode
  const stream = await client.chat.startStream({
    channel,
    thread_ts: threadTs,
    recipient_user_id: event.user,
    recipient_team_id: context.teamId,
    task_display_mode: 'plan'
  });

  // 3. Send plan to user
  await client.chat.appendStream({
    channel,
    ts: stream.ts,
    chunks: [
      { type: 'task_update', id: 'search', title: 'Search workspace', status: 'in_progress' },
      { type: 'task_update', id: 'build', title: 'Build context', status: 'pending' },
      { type: 'task_update', id: 'compose', title: 'Compose response', status: 'pending' }
    ]
  });
```

(excerpt) Advance the plan as work completes:

Adapted (not in the official docs): the chunks are `task_update` objects with `title`.

```javascript
  // 5. Update plan state for human in the loop
  await client.chat.appendStream({
    channel,
    ts: stream.ts,
    chunks: [
      { type: 'task_update', id: 'search', title: 'Search workspace', status: 'complete' },
      { type: 'task_update', id: 'build', title: 'Build context', status: 'in_progress' }
    ]
  });
```

(excerpt) Finish the stream, then mark the session ready for the next prompt. `parsed` and `blocks` come from the omitted steps:

Adapted (not in the official docs): the summary is sent as a `markdown_text` chunk, because the stream uses chunks.

```javascript
  await client.chat.stopStream({ channel, ts: stream.ts, chunks: [{ type: 'markdown_text', text: parsed.summary }], blocks });

  // Mark the session ready for the next prompt (clears the loading UX)
  await client.agents.sessions.setStatus({
    channel_id: channel,
    thread_ts: threadTs,
    status: 'active'
  });
```

When the agent needs an answer before it can continue, stop the stream as `suspended`, as shown in [agent sessions](../references/ai-agents/agent-sessions.md):

Adapted (not in the official docs): the question is sent as a `markdown_text` chunk, matching the stream above.

```http
POST /api/chat.stopStream
{
  "channel": "C123ABC",
  "ts": "1717171717.654321",
  "chunks": [{ "type": "markdown_text", "text": "What is the intended audience? Experienced diver or newbie?" }],
  "session_status": "suspended"
}
```

## Notes

- These statements run inside an async `app.event('app_mention', async ({ event, client, context }) => { ... })` listener.
- Corrected from the official docs: the source omits `recipient_user_id` / `recipient_team_id` (required in channels), sends `task` chunks and passes `text` to `chat.stopStream`; the [`chat.startStream`](https://docs.slack.dev/reference/methods/chat.startstream), [`chat.appendStream`](https://docs.slack.dev/reference/methods/chat.appendstream) and [`chat.stopStream`](https://docs.slack.dev/reference/methods/chat.stopstream) references define `task_update` chunks and forbid mixing `markdown_text` with `chunks`.
- Bolt's `sayStream` utility wraps these streaming calls. It is `undefined` when no channel or thread timestamp can be taken from the event.
- A stream stays open at most 10 minutes after it starts, and appending does not extend that.
- A `processing` session changes to `active` after one hour; send `processing` again to restart the timer.
- Subscribe to `agent_session_stopped` to get the stop button. The status does not change by itself on stop, so move it off `processing`.
- Only apps declared as agents can create sessions (this adds `assistant:write`), and thread sessions need `chat:write`.
