---
source: https://docs.slack.dev/interactivity/implementing-shortcuts
---

# Shortcuts

Global shortcuts (usable anywhere) and message shortcuts (from a message's context menu) that trigger app actions.

## Signature / Usage

```js
// Message shortcut: triggered from a message's context menu
app.shortcut({ callback_id: 'my_message_shortcut', type: 'message_action' }, async ({ shortcut, ack, client, logger }) => {
  // Acknowledge the shortcut request within 3 seconds
  await ack();

  try {
    // The message the shortcut acted on is available in shortcut.message
    await client.views.open({
      trigger_id: shortcut.trigger_id,
      view: { /* your modal view */ }
    });
  } catch (error) {
    logger.error(error);
  }
});

// Global shortcut: triggered from the composer's shortcuts button
app.shortcut({ callback_id: 'my_global_shortcut', type: 'shortcut' }, async ({ shortcut, ack, client, logger }) => {
  // Acknowledge the shortcut request within 3 seconds
  await ack();

  try {
    await client.views.open({
      trigger_id: shortcut.trigger_id,
      view: { /* your modal view */ }
    });
  } catch (error) {
    logger.error(error);
  }
});
```

```python
# Message shortcut: triggered from a message's context menu
@app.shortcut("my_message_shortcut")
def handle_message_shortcut(ack, shortcut, client, logger):
    # Acknowledge the shortcut request within 3 seconds
    ack()

    try:
        # The message the shortcut acted on is available in shortcut["message"]
        client.views_open(
            trigger_id=shortcut["trigger_id"],
            view={}  # your modal view
        )
    except Exception as e:
        logger.error(f"Error opening modal: {e}")
```

## Options / Props

| Item | Global | Message |
| --- | --- | --- |
| Where | Composer shortcuts button, search | Context menu of non-ephemeral messages |
| Context | No channel or message | Channel, message, `response_url` |
| Limit per app | 5 | 5 |

| Definition field | Guidance |
| --- | --- |
| Name | Start with a verb, sentence case |
| Short Description | What the shortcut does |
| Callback ID | Sent to the Request URL in the payload |

## Notes

- Needs the `commands` scope (reinstall if added later; Marketplace apps need re-approval) and a Request URL. Create under **Interactivity & Shortcuts**, then **Save Changes**.
- Acknowledge within 3000 ms, then confirm any action through a modal so nothing is posted or changed unexpectedly. For global shortcut messages use a modal with a [conversation select](./modals.md); `default_to_current_conversation` preselects the current one.
- Some guest users cannot see global shortcuts.
- Marketplace resubmission confirmation does not show global shortcut changes, though they are submitted.
- A shortcut started from a threaded message cannot currently post back into that thread, only the parent conversation.
- For paid-only features, explain to non-paying users (modal or ephemeral message) instead of failing silently.

## Related

- [Handling interactions](./user-interaction.md)
- [Modals](./modals.md)
- [Shortcut payloads](https://docs.slack.dev/reference/interaction-payloads/shortcuts-interaction-payload)
