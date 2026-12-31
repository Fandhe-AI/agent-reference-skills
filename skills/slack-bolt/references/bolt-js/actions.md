---
source: https://docs.slack.dev/tools/bolt-js/concepts/actions
---

# Actions

`app.action()` handles interactive component events such as button clicks and menu selections.

## Signature / Usage

```javascript
app.action({ action_id: 'select_user', block_id: 'assign_ticket' }, async ({ body, client, ack, logger }) => {
  await ack();
  try {
    // Make sure the action isn't from a view (modal or app home)
    if (body.message) {
      const result = await client.reactions.add({
        name: 'white_check_mark',
        timestamp: body.message.ts,
        channel: body.channel.id,
      });

      logger.info(result);
    }
  } catch (error) {
    logger.error(error);
  }
});
```

Reply through the `response_url`:

```javascript
app.action('user_select', async ({ action, ack, respond }) => {
  await ack();
  if (action.type === 'users_select') {
    await respond(`You selected <@${action.selected_user}>`);
  }
});
```

## Options / Props

| Item | Description |
| --- | --- |
| Identifier | `action_id` as `string` or `RegExp` |
| Constraint object | Any combination of `callback_id`, `block_id`, `action_id` (`string` or `RegExp`) |
| `say()` | Posts to the conversation where the action happened |
| `respond()` | Posts to `response_url`; supports `response_type` (`in_channel` / `ephemeral`), `replace_original`, `delete_original` |

## Notes

- Every action listener must call `ack()`.
- The full view payload is in `body`.

## Related

- [Listener functions](./listener-functions.md)
- [`block_actions` payload](https://docs.slack.dev/reference/interaction-payloads/block_actions-payload)
