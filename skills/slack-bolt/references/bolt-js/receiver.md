---
source: https://docs.slack.dev/tools/bolt-js/concepts/receiver
---

# Custom receivers

A receiver parses incoming Slack requests and hands them to the app with `processEvent`.

## Signature / Usage

```javascript
import { createServer } from 'node:http';
import express from 'express';

class SimpleReceiver {
  constructor(signingSecret, endpoints) {
    this.app = express();
    this.server = createServer(this.app);

    for (const endpoint of endpoints) {
      this.app.post(endpoint, this.requestHandler.bind(this));
    }
  }

  init(app) {
    this.bolt = app;
  }

  // This is a simple implementation. Look at the ExpressReceiver source for more detail
  async requestHandler(req, res) {
    let ackCalled = false;
    // Assume parseBody function exists to parse incoming requests
    const parsedReq = parseBody(req);
    const event = {
      body: parsedReq.body,
      // Receivers are responsible for handling acknowledgements
      // `ack` should be prepared to be called multiple times and
      // possibly with `response` as an error
      ack: (response) => {
        if (ackCalled) {
          return;
        }

        if (response instanceof Error) {
          res.status(500).send();
        } else if (!response) {
          res.send('');
        } else {
          res.send(response);
        }

        ackCalled = true;
      },
    };
    await this.bolt.processEvent(event);
  }
}
```

The source class also implements `start(port)` and `stop()`.

Extracting custom properties with a built-in receiver:

```javascript
const app = new App({
  token: process.env.SLACK_BOT_TOKEN,
  receiver: new HTTPReceiver({
    signingSecret: process.env.SLACK_SIGNING_SECRET,
    customPropertiesExtractor: (req) => {
      return {
        headers: req.headers,
        foo: 'bar',
      };
    },
  }),
});
```

## Options / Props

| Method | Parameters | Returns |
| --- | --- | --- |
| `init()` | `app: App` | `unknown` |
| `start()` | none | `Promise` |
| `stop()` | none | `Promise` |

## Notes

- The sample shows no request signature verification; a real receiver must verify that requests come from Slack.
- `processEvent` throws on unhandled errors.
- The type passed to `customPropertiesExtractor` depends on the receiver (HTTP request or websocket message). The sample logs `context`, which can include request headers.
- Built-in receivers: `HTTPReceiver`, `ExpressReceiver`, `AwsLambdaReceiver`, `SocketModeReceiver`.

## Related

- [Receiver classes and options](./api-receivers.md)
