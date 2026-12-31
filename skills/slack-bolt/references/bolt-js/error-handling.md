---
source: https://docs.slack.dev/tools/bolt-js/concepts/error-handling
---

# Error handling

Catch errors in listeners; `app.error()` receives the rest, and `HTTPReceiver` adds handlers for specific failure paths.

## Signature / Usage

Adapted (not in the official docs): the bot `token` option is added.

```javascript
import { App, HTTPReceiver } from '@slack/bolt';

const app = new App({
  token: process.env.SLACK_BOT_TOKEN,
  receiver: new HTTPReceiver({
    signingSecret: process.env.SLACK_SIGNING_SECRET,
    // more specific, focussed error handlers
    dispatchErrorHandler: async ({ error, logger, response }) => {
      logger.error(`dispatch error: ${error}`);
      response.writeHead(404);
      response.write('Something is wrong!');
      response.end();
    },
    processEventErrorHandler: async ({ error, logger, response }) => {
      logger.error(`processEvent error: ${error}`);
      // acknowledge it anyway!
      response.writeHead(200);
      response.end();
      return true;
    },
    unhandledRequestHandler: async ({ logger, response }) => {
      logger.info('Acknowledging this incoming request because 2 seconds already passed...');
      // acknowledge it anyway!
      response.writeHead(200);
      response.end();
    },
    unhandledRequestTimeoutMillis: 2000, // the default is 3001
  }),
});

// A more generic, global error handler
app.error(async (error) => {
  // Check the details of the error to handle cases where you should retry sending a message or stop the app
  app.logger.error(error);
});
```

With extra context (v3.8.0 and later):

```javascript
const app = new App({
  signingSecret: process.env.SLACK_SIGNING_SECRET,
  token: process.env.SLACK_BOT_TOKEN,
  extendedErrorHandler: true,
});

app.error(async ({ error, logger, context, body }) => {
  // Log the error using the logger passed into Bolt
  logger.error(error);

  if (context.teamId) {
    // Do something with the team's ID for debugging purposes
  }
});
```

## Options / Props

| Option | Triggered when / Meaning |
| --- | --- |
| `dispatchErrorHandler` | Request hit an unexpected path |
| `processEventErrorHandler` | Processing (middleware, authorization) threw |
| `unhandledRequestHandler` | Request was never acknowledged |
| `unhandledRequestTimeoutMillis` | Wait before the unhandled handler runs; default `3001` |
| `extendedErrorHandler` | `app.error` receives `{ error, logger, context, body }` |

## Notes

- Corrected from the official docs: the first sample passes no `token`, `authorize` or OAuth settings, and `App` refuses to initialize without one of them.
- Custom handlers must answer the request themselves with `response.writeHead()` and `response.end()`.
- Check that properties exist on `context` and `body`: they vary by event and by how far the request got.
- Without a global handler, uncaught errors are logged to the console.
- The `200` in the sample `processEventErrorHandler` drops the event even for authorization failures: Slack retries only deliveries that get no HTTP 2xx in time. Reply with an error status if redelivery matters.

## Related

- [Error types](./api-errors.md)
- [HTTP receiver options](./api-receivers.md)
