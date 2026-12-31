---
source: https://docs.slack.dev/tools/bolt-js/concepts/message-sending
---

# Sending messages

`say()` posts to the conversation behind the triggering event; `sayStream` streams a reply into it.

## Signature / Usage

```javascript
app.event('reaction_added', async ({ event, say }) => {
  if (event.reaction === 'calendar') {
    await say({
      blocks: [
        {
          type: 'section',
          text: {
            type: 'mrkdwn',
            text: 'Pick a date for me to remind you',
          },
          accessory: {
            type: 'datepicker',
            action_id: 'datepicker_remind',
            initial_date: '2019-04-28',
            placeholder: {
              type: 'plain_text',
              text: 'Select a date',
            },
          },
        },
      ],
    });
  }
});
```

Streaming with feedback buttons:

Adapted (not in the official docs): `setStatus()` is awaited.

```js
app.event('app_mention', async ({ sayStream, setStatus }) => {
  await setStatus({
    status: 'Thinking...',
    loading_messages: ['Waking up...', 'Loading a witty response...'],
  });
  const stream = sayStream({ buffer_size: 100 });
  await stream.append({ markdown_text: 'Thinking... :thinking_face:\n\n' });
  await stream.append({ markdown_text: 'Here is my response!' });
  await stream.stop({ blocks: [feedbackBlock] });
});
```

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

## Options / Props

`sayStream` is offered to `app.event` and `app.message` listeners and fills these from the event:

| Parameter | Source |
| --- | --- |
| `channel_id` | Event payload |
| `thread_ts` | Event payload, falling back to `ts` |
| `recipient_team_id` | Event `team_id` (`enterprise_id` for org installs) |
| `recipient_user_id` | Event `user_id` |

## Notes

- `sayStream` is `undefined` when `channel_id` or `thread_ts` cannot be derived.
- It wraps `WebClient.chatStream()` from the Node Slack SDK. The agent features guide names it `WebClient.chat.stream`.
- Outside a listener, or for custom error handling, call `chat.postMessage` through the client.
- Clicking a feedback button sends a block action to the app.
- Corrected from the official docs: the sample did not await `setStatus`, leaving a rejected status call unhandled and unordered with the stream (the agent features guide awaits it).

## Related

- [Agent features](./adding-agent-features.md)
- [Using the Web API](./web-api.md)
