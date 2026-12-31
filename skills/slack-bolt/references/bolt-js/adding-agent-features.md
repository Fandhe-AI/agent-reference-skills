---
source: https://docs.slack.dev/tools/bolt-js/concepts/adding-agent-features
---

# Agent features

Building blocks for agents: suggested prompts, thread status, streaming replies and feedback buttons.

## Signature / Usage

Suggested prompts in the `agent_view` Messages tab:

```javascript
const SUGGESTED_PROMPTS = [
  { title: 'Reset Password', message: 'I need to reset my password' },
  { title: 'Request Access', message: 'I need access to a system or tool' },
];

export async function handleAppHomeOpened({ client, event, context, logger }) {
  try {
    // Under agent_view, app_home_opened fires for both the Home tab and the
    // Messages tab (the agent DM). Branch on event.tab.
    if (event.tab === 'messages') {
      // Suggested prompts pin to the top of the Messages tab; no thread_ts required.
      await client.assistant.threads.setSuggestedPrompts({
        channel_id: event.channel,
        title: 'How can I help you today?',
        prompts: SUGGESTED_PROMPTS,
      });
      return;
    }

    // event.tab === 'home': publish your App Home Block Kit view here
  } catch (e) {
    logger.error(`Failed to handle app_home_opened: ${e}`);
  }
}
```

Status, then a streamed answer with feedback buttons:

```javascript
await setStatus({
  status: 'Thinking…',
  loading_messages: [
    'Teaching the hamsters to type faster…',
  ],
});

const streamer = sayStream();
await streamer.append({ markdown_text: responseText });
const feedbackBlocks = buildFeedbackBlocks();
await streamer.stop({ blocks: feedbackBlocks });
```

Feedback handler (excerpt: the official `else` branch, which also replies to negative feedback, is omitted):

```javascript
export async function handleFeedbackButton({ ack, body, client, context, logger }) {
  await ack();

  try {
    const userId = context.userId;
    const channelId = body.channel.id;
    const messageTs = body.message.ts;
    const feedbackValue = body.actions[0].value;

    if (feedbackValue === 'good-feedback') {
      await client.chat.postEphemeral({
        channel: channelId,
        user: userId,
        thread_ts: messageTs,
        text: 'Glad that was helpful! :tada:',
      });
    }

    logger.debug(`Feedback received: value=${feedbackValue}, message_ts=${messageTs}`);
  } catch (e) {
    logger.error(`Failed to handle feedback: ${e}`);
  }
}
```

Environment for OAuth over HTTP, needed for the Slack MCP Server:

```sh
SLACK_CLIENT_ID=YOUR_CLIENT_ID
SLACK_CLIENT_SECRET=YOUR_CLIENT_SECRET
SLACK_SIGNING_SECRET=YOUR_SIGNING_SECRET
SLACK_REDIRECT_URI=https://YOUR_NGROK_SUBDOMAIN.ngrok-free.app/slack/oauth_redirect
```

## Options / Props

| Experience | Where conversations happen | Entry event | Status |
| --- | --- | --- | --- |
| `agent_view` | Messages tab | `app_home_opened` with `event.tab === 'messages'` | Default; only option for new apps |
| `assistant_view` | Chat and History tabs | `assistant_thread_started` (prompts need `thread_ts`) | Legacy; migrate |

## Notes

- Invocation paths: `app_mention` in channels, DM messages and the assistant side panel.
- In message handlers, skip events with a `subtype` and bot messages to avoid loops.
- Slack MCP Server: needs HTTP with OAuth (`socket_mode_enabled: false`), and **Model Context Protocol** toggled on under **Agents**.
- The Support Agent sample (Casey) shows these with the Claude Agent SDK and OpenAI Agents SDK: `https://github.com/slack-samples/bolt-js-support-agent`.
- Keep the `.env` file with these secrets out of version control.
- Migration details: agent messaging experience changelog, `https://docs.slack.dev/changelog/2026/06/30/agent-messages-tab`.

## Related

- [Sending messages](./message-sending.md)
- [Assistant class](./using-the-assistant-class.md)
- [Slack MCP Server](https://docs.slack.dev/ai/slack-mcp-server/developing)
