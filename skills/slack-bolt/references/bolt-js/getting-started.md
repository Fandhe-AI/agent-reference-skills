---
source:
  - https://docs.slack.dev/tools/bolt-js/creating-an-app
  - https://docs.slack.dev/tools/bolt-js
---

# Getting started with Bolt for JavaScript

Bolt for JavaScript (`@slack/bolt`) is the JavaScript framework for Slack apps; this page covers project setup, receiving events and a first listener.

## Signature / Usage

```sh
$ mkdir first-bolt-app
$ cd first-bolt-app
$ npm init
$ npm pkg set type=module
$ npm install @slack/bolt
```

With the Slack CLI instead:

```sh
$ slack create first-bolt-app --template slack-samples/bolt-js-blank-template
$ cd first-bolt-app
$ slack run
```

Socket Mode app that replies to a message and handles the button click:

```javascript
import { App } from '@slack/bolt';

// Initializes your app with your Slack app and bot token
const app = new App({
  token: process.env.SLACK_BOT_TOKEN,
  socketMode: true,
  appToken: process.env.SLACK_APP_TOKEN,
});

// Listens to incoming messages that contain "hello"
app.message('hello', async ({ message, say }) => {
  // say() sends a message to the channel where the event was triggered
  await say(`Hey there <@${message.user}>!`);
});

app.action('button_click', async ({ body, ack, say }) => {
  // Acknowledge the action
  await ack();
  await say(`<@${body.user.id}> clicked the button`);
});

(async () => {
  // Start your app
  await app.start();

  app.logger.info('⚡️ Bolt app is running!');
})();
```

HTTP instead of Socket Mode:

```javascript
const app = new App({
  token: process.env.SLACK_BOT_TOKEN,
  signingSecret: process.env.SLACK_SIGNING_SECRET,
});

(async () => {
  // Start your app
  await app.start(process.env.PORT || 3000);

  app.logger.info('⚡️ Bolt app is running!');
})();
```

## Options / Props

| Setting | Socket Mode | HTTP |
| --- | --- | --- |
| Credentials | Bot token (`xoxb`) and app token (`xapp`) with `connections:write` | Bot token and signing secret |
| Public URL | Not needed | Request URL ending in `/slack/events` |
| Interactivity | On by default | Set the Request URL under **Interactivity & Shortcuts** |
| Typical use | Development, firewalled hosts | Hosted deployments, large organizations, Marketplace distribution |

## Notes

- The `chat:write` bot scope is enough to post messages in channels the app belongs to.
- Message events: `message.channels` (public), `message.groups` (private), `message.im` (DMs), `message.mpim` (group DMs). They need the bot scopes `channels:history`, `groups:history`, `im:history` and `mpim:history`, in that order. Reinstall the app after adding them.
- Keep tokens and the signing secret in environment variables, never in version control.
- Local HTTP development needs a tunnel such as ngrok.
- A button only reaches `app.action()` when its `action_id` matches. The full source sample sends it with `say({ blocks, text })`, where `text` is the notification and accessibility fallback.
- Release notes: `https://github.com/slackapi/bolt-js/releases`.

## Related

- [Initialization options](./api-app.md)
- [Listener functions](./listener-functions.md)
- [Socket Mode](./socket-mode.md)
