---
source:
  - https://docs.slack.dev/tools/bolt-js/tutorials/code-assistant
  - https://docs.slack.dev/tools/bolt-js/concepts/using-the-assistant-class
---

# Assistant thread replies with Bolt for JavaScript

Greet a new assistant thread with suggested prompts and answer user messages with an LLM, using the `Assistant` class.

The code below is excerpted from `app.js` in the [code assistant tutorial](https://docs.slack.dev/tools/bolt-js/tutorials/code-assistant). The manifest, the system prompt, the Markdown conversion helper and the `code_assist` custom step are omitted.

(excerpt) Imports, app and model client.

Adapted (not in the official docs): `LogLevel.INFO` replaces `LogLevel.DEBUG`, which writes request payloads to the log.

```js
import { App, LogLevel, Assistant } from '@slack/bolt';
import { config } from 'dotenv';
import { InferenceClient } from '@huggingface/inference';

config();

/** Initialization */
const app = new App({
  token: process.env.SLACK_BOT_TOKEN,
  appToken: process.env.SLACK_APP_TOKEN,
  socketMode: true,
  logLevel: LogLevel.INFO,
});

// HuggingFace configuration
const hfClient = new InferenceClient(process.env.HUGGINGFACE_API_KEY);
```

(excerpt) The assistant.

Adapted (not in the official docs): the current message is filtered out of the thread history, so the model receives it once.

```js
// Create the assistant
const assistant = new Assistant({
  threadStarted: async ({ logger, say, setSuggestedPrompts }) => {
    try {
      await say("Hi! I'm your coding assistant. Ask me any questions about code!");

      const prompts = [
        {
          title: 'Code Example',
          message: 'Show me an example of implementing a binary search tree in JavaScript.',
        },
        {
          title: 'Code Review',
          message: 'What are best practices for writing clean, maintainable code?',
        },
        {
          title: 'Debug Help',
          message: 'How do I debug memory leaks in Node.js applications?',
        },
      ];

      await setSuggestedPrompts({
        prompts,
        title: 'Here are some questions you can ask:',
      });
    } catch (error) {
      logger.error('Error in threadStarted:', error);
    }
  },

  userMessage: async ({ message, client, logger, say, setTitle, setStatus }) => {
    const { channel, thread_ts } = message;

    try {
      await setTitle(message.text);
      await setStatus('is thinking...');

      // Retrieve the Assistant thread history for context of question being asked
      const thread = await client.conversations.replies({
        channel,
        ts: thread_ts,
        oldest: thread_ts,
      });

      // Prepare and tag each message for LLM processing
      const userMessage = { role: 'user', content: message.text };
      const threadHistory = thread.messages.filter((m) => m.ts !== message.ts).map((m) => {
        const role = m.bot_id ? 'assistant' : 'user';
        return { role, content: m.text };
      });

      const messages = [{ role: 'system', content: DEFAULT_SYSTEM_CONTENT }, ...threadHistory, userMessage];

      const modelResponse = await hfClient.chatCompletion({
        model: 'Qwen/Qwen2.5-Coder-32B-Instruct',
        messages,
        max_tokens: 2000,
      });

      await setStatus('is typing...');
      await say(convertMarkdownToSlack(modelResponse.choices[0].message.content));
    } catch (error) {
      logger.error('Error in userMessage:', error);
      await say("I'm sorry, I ran into an error processing your request. Please try again.");
    }
  },
});

// Register the assistant with the app
app.assistant(assistant);
```

(excerpt) Start the app:

```js
// Start the app
(async () => {
  try {
    await app.start();
    app.logger.info('⚡️ Code Assistant app is running!');
  } catch (error) {
    app.logger.error('Failed to start app:', error);
  }
})();
```

## Notes

- Corrected from the official docs: `conversations.replies` already returns the current message, and the source appends it again.
- `Assistant` serves the `assistant_view` experience. New apps can use only `agent_view`, where you handle `app_home_opened` and `message.im` yourself; `assistant_view` is a legacy experience that existing apps may keep. See [Adding agent features](../references/bolt-js/adding-agent-features.md).
- `DEFAULT_SYSTEM_CONTENT` and `convertMarkdownToSlack` are defined in the omitted part of `app.js`.
- The tutorial's manifest enables `assistant_view` and Socket Mode. For the thread flow it subscribes to `assistant_thread_started`, `assistant_thread_context_changed` and `message.im`.
- Set `SLACK_APP_TOKEN`, `SLACK_BOT_TOKEN` and `HUGGINGFACE_API_KEY` in `.env`.
- The app-level token needs `connections:write`. The bot needs `assistant:write`, `chat:write`, and `im:history` for the `message.im` event and the thread history.
- Some `Assistant` features need a paid plan.
- The code imports `dotenv`, for which the tutorial has no separate install step.
