---
source: https://docs.slack.dev/tools/bolt-js/concepts/web-api
---

# Using the Web API

Listeners receive a `WebClient` as `client`; `app.client` is available outside them.

## Signature / Usage

Adapted (not in the official docs): `post_at` is computed inside the listener, one minute ahead, instead of a fixed 2019 timestamp.

```javascript
app.message('wake me up', async ({ message, client, logger }) => {
  try {
    const oneMinuteFromNow = Math.floor(Date.now() / 1000) + 60;
    // Call chat.scheduleMessage with the built-in client
    const result = await client.chat.scheduleMessage({
      channel: message.channel,
      post_at: oneMinuteFromNow,
      text: 'Summer has come and passed',
    });
  } catch (error) {
    logger.error(error);
  }
});
```

## Options / Props

| Client | Token |
| --- | --- |
| Listener `client` | Constructor token, or the `authorize` result for the event (handled by built-in OAuth) |
| `app.client` | Pass `token` yourself, for unauthorized requests or calls outside listeners |

## Notes

- Methods return a Promise resolving to Slack's response.
- For org-wide installs some methods need `team_id`; Bolt tries to infer it from the incoming payload and passes it to `client`.
- Corrected from the official docs: `chat.scheduleMessage` rejects a past `post_at` with `time_in_past` (method reference), so the fixed timestamp always failed.

## Related

- [Authorization](./authorization.md)
- [Web API methods](https://docs.slack.dev/reference/methods)
