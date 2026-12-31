---
source: https://docs.slack.dev/ai/agent-context-management
---

# Managing context

Fetch only the workspace data relevant to the goal, keep it as structured state, and pass that state to the LLM each turn.

## Signature / Usage

Workspace search:

```javascript
const result = await client.assistant.search.context({
  query: 'What are the latest decisions on project alpha?',
  action_token: event.action_token,
  content_types: ['messages', 'files', 'channels'],
  channel_types: ['public_channel', 'private_channel'],
  include_context_messages: true,
  limit: 20
});
const matches = result.results?.messages || [];
// Each match includes: content, permalink, channel_id, message_ts, context_messages
```

Thread and channel:

```javascript
const result = await client.conversations.replies({
  channel: match.channel_id,
  ts: match.message_ts,
  limit: 100
});
const replies = result.messages || [];
```

```javascript
const result = await client.conversations.history({
  channel: channelId,
  oldest: String((Date.now() / 1000) - 7 * 24 * 60 * 60),
  limit: 100
});
const messages = result.messages || [];
// Paginate: result.has_more, result.response_metadata.next_cursor
```

State object:

```javascript
const state = {
  goal: '',        // user's current objective
  constraints: '', // date range, channel scope, filters
  decisions: [],   // key decisions identified this session
  artifacts: [],   // outputs created (summaries, canvases, links)
  sources: []      // [{ text, link }] — attribution for cited messages
};
```

## Options / Props

| Source | Use for |
| --- | --- |
| `assistant.search.context` | Messages, files, channels, canvases across the workspace; natural-language questions trigger semantic search |
| `conversations.replies` | One thread; `messages[0]` is the parent |
| `conversations.history` | Surrounding channel messages; paginate with `cursor` while `has_more` |
| `app_context_changed` event | What the user currently has open (ordered `entities`) |

## Notes

- Do not refetch whole threads each turn; summarize old material into state, keeping decisions and open items.
- Set a token budget per request and prefer small relevant slices.
- Use the Conversations API sparingly, only when a full discussion is needed.
- With a bot token, `assistant.search.context` needs the `action_token` from the triggering event. Do not use `search.messages`. See [Real-time Search API](https://docs.slack.dev/apis/web-api/real-time-search-api).
- `app_context_changed` needs the `agent_view` feature. Subscribing also adds `app_context` to `message.im` and `context` to `app_home_opened`; with no entities, `app_context_changed` sends `"context": {}`, while `message.im` and `app_home_opened` leave it out.
- The source's closing "minimal context pattern" handler has unbalanced braces and performs no search, so it is not reproduced here.

## Related

- [Developing an agent](./developing-agents.md)
- [Governance and trust](./agent-governance.md)
- [`assistant.search.context`](https://docs.slack.dev/reference/methods/assistant.search.context)
