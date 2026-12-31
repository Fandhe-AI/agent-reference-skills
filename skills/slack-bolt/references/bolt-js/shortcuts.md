---
source: https://docs.slack.dev/tools/bolt-js/concepts/shortcuts
---

# Shortcuts

`app.shortcut()` handles global shortcuts (found in search) and message shortcuts (in a message's context menu).

## Signature / Usage

```javascript
app.shortcut({ callback_id: 'open_modal', type: 'message_action' }, async ({ shortcut, ack, client, logger }) => {
  try {
    // Acknowledge shortcut request
    await ack();

    // Call the views.open method using one of the built-in WebClients
    const result = await client.views.open({
      trigger_id: shortcut.trigger_id,
      view: {
        type: 'modal',
        title: {
          type: 'plain_text',
          text: 'My App',
        },
        close: {
          type: 'plain_text',
          text: 'Close',
        },
        blocks: [
          {
            type: 'context',
            elements: [
              {
                type: 'mrkdwn',
                text: 'Psssst this modal was designed using <https://app.slack.com/block-kit-builder|*Block Kit Builder*>',
              },
            ],
          },
        ],
      },
    });

    logger.info(result);
  } catch (error) {
    logger.error(error);
  }
});
```

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| `callback_id` | `string` \| `RegExp` | Required identifier |
| `type` | constraint | `shortcut` or `message_action` |
| `shortcut.trigger_id` | string | Used to open a modal |

## Notes

- Call `ack()` for every shortcut.
- Global shortcuts carry no channel ID; message shortcuts do. To get a channel from a global shortcut, put a `conversations_select` in a modal.
- Overlapping `RegExp` listeners all run.

## Related

- [Modals](./modals.md)
- [Listener functions](./listener-functions.md)
