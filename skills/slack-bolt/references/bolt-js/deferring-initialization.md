---
source: https://docs.slack.dev/tools/bolt-js/concepts/deferring-initialization
---

# Deferring app initialization

`deferInitialization: true` moves authorization setup into `await app.init()` so its errors can be caught.

## Signature / Usage

```javascript
import { App } from '@slack/bolt';

const app = new App({
  token: process.env.SLACK_BOT_TOKEN,
  signingSecret: process.env.SLACK_SIGNING_SECRET,
  deferInitialization: true,
});

async function startApp() {
  try {
    // Token verification can be awaited and its errors handled here.
    await app.init();

    // Only start accepting requests after successful initialization.
    await app.start(process.env.PORT || 3000);
  } catch (error) {
    app.logger.error('Failed to initialize or start the app', error);
    process.exitCode = 1;
  }
}

void startApp();
```

## Notes

- By default a bot token with token verification can fire an `auth.test` call inside `new App()`; a rejection may escape a surrounding `try`/`catch`.
- Call `init()` before `start()`, otherwise an initialization error is thrown.
- Token verification still happens; it is only postponed.
- Useful on AWS Lambda or Firebase Cloud Functions, where an unhandled rejection can kill the process. There, await initialization in the platform's own startup flow rather than starting a server per invocation.

## Related

- [AWS Lambda deployment](./deploy-aws-lambda.md)
- [Initialization options](./api-app.md)
