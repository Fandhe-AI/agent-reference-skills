---
source: https://docs.slack.dev/tools/bolt-js/concepts/message-listening
---

# Listening to messages

`app.message()` is shorthand for `event('message')` with optional pattern filtering.

## Signature / Usage

Adapted (not in the official docs): the `bot_message` branch is removed.

```javascript
// This will match any message that contains 👋
app.message(':wave:', async ({ message, say }) => {
  // Handle only newly posted messages here
  if (
    message.subtype === undefined ||
    message.subtype === 'file_share' ||
    message.subtype === 'thread_broadcast'
  ) {
    await say(`Hello, <@${message.user}>`);
  }
});
```

Regular expression captures and subtype filtering:

Adapted (not in the official docs): the reply uses capture group 1 instead of the whole match.

```javascript
app.message(/^(hi|hello|hey).*/, async ({ context, say }) => {
  // RegExp matches are inside of context.matches
  const greeting = context.matches[1];

  await say(`${greeting}, how are you?`);
});
```

Adapted (not in the official docs): the log records who edited which message, not the old and new text.

```javascript
// Import subtype from the package
import { App, subtype } from '@slack/bolt';

// Matches all message changes from users
app.message(subtype('message_changed'), ({ event, logger }) => {
  // This if statement is required in TypeScript code
  if (event.subtype === 'message_changed' && !event.message.subtype && !event.previous_message.subtype) {
    logger.info(
      `The user ${event.message.user} changed their message ${event.message.ts}`,
    );
  }
});
```

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| `pattern` | `string` \| `RegExp` | Optional; non-matching messages are skipped |
| `context.matches` | array | All `RegExp` match results |
| `subtype(type)` | middleware | Keeps one message subtype, such as `message_changed` or `message_replied` |

## Notes

- Edits, deletions and other subtypes also arrive as `message` events, so check `subtype` when only new posts matter.
- Corrected from the official docs: a `bot_message` event has no `user` (subtype reference), so the greeting would mention nobody.
- Corrected from the official docs: `matches[0]` is the entire matched message because of the trailing `.*`; the greeting is the first capture group.
- Corrected from the official docs: the edit sample logged both versions of the message text; message content is kept out of logs.

## Related

- [Built-in middleware](./middleware.md)
- [Sending messages](./message-sending.md)
