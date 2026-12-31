---
source:
  - https://docs.slack.dev/tools/node-slack-sdk
  - https://docs.slack.dev/tools/node-slack-sdk/getting-started
  - https://docs.slack.dev/tools/node-slack-sdk/typescript
  - https://docs.slack.dev/tools/node-slack-sdk/support-schedule
  - https://docs.slack.dev/tools/node-slack-sdk/tutorials/local-development
---

# Node Slack SDK

A set of independent, single-purpose npm packages for Slack apps in Node.js.

## Signature / Usage

```shell
npm install @slack/web-api @slack/oauth
```

First message, with a bot token (`chat:write`) read from `SLACK_TOKEN`:

```javascript
const { WebClient } = require('@slack/web-api');
```

```javascript
const web = new WebClient(process.env.SLACK_TOKEN);
// The current date
const currentTime = new Date().toTimeString();

(async () => {

  try {
    // Use the `chat.postMessage` method to send a message from this app
    await web.chat.postMessage({
      channel: '#general',
      text: `The current time is ${currentTime}`,
    });
    console.log('Message posted!');
  } catch (error) {
    console.log(error);
  }

})();
```

## Options / Props

| Package | Use |
| --- | --- |
| [`@slack/web-api`](./web-api.md) | Call Web API methods |
| [`@slack/oauth`](./oauth.md) | V2 OAuth install flow |
| [`@slack/webhook`](./webhook.md) | Incoming webhooks and Workflow Builder triggers |
| [`@slack/socket-mode`](./socket-mode.md) | Receive events over WebSocket |
| [`@slack/rtm-api`](./rtm-api.md) | Legacy RTM client, no longer developed |
| [`@slack/events-api`](./events-api.md) | EOL since May 31st, 2021 |
| [`@slack/interactive-messages`](./interactive-messages.md) | EOL since May 31st, 2021 |

## Notes

- Setup: create the app, add **Bot Token Scopes** under **OAuth & Permissions**, install it to the workspace, then copy the **Bot User OAuth Access Token** (`xoxb`). Keep it secret and out of source code.
- Invite the bot before it posts in a channel (`/invite @YourBotUser`).
- For the two EOL packages, [Bolt for JavaScript](../bolt-js/getting-started.md) is the recommended replacement (`@slack/bolt`).

### Local development

| Transport | Setup | Trade-off |
| --- | --- | --- |
| Socket Mode | Turn on **Enable Socket Mode**; app-level token with `connections:write` (**Basic Information** > **App-Level Tokens**) | Recommended to start; not allowed for Slack Marketplace listing; long-lived connection is more exposed to network faults |
| HTTP | Public Request URL; locally use a proxy such as `ngrok http 3000` | May be more resilient to network disruption; needs extra setup |

- Put the Request URL on both the **Interactivity and Shortcuts** and **Events Subscriptions** pages. For Events, Slack sends a `challenge` request to verify it.
- Events arrive only after you subscribe to them; `message.im`, for example, needs `im:history`.
- Most events need scopes (`reaction_added` needs `reactions:read`). Reinstall the app after adding event types that require new scopes.

### Node.js and TypeScript versions

- The overview page states Node v14 or higher; the newer [package major versions](./migration.md) (`web-api` v8, `socket-mode` v3, `webhook` v8) require Node.js 20. Check the major version you install.
- Latest majors of `@slack/web-api` and `@slack/webhook` support building with TypeScript 5.3.x; newer minor versions may introduce breaking changes. v6: TypeScript 4.1.0+; v5: 3.3.0+; v4: 2.7.0+. The minimum is set to the newest TypeScript at each major release.
- Response data is fully typed since `@slack/web-api` 6.2 (earlier releases typed arguments only).
- `@types/bluebird@1.x` can conflict; use v2 or later.

### Support schedule

- A Node version is supported at least until the next Node.js LTS maintenance end (about every 12 months).
- End of support for a major version is announced at least 90 days before that date; the new major ships within 30 days of the announcement.
- After maintenance ends there are 30 days of soft maintenance (critical fixes, low-impact contributions), then end-of-life.

## Related

- [Web API client](./web-api.md)
- [Migration guides](./migration.md)
