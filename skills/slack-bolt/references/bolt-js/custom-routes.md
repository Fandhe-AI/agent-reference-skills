---
source: https://docs.slack.dev/tools/bolt-js/concepts/custom-routes
---

# Custom HTTP routes

Pass `customRoutes` to `App` (v3.7.0+), or use `ExpressReceiver.router`, to serve extra endpoints such as health checks.

## Signature / Usage

```javascript
const app = new App({
  token: process.env.SLACK_BOT_TOKEN,
  signingSecret: process.env.SLACK_SIGNING_SECRET,
  customRoutes: [
    {
      path: '/health-check',
      method: ['GET'],
      handler: (req, res) => {
        res.writeHead(200);
        res.end(`Things are going just fine at ${req.headers.host}!`);
      },
    },
    {
      path: '/music/:genre',
      method: ['GET'],
      handler: (req, res) => {
        res.writeHead(200);
        res.end(`Oh? ${req.params.genre}? That slaps!`);
      },
    },
  ],
  installerOptions: {
    port: 3001,
  },
});
```

With `ExpressReceiver`:

```javascript
import { App, ExpressReceiver } from '@slack/bolt';

// Create a Bolt Receiver
const receiver = new ExpressReceiver({ signingSecret: process.env.SLACK_SIGNING_SECRET });

// Create the Bolt App, using the receiver
const app = new App({
  token: process.env.SLACK_BOT_TOKEN,
  receiver
});

// Other web requests are methods on receiver.router
receiver.router.post('/secret-page', (req, res) => {
  // You're working with an express req and res now.
  res.send('yay!');
});
```

## Options / Props

| `CustomRoute` key | Type | Description |
| --- | --- | --- |
| `path` | `string` | Route path; `:name` parameters (v3.13.0+, `req.params`) |
| `method` | `string` \| `string[]` | HTTP verbs |
| `handler` | `(req, res) => void` | Request handler |

## Notes

- All three keys are required.
- The port comes from `installerOptions.port`, default `3000`.
- Dynamic parameters work in the built-in `HTTPReceiver` and `SocketModeReceiver`.
- `ExpressReceiver.router` (v2.1.0+) also accepts Express middleware through `router.use`.
- Custom routes are not authenticated by the sample; protect anything sensitive yourself.

## Related

- [Receiver classes and options](./api-receivers.md)
