---
source: https://docs.slack.dev/ai/developing-agents
---

# Agent responses

Delivering an agent's output by streaming or posting, then ending the processing state and collecting feedback.

## Signature / Usage

Start, append and stop a stream (`ts` comes from the start call):

```json
{
  "channel": "D12345678",
  "thread_ts": "1503435956.000248",
  "task_display_mode": "plan",
  "chunks": [
    {
      "type": "markdown_text",
      "text": "Let me help you with that!"
    }
  ]
}
```

```json
{
  "channel": "D12345678",
  "ts": "1503435956.000247",
  "chunks": [
    {
      "type": "task_update",
      "id": "task_1",
      "title": "Fetching weather data",
      "status": "complete",
      "output": "Found weather data from 1 source",
      "sources": [
        {
          "type": "url",
          "url": "https://weather.com/",
          "text": "weather.com"
        }
      ]
    }
  ]
}
```

Bolt helpers:

```python
from slack_bolt import SayStream

def handle_message(say_stream: SayStream):
    """Stream a response to a message."""
    streamer = say_stream()
    streamer.append(markdown_text="Here's my response...")
    streamer.append(markdown_text="And here's more...")
    streamer.stop()
```

```js
app.message('*', async ({ sayStream }) => {
  const stream = sayStream();
  await stream.append({ markdown_text: "Here's my response..." });
  await stream.append({ markdown_text: "And here's more..." });
  await stream.stop();
});
```

Long task: post a plan block, then update it.

```json
{
  "channel": "C123ABC456",
  "thread_ts": "1717171717.123456",
  "text": "Researching scuba diving destinations",
  "blocks": [
    {
      "type": "plan",
      "title": "Researching scuba diving destinations",
      "tasks": [
        { "task_id": "search", "title": "Searching dive site reviews", "status": "in_progress" },
        { "task_id": "compare", "title": "Comparing conditions by season", "status": "pending" }
      ]
    }
  ]
}
```

Feedback buttons:

```js
const feedbackBlock = {
  type: 'context_actions',
  elements: [
    {
      type: 'feedback_buttons',
      action_id: 'feedback',
      positive_button: {
        text: { type: 'plain_text', text: 'Good Response' },
        accessibility_label: 'Submit positive feedback on this response',
        value: 'good-feedback',
      },
      negative_button: {
        text: { type: 'plain_text', text: 'Bad Response' },
        accessibility_label: 'Submit negative feedback on this response',
        value: 'bad-feedback',
      },
    },
  ],
};
```

An `app_mention` handler skeleton (status, stream, search, finish):

Adapted (not in the official docs): the channel stream gets the required recipient IDs, and the final text is passed to `chat.stopStream` as a `markdown_text` chunk.

```javascript
app.event('app_mention', async ({ event, client, context }) => {
  const channel = event.channel;
  const threadTs = event.thread_ts ?? event.ts;
  const userQuery = (event.text || '').trim();

  // 1. Set status immediately for instant feedback
  await client.agents.sessions.setStatus({
    channel_id: channel,
    thread_ts: threadTs,
    status: 'processing'
  });

  // 2. Open stream with plan mode
  const stream = await client.chat.startStream({
    channel,
    thread_ts: threadTs,
    task_display_mode: 'plan',
    recipient_user_id: event.user,
    recipient_team_id: context.teamId
  });

  // 4. Search workspace for relevant context
  const searchResult = await client.assistant.search.context({
    query: userQuery,
    action_token: event.action_token,
    content_types: ['messages', 'files', 'channels'],
    channel_types: ['public_channel', 'private_channel'],
    include_context_messages: true,
    limit: 20
  });

  // ...

  await client.chat.stopStream({ channel, ts: stream.ts, chunks: [{ type: 'markdown_text', text: parsed.summary }], blocks });

  // Mark the session ready for the next prompt (clears the loading UX)
  await client.agents.sessions.setStatus({
    channel_id: channel,
    thread_ts: threadTs,
    status: 'active'
  });
});
```

## Options / Props

| Delivery | Use when |
| --- | --- |
| `chat.startStream` / `appendStream` / `stopStream` | Output is slow to generate but finishes well within 10 minutes |
| `chat.postMessage` (+ `chat.update`) | The model answers fast, or work is long (multi-step tools, research, background jobs) |

| `agents.sessions.setStatus` value | When |
| --- | --- |
| `processing` | Work has started (loading indicator and stop button); resend to reset the 1-hour timeout |
| `active` | Response delivered |
| `suspended` | User input is needed to continue |

## Notes

- A stream stays open for at most 10 minutes from `chat.startStream`; appends do not extend it. Slack then finalizes the content and marks unfinished tasks `error`. See [stream limits](https://docs.slack.dev/reference/methods/chat.startstream#limits).
- Always set the session status when posting with `chat.postMessage`; it marks the message as agent interaction and signals completion.
- Do not update a plan message too often, to stay within rate limits.
- Posting a message does not clear the loading UX set by `agents.sessions.setStatus`. The legacy `assistant.threads.setStatus` still auto-clears through the [compatibility bridge](./migrating-to-agent-messaging.md).
- An `icon_button` (for example `trash`) inside `context_actions` can offer message deletion. Handle clicks via `block_actions` payloads.
- On later turns, reuse the stored state object as LLM input; repeat the search only when the goal has changed.
- The source is inconsistent about stream chunks: the API samples use `task_update` with `title`, while its full example appends `task` chunks with `text`. Check the method reference before copying.
- Corrected from the official docs: the full example starts a channel stream without `recipient_user_id` / `recipient_team_id` (required there per the `chat.startStream` page) and passes `text` to `chat.stopStream`, which has no such argument.

## Related

- [Developing an agent](./developing-agents.md)
- [Agent sessions](./agent-sessions.md)
- [`chat.startStream`](https://docs.slack.dev/reference/methods/chat.startstream)
