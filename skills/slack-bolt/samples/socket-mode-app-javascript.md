---
source: https://docs.slack.dev/tools/bolt-js/creating-an-app
---

# Socket Mode app with Bolt for JavaScript

Reply to a "hello" message with a button and answer the click, over a Socket Mode connection.

In the project directory (excerpt: the directory creation and `npm init` are omitted):

```sh
npm pkg set type=module
```

```sh
npm install @slack/bolt
```

Adapted (not in the official docs): the token is a quoted placeholder.

```sh
export SLACK_BOT_TOKEN="xoxb-your-bot-token"
```

Adapted (not in the official docs): the token is a quoted placeholder.

```sh
export SLACK_APP_TOKEN="xapp-your-app-token"
```

`app.js` (excerpt: the header comment is omitted):

```javascript
import { App } from '@slack/bolt';

// Initializes your app with your bot token and app token
const app = new App({
  token: process.env.SLACK_BOT_TOKEN,
  socketMode: true,
  appToken: process.env.SLACK_APP_TOKEN
});

// Listens to incoming messages that contain "hello"
app.message('hello', async ({ message, say }) => {
  // say() sends a message to the channel where the event was triggered
  await say({
    blocks: [
      {
        "type": "section",
        "text": {
          "type": "mrkdwn",
          "text": `Hey there <@${message.user}>!`
        },
        "accessory": {
          "type": "button",
          "text": {
            "type": "plain_text",
            "text": "Click Me"
          },
          "action_id": "button_click"
        }
      }
    ],
    text: `Hey there <@${message.user}>!`
  });
});

app.action('button_click', async ({ body, ack, say }) => {
  // Acknowledge the action
  await ack();
  await say(`<@${body.user.id}> clicked the button`);
});

(async () => {
  // Start your app
  await app.start(process.env.PORT || 3000);

  app.logger.info('⚡️ Bolt app is running!');
})();
```

Run it:

```sh
node app.js
```

## Notes

- Enable Socket Mode and event subscriptions, and give the app-level token `connections:write`. The bot needs `chat:write` plus the history scope of each message event below.
- Subscribe to the message events you need (`message.channels`, `message.groups`, `message.im`, `message.mpim`; scopes `channels:history`, `groups:history`, `im:history` and `mpim:history` respectively), reinstall the app, and add it to the conversation.
- With Socket Mode on, basic interactivity is enabled, so button clicks need no Request URL.
- The source passes a port to `app.start()` here, while its earlier Socket Mode examples call `app.start()` with no argument.
