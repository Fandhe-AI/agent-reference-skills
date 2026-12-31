---
source:
  - https://docs.slack.dev/tools/bolt-js/concepts/using-the-assistant-class
  - https://docs.slack.dev/tools/bolt-js/configurations
  - https://docs.slack.dev/tools/bolt-js/tutorials/ai-assistant
  - https://docs.slack.dev/tools/bolt-js/tutorials/code-assistant
---

# Assistant class

`Assistant` handles the events of the assistant messaging experience (`assistant_view`) and is registered with `app.assistant()`.

## Signature / Usage

```js
const assistant = new Assistant({
  threadStarted: assistantThreadStarted,
  threadContextChanged: assistantThreadContextChanged,
  userMessage: message,
});

app.assistant(assistant);
```

Greet, save context and suggest prompts:

```js
export const assistantThreadStarted = async ({ event, logger, say, setSuggestedPrompts, saveThreadContext }) => {
  const { context } = event.assistant_thread;

  try {
    await say('Hi, how can I help?');

    await saveThreadContext();

    if (context.channel_id) {
      await setSuggestedPrompts({
        title: 'Perform an action based on the channel',
        prompts: [
          {
            title: 'Summarize channel',
            message: 'Assistant, please summarize the activity in this channel!',
          },
        ],
      });
    }
  } catch (e) {
    logger.error(e);
  }
};
```

Stream an LLM answer:

```js
const streamer = client.chatStream({
  channel: channel,
  recipient_team_id: teamId,
  recipient_user_id: userId,
  thread_ts: thread_ts,
});

for await (const chunk of llmResponse) {
  if (chunk.type === 'response.output_text.delta') {
    await streamer.append({
      markdown_text: chunk.delta,
    });
  }
}
await streamer.stop({ blocks: [feedbackBlock] });
```

## Options / Props

`AssistantConfig`:

| Property | Required | Description |
| --- | --- | --- |
| `threadStarted` | yes | Runs on `assistant_thread_started` |
| `userMessage` | yes | Runs on `message.im` |
| `threadContextChanged` | no | Runs on `assistant_thread_context_changed`; by default the context is saved |
| `threadContextStore` | no | Object with `get` and `save`; replaces `getThreadContext` / `saveThreadContext`. Default `DefaultAssistantContextStore` |

Utilities:

| Utility | Description |
| --- | --- |
| `say(message)` | Posts in the assistant thread |
| `setTitle(title)` | Thread title |
| `setStatus(status)` | Processing status; accepts `loading_messages`; `''` clears |
| `setSuggestedPrompts({ prompts })` | Up to 4 `{ title, message }` prompts |
| `getThreadContext()` / `saveThreadContext()` | Read and persist the thread context |

## Notes

- New apps use the agent messaging experience (`agent_view`) by default; `Assistant` targets the older `assistant_view`.
- Setup: enable **Agents**; scopes `assistant:write`, `chat:write`, `im:history`; events `assistant_thread_started`, `assistant_thread_context_changed`, `message.im`.
- `message.im` carries no channel context, so store it when the thread starts or changes. The default store keeps it in message metadata.
- A status also clears when the app replies.
- Without `Assistant`, listen for the three events yourself.
- On a `not_in_channel` error when reading history, the tutorial code calls `client.conversations.join` and retries.
- The LLM can instead reply in a `markdown` block to avoid formatting conversion.
- Some features need a paid plan.
- Source inconsistencies: the default store is named `DefaultAssistantContextStore`, `DefaultThreadContextStore` and `AssistantThreadContextStore` in different places; one example reads `llmResponse.choices[0]` from an OpenAI Responses API result.
- Template: `https://github.com/slack-samples/bolt-js-assistant-template`.

## Related

- [Agent features](./adding-agent-features.md)
- [Sending messages](./message-sending.md)
