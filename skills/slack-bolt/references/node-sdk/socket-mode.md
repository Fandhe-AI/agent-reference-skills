---
source:
  - https://docs.slack.dev/tools/node-slack-sdk/socket-mode
  - https://docs.slack.dev/tools/node-slack-sdk/migration/socket-mode/migrating-socket-mode-package-to-v3
  - https://docs.slack.dev/tools/node-slack-sdk/migration/socket-mode/migrating-socket-mode-package-to-v2
---

# @slack/socket-mode: SocketModeClient

Receives events, interactions and slash commands over a WebSocket, using an app-level token.

## Signature / Usage

Adapted (not in the official docs): the listener logs only the event type, not the whole event.

```typescript
import { SocketModeClient, LogLevel } from '@slack/socket-mode';
import { ProxyAgent } from 'undici';

const dispatcher = new ProxyAgent('http://corporate.proxy:8080');

const client = new SocketModeClient({
  appToken: process.env.SLACK_APP_TOKEN,
  logLevel: LogLevel.DEBUG,
  dispatcher,
});

client.on('message', async ({ event, ack }) => {
  await ack();
  console.log(event.type);
});

await client.start();
```

`dispatcher` and `logLevel` are optional. Slash commands can reply in the acknowledgement:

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

Error handling (v3, excerpt without the imports):

```typescript
client.on('error', (error) => {
  if (error instanceof SMSendWhileDisconnectedError) {
    console.log('Not connected, will retry...');
  } else if (error instanceof SMWebsocketError) {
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

| Error class | When thrown |
| --- | --- |
| `SMWebsocketError` | WebSocket connection or protocol failure |
| `SMPlatformError` | Slack API error, e.g. from `apps.connections.open` |
| `SMNoReplyReceivedError` | Message not acknowledged in time |
| `SMSendWhileDisconnectedError` | Send while disconnected |
| `SMSendWhileNotReadyError` | Send before the client is ready |

## Notes

- Corrected from the official docs: the slash command listener acknowledges only its own command, so any other command would time out.
- v3 requires Node.js 20 and uses undici WebSocket; `httpAgent` is removed. See [Migration](./migration.md).
- Lifecycle events include `connecting`, `connected` (after Slack's `hello`), `reconnecting` and `error`; use `isActive()` to check the connection.
- For many listeners, consider [Bolt's Socket Mode](../bolt-js/socket-mode.md), which adds routing (`@slack/bolt`).
- The listener samples use a variable named `socketModeClient` and create no client; the construction sample names it `client`.
- Corrected from the official docs: the source sample logs the whole message event, including user content.

## Related

- [Migration](./migration.md)
- [Using Socket Mode](https://docs.slack.dev/apis/events-api/using-socket-mode)
