---
source:
  - https://docs.slack.dev/tools/bolt-js/concepts/global-middleware
  - https://docs.slack.dev/tools/bolt-js/concepts/listener-middleware
  - https://docs.slack.dev/tools/bolt-js/concepts/context
  - https://docs.slack.dev/tools/bolt-js/configurations
---

# Middleware and context

Global middleware (`app.use`) runs for every request before listener middleware, which is passed ahead of a listener.

## Signature / Usage

Adapted (not in the official docs): the log records only the user ID, not the message text.

```javascript
// Listener middleware that filters out messages from a bot
async function noBotMessages({ message, next }) {
  if (!message.bot_id) {
    await next();
  }
}

// The listener only receives messages from humans
app.message(noBotMessages, async ({ message, logger }) => {
  // Handle only newly posted messages
  if (message.subtype === undefined || message.subtype === 'file_share' || message.subtype === 'thread_broadcast') {
    logger.info(`(MSG) User: ${message.user}`);
  }
});
```

Enrich `context` for later steps (listener middleware for a slash command, whose payload has `user_id`):

Adapted (not in the official docs): `tz_offset` is read from the `user` object, after checking the response.

```javascript
async function addTimezoneContext({ payload, client, context, next }) {
  const result = await client.users.info({
    user: payload.user_id,
    include_locale: true,
  });
  if (!result.ok || !result.user) {
    throw new Error('users.info returned no user');
  }

  // Add user's timezone context
  context.tz_offset = result.user.tz_offset;

  // Pass control to the next middleware function
  await next();
}
```

Typed custom context (TypeScript):

```typescript
import { App } from '@slack/bolt';

interface CustomContext {
  requestLabel: string;
}

const app = new App<CustomContext>({
  token: process.env.SLACK_BOT_TOKEN,
  signingSecret: process.env.SLACK_SIGNING_SECRET,
});

app.use(async ({ context, next }) => {
  context.requestLabel = 'incoming request';
  await next();
});
```

## Options / Props

Built-in middleware, exported from `@slack/bolt`:

| Name | Scope | Keeps or filters |
| --- | --- | --- |
| `ignoreSelf` | Global | Drops the app's own events; on by default |
| `onlyActions` / `onlyCommands` / `onlyShortcuts` | Global | Only that request type |
| `onlyEvents` | Global | Only events |
| `onlyOptions` | Global | Only option requests |
| `onlyViewActions` | Global | Only `view_submission` / `view_closed` |
| `directMention` | Listener | `message` events starting with a mention of the app |
| `matchCommandName(pattern)` | Listener | Command name matches `pattern` |
| `matchConstraints(constraint)` | Listener | `block_id`, `action_id`, `callback_id`, `type` |
| `matchEventType(pattern)` | Listener | Event `type` matches |
| `matchMessage(pattern)` | Listener | `message` / `app_mention` text matches |
| `subtype(type)` | Listener | Exact `message` subtype |

## Notes

- Middleware calls `await next()` to continue, or `throw` to send an error back up the chain (ultimately to the global error handler).
- Avoid calling `next()` inside a `try` block, which would also catch errors thrown downstream.
- A TypeScript context generic only declares types; set the property in middleware on every request, before anything reads it.
- Since v4, `directMention` and `ignoreSelf` are passed directly, not invoked. The configurations page still writes them as `directMention()` and `ignoreSelf()`.
- In custom function executions, `context.functionBotAccessToken` holds a function-scoped bot token.
- Corrected from the official docs: `users.info` nests `tz_offset` inside `user` (method reference response example), so reading it from the top level yields `undefined`.
- Corrected from the official docs: the bot-message sample logged the whole message text; message content is kept out of logs.

## Related

- [Listener functions](./listener-functions.md)
- [Error handling](./error-handling.md)
- [Migrating to v4](./migration-v4.md)
