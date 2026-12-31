---
source: https://docs.slack.dev/tools/bolt-js/legacy/hubot-migration
---

# Migrating from Hubot (legacy)

Map Hubot script concepts to Bolt equivalents.

## Signature / Usage

```javascript
app.message('react', async ({ message, context, client, logger }) => {
  try {
    const result = await client.reactions.add({
      token: context.botToken,
      name: 'star',
      channel: message.channel,
      timestamp: message.ts,
    });
  } catch (error) {
    logger.error(error);
  }
});
```

## Options / Props

| Hubot | Bolt |
| --- | --- |
| `hear()` | `app.message()` |
| `send()` | `await say()` |
| `reply()` | `say()` with `<@user>`, or `respond()` |
| `respond()` | `app.event('app_mention')` |
| `react()` | `app.event('reaction_added')` |
| `presenceChange` | No equivalent |
| Receive middleware | Global middleware |
| Listener middleware | Listener middleware |
| Response middleware | Wrap `say()` / `respond()` yourself |
| Brain | Conversation store |
| `@slack/client` `WebClient` | `client` argument |

## Notes

- Hubot's Slack adapter uses the RTM API; Bolt's default receiver uses the Events API.
- External Hubot scripts are not supported.
- The guide quotes a minimum of Node `v10.0.0`; later versions require much newer Node (see migration pages).
- Sample: `https://github.com/slackapi/bolt-js/blob/%40slack/bolt%403.0.0/examples/hubot-example/script.js`.

## Related

- [Conversation stores](./conversation-store.md)
- [Migrating to v5](./migration-v5.md)
