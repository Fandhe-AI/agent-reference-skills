---
source: https://docs.slack.dev/surfaces/modals
---

# Modals

Focused dialogs that collect or show information, opened from a user interaction and holding a stack of up to 3 views.

## Signature / Usage

Open with a `trigger_id` (expires 3 seconds after delivery), then handle submission by `callback_id`:

```js
// Open a modal in response to a user interaction, such as a slash command
app.command('/open-modal', async ({ ack, body, client, logger }) => {
  // Acknowledge the command request
  await ack();

  try {
    const result = await client.views.open({
      // Pass a valid trigger_id within 3 seconds of receiving it
      trigger_id: body.trigger_id,
      view: {
        type: 'modal',
        callback_id: 'modal-identifier',
        title: {
          type: 'plain_text',
          text: 'Just a modal'
        },
        blocks: [
          {
            type: 'section',
            block_id: 'section-identifier',
            text: {
              type: 'mrkdwn',
              text: '*Welcome* to ~my~ Block Kit _modal_!'
            },
            accessory: {
              type: 'button',
              text: {
                type: 'plain_text',
                text: 'Just a button'
              },
              action_id: 'button-identifier'
            }
          }
        ]
      }
    });
    logger.info(result);
  } catch (error) {
    logger.error(error);
  }
});
```

Adapted (not in the official docs): the handler logs the `callback_id` instead of the values the user typed.

```js
// Handle the view submission when the user clicks the modal's submit button
app.view('modal-identifier', async ({ ack, body, view, client, logger }) => {
  // Acknowledge the view submission
  await ack();

  try {
    // The values entered by the user are available in view.state.values
    const values = view.state.values;
    logger.info(view.callback_id);
  } catch (error) {
    logger.error(error);
  }
});
```

To get a `response_url` on submission, put a `conversations_select` or `channels_select` with `response_url_enabled` in an input block:

```js
      {
        "block_id": "my_block_id",
        "type": "input",
        "optional": true,
        "label": {
          "type": "plain_text",
          "text": "Select a channel to post the result on",
        },
        "element": {
          "action_id": "my_action_id",
          "type": "conversations_select",
          "response_url_enabled": true,
        },
      },
```

The `view_submission` payload then carries `response_urls`.

## Options / Props

| Payload | When |
| --- | --- |
| `block_actions` | A component is used (not components inside `input` blocks) |
| `view_submission` | The view is submitted; `view.state.values` holds inputs |
| `view_closed` | Cancel or x clicked, only if `notify_on_close` is `true`; x on the modal reports the initial view's `id` with `is_cleared: true` |

## Notes

- Corrected from the official docs: the source handler logs all of `view.state.values`, which is whatever the user typed.
- Without an entry point (shortcut, slash command, component) an app cannot open a modal.
- Keep `view.id` from the `views.open` response for later updates. Give each block a unique `block_id` and each element a unique `action_id`.
- `submit` is required when the view has an input block. Prefill with `initial_value` / `initial_options`; `default_to_current_conversation` preselects the current conversation.
- Acknowledge every payload over HTTP within 3 seconds.
- Design: modals are for short tasks; paginate beyond about six inputs or blocks, show a loading state for slow data, state the outcome of submitting, handle cancellation gracefully, and never ask for passwords.
- Response URL publishing works only with menus in modal input blocks; tell the user a message will be posted.
- The source's `response_url_enabled` example is a fragment with trailing commas, not strict JSON.

## Related

- [Updating, pushing and closing views](./modal-updates.md)
- [Modal and Home view fields](./views.md)
- [Handling interactions](./user-interaction.md)
- [`views.open`](https://docs.slack.dev/reference/methods/views.open)
