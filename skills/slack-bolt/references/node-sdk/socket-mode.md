---
source:
  - https://docs.slack.dev/tools/node-slack-sdk/socket-mode
  - https://docs.slack.dev/tools/node-slack-sdk/migration/socket-mode/migrating-socket-mode-package-to-v3
  - https://docs.slack.dev/tools/node-slack-sdk/migration/socket-mode/migrating-socket-mode-package-to-v2
---

# @slack/socket-mode: SocketModeClient

Receives events, interactions and slash commands over a WebSocket, using an app-level token.

## Signature / Usage

Adapted (not in the official docs): the listener logs only the event type, and the `LogLevel.DEBUG` setting is removed.

```typescript
import { SocketModeClient } from '@slack/socket-mode';
import { ProxyAgent } from 'undici';

const dispatcher = new ProxyAgent('http://corporate.proxy:8080');

const client = new SocketModeClient({
  appToken: process.env.SLACK_APP_TOKEN,
  dispatcher,
});

client.on('message', async ({ event, ack }) => {
  await ack();
  console.log(event.type);
});

await client.start();
```

`dispatcher` is optional. Slash commands can reply in the acknowledgement:

Adapted (not in the official docs): other commands are acknowledged too.

```javascript
socketModeClient.on('slash_commands', async ({ body, ack }) => {
  if (body.command === "/the-command") {
    await ack({"text": "I got it!"});
  } else {
    await ack();
  }
});
```

Buttons, shortcuts and modal submissions arrive as `interactive` (excerpt; only the shortcut branch is shown):

```javascript
socketModeClient.on('interactive', async ({ body, ack }) => {
  await ack();
  if (body.callback_id === "the-shortcut") {
    // handle the shortcut here
  }
});
```

Error handling (v3, excerpt: `client` and the `SMWebsocketError` import come from elsewhere):

Adapted (not in the official docs): the branch for send errors is removed.

```typescript
client.on('error', (error) => {
  if (error instanceof SMWebsocketError) {
    console.log('WebSocket issue:', error.cause);
  }
});
```

## Options / Props

| Option | Description |
| --- | --- |
| `appToken` | App-level token with `connections:write` |
| `dispatcher` | undici `Dispatcher` for WebSocket and internal HTTP calls (v3) |
| `clientOptions` | Options for the internal `WebClient`; with `clientOptions.fetch`, `dispatcher` covers only the WebSocket |
| `logLevel` | Log verbosity |

| Error class | When raised |
| --- | --- |
| `SMWebsocketError` | WebSocket failure (`error` event), or a failed write in `ack()` |
| `SMPlatformError` | Exported but not thrown by the current client |
| `SMNoReplyReceivedError` | Exported but not thrown by the current client |
| `SMSendWhileDisconnectedError` | `ack()` rejects: no WebSocket exists |
| `SMSendWhileNotReadyError` | `ack()` rejects: the WebSocket is not active |

## Notes

- Corrected from the official docs: the slash command listener acknowledges only its own command, so any other command would time out.
- v3 requires Node.js 20 and uses undici WebSocket; `httpAgent` is removed. See [Migration](./migration.md).
- Lifecycle events include `connecting`, `connected` (after Slack's `hello`), `reconnecting` and `error`; use `client.websocket?.isActive()` to check the connection.
- For many listeners, consider [Bolt's Socket Mode](../bolt-js/socket-mode.md), which adds routing (`@slack/bolt`).
- The listener samples use a variable named `socketModeClient` and create no client; the construction sample names it `client`.
- Corrected from the official docs: the source sample logs the whole message event, including user content.
- Setup: turn on **Enable Socket Mode** in the app settings. The `message` listener also needs an Event Subscription such as `message.im` with its scope (`im:history`).
- `LogLevel.DEBUG` writes every incoming payload, message text included, to the log; keep it out of production.
- Send failures do not reach the `error` event: they reject the `ack()` promise, so wrap `await ack()` in `try` / `catch` to handle them.
- Corrected from the official docs: the source's `error` handler checks `SMSendWhileDisconnectedError`, but only `SMWebsocketError` is emitted there, and `SMPlatformError` / `SMNoReplyReceivedError` are never constructed outside tests ([SDK source](https://github.com/slackapi/node-slack-sdk/blob/main/packages/socket-mode/src/SocketModeClient.ts)). `apps.connections.open` failures surface as `@slack/web-api` errors.
- Corrected from the official docs: `SocketModeClient` has no `isActive()` method; it belongs to the object in its `websocket` property ([SDK source](https://github.com/slackapi/node-slack-sdk/blob/main/packages/socket-mode/src/SlackWebSocket.ts)).

## Related

- [Migration](./migration.md)
- [Using Socket Mode](https://docs.slack.dev/apis/events-api/using-socket-mode)
