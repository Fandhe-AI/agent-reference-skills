---
source:
  - https://docs.slack.dev/tools/bolt-js/concepts/creating-modals
  - https://docs.slack.dev/tools/bolt-js/concepts/updating-pushing-views
---

# Opening, updating and pushing modals

Modals are view stacks managed with `views.open`, `views.update` and `views.push` through `client`.

## Signature / Usage

```javascript
// Listen for a slash command invocation
app.command('/ticket', async ({ ack, body, client, logger }) => {
  // Acknowledge the command request
  await ack();

  try {
    // Call views.open with the built-in client
    const result = await client.views.open({
      // Pass a valid trigger_id within 3 seconds of receiving it
      trigger_id: body.trigger_id,
      // View payload
      view: {
        type: 'modal',
        // View identifier
        callback_id: 'view_1',
        title: {
          type: 'plain_text',
          text: 'Modal title',
        },
        blocks: [
          {
            type: 'input',
            block_id: 'input_c',
            label: {
              type: 'plain_text',
              text: 'What are your hopes and dreams?',
            },
            element: {
              type: 'plain_text_input',
              action_id: 'dreamy_input',
              multiline: true,
            },
          },
        ],
        submit: {
          type: 'plain_text',
          text: 'Submit',
        },
      },
    });
    logger.info(result);
  } catch (error) {
    logger.error(error);
  }
});
```

Update from an element inside the modal (the official `views.open` view also has a section block with a `button_abc` button, left out above):

```javascript
app.action('button_abc', async ({ ack, body, client, logger }) => {
  // Acknowledge the button request
  await ack();

  try {
    if (body.type !== 'block_actions' || !body.view) {
      return;
    }
    // Call views.update with the built-in client
    const result = await client.views.update({
      // Pass the view_id
      view_id: body.view.id,
      // Pass the current hash to avoid race conditions
      hash: body.view.hash,
      // View payload with updated blocks
      view: {
        type: 'modal',
        // View identifier
        callback_id: 'view_1',
        title: {
          type: 'plain_text',
          text: 'Updated modal',
        },
        blocks: [
          {
            type: 'section',
            text: {
              type: 'plain_text',
              text: 'You updated the modal!',
            },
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

| Method | Needs | Effect |
| --- | --- | --- |
| `views.open` | `trigger_id`, `view` | Creates the root view |
| `views.update` | `view_id`, `view` (optional `hash`) | Replaces a view |
| `views.push` | `trigger_id`, `view` | Stacks a new view |

## Notes

- A `trigger_id` comes from a user action (slash command, button, select menu) and must be used within 3 seconds.
- After opening a modal, at most two more views can be pushed.

## Related

- [View submissions](./view-submissions.md)
- [Modals surface](https://docs.slack.dev/surfaces/modals)
