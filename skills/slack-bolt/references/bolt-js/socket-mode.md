---
source: https://docs.slack.dev/tools/bolt-js/concepts/socket-mode
---

# Socket Mode

Socket Mode receives Slack traffic over a WebSocket through `SocketModeReceiver` (`@slack/bolt` 3.0.0+).

## Signature / Usage

```javascript
import { App } from '@slack/bolt';

const app = new App({
  token: process.env.BOT_TOKEN,
  socketMode: true,
  appToken: process.env.APP_TOKEN,
});

(async () => {
  await app.start();
  app.logger.info('⚡️ Bolt app started');
})();
```

Explicit receiver:

```javascript
import { App, SocketModeReceiver } from '@slack/bolt';

const socketModeReceiver = new SocketModeReceiver({
  appToken: process.env.APP_TOKEN,

  // enable the following if you want to use OAuth
  // clientId: process.env.CLIENT_ID,
  // clientSecret: process.env.CLIENT_SECRET,
  // stateSecret: process.env.STATE_SECRET,
  // scopes: ['channels:read', 'chat:write', 'app_mentions:read', 'channels:manage', 'commands'],
});

const app = new App({
  receiver: socketModeReceiver,
  // disable token line below if using OAuth
  token: process.env.BOT_TOKEN,
});
```

## Notes

- Enable Socket Mode in app settings first.
- The app-level token is created under **Basic Information**.
- No public request URL is needed.

## Related

- [Receiver classes and options](./api-receivers.md)
- [Proxy and TLS in v5](./migration-v5.md)
- [Using Socket Mode](https://docs.slack.dev/apis/events-api/using-socket-mode)
