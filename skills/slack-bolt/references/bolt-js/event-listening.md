---
source: https://docs.slack.dev/tools/bolt-js/concepts/event-listening
---

# Listening to events

`app.event()` handles any Events API event the app is subscribed to.

## Signature / Usage

```javascript
const welcomeChannelId = 'C12345';

// When a user joins the team, send a message in a predefined channel asking them to introduce themselves
app.event('team_join', async ({ event, client, logger }) => {
  try {
    // Call chat.postMessage with the built-in client
    const result = await client.chat.postMessage({
      channel: welcomeChannelId,
      text: `Welcome to the team, <@${event.user.id}>! 🎉 You can introduce yourself in this channel.`,
    });
    logger.info(result);
  } catch (error) {
    logger.error(error);
  }
});
```

## Notes

- `eventType` is a string.
- The Event Subscriptions request URL path must be `/slack/events`, for example `https://example.com/slack/events`.

## Related

- [Message listening](./message-listening.md)
- [Events reference](https://docs.slack.dev/reference/events)
