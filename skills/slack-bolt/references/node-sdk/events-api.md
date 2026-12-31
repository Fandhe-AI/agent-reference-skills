---
source: https://docs.slack.dev/tools/node-slack-sdk/legacy/events-api
---

# @slack/events-api (end of life)

Legacy adapter that verifies Events API requests and emits them as events; EOL since May 31st, 2021.

## Signature / Usage

Adapted (not in the official docs): the listener logs only the channel ID, not the user's message text.

```javascript
const { createEventAdapter } = require('@slack/events-api');
const slackSigningSecret = process.env.SLACK_SIGNING_SECRET;
const slackEvents = createEventAdapter(slackSigningSecret);
const port = process.env.PORT || 3000;

// Attach listeners to events by Slack Event "type". See: /reference/events/message.im
slackEvents.on('message', (event) => {
  console.log(`Received a message event in channel ${event.channel}`);
});

(async () => {
  const server = await slackEvents.start(port);
  console.log(`Listening for events on ${server.address().port}`);
})();
```

With Express, mount the adapter before any body parser:

```javascript
app.use('/my/path', slackEvents.requestListener());
```

## Options / Props

| Option | Description |
| --- | --- |
| `includeBody` | Listeners also receive the event envelope |
| `includeHeaders` | Listeners also receive request headers (retry info) |
| `waitForResponse` | Listeners receive `respond()` and must call it within 3 seconds |

| `respond` form | Effect |
| --- | --- |
| `respond()` | Normal success |
| `respond(error)` | `error.status` sets the HTTP status |
| `respond(null, options)` | `failWithNoRetry`, `redirectLocation` or `content` |

## Notes

- Removed from the project; migrate to [Bolt for JavaScript](../bolt-js/getting-started.md) ([samples](./migration.md)).
- `createEventAdapter(signingSecret)` requires the signing secret. The built-in server listens on `/slack/events`; `stop()` shuts it down.
- A body parsed before the adapter causes an error and a `500` response.
- Handle listener errors with `on('error', ...)`, otherwise the process crashes.
- Debug with `DEBUG=@slack/events-api:*` (development only). The package also ships a `slack-verify` CLI to answer the URL verification challenge.
- Corrected from the official docs: the source sample writes message text to the log, which exposes user content.
- Receiving direct messages (`message.im`) requires that event subscription and the `im:history` scope.

## Related

- [Interactive messages](./interactive-messages.md)
- [Migration](./migration.md)
