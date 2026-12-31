---
source: https://docs.slack.dev/tools/bolt-js/concepts/receiver
---

# Custom receivers

A receiver parses incoming Slack requests and hands them to the app with `processEvent`.

## Signature / Usage

A custom receiver is a class with `init()`, `start()` and `stop()`. It keeps the `App` passed to `init()`, verifies each incoming request, parses it, and calls `processEvent` with the `body` and an `ack` function. `ack` has to tolerate repeated calls and may be given an `Error`, which should produce a failure status. The official class sample is on the [custom receiver page](https://docs.slack.dev/tools/bolt-js/concepts/receiver).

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
| `init()` | `app: App` | `void` |
| `start()` | `...args` | `Promise<unknown>` |
| `stop()` | `...args` | `Promise<unknown>` |

## Notes

- Corrected from the official docs: the class sample is left out because it processed requests without verifying that they came from Slack.
- Method signatures in the table follow the `Receiver` interface reference.
- `processEvent` throws on unhandled errors.
- The type passed to `customPropertiesExtractor` depends on the receiver (HTTP request or websocket message). The official extractor sample also logs `context`, which can include request headers; avoid that.
- Built-in receivers: `HTTPReceiver`, `ExpressReceiver`, `AwsLambdaReceiver`, `SocketModeReceiver`.

## Related

- [Receiver classes and options](./api-receivers.md)
