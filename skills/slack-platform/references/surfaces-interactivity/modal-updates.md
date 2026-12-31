---
source: https://docs.slack.dev/surfaces/modals
---

# Updating, pushing and closing views

Change a modal's view stack with `response_action` (on `view_submission`) or the `views.update` / `views.push` methods (on `block_actions`).

## Signature / Usage

Validation errors, keyed by the input block's `block_id`:

```json
{
  "response_action": "errors",
  "errors": {
    "ticket-due-date": "You may not select a due date in the past"
  }
}
```

Close the whole stack:

```json
{
  "response_action": "clear"
}
```

Update through the API, passing the `hash` from the payload:

```js
// Update a view via API in response to a block_actions interaction
app.action('some-action-id', async ({ ack, body, client, logger }) => {
  // Acknowledge the action
  await ack();

  try {
    const result = await client.views.update({
      // Use the view_id and hash from the block_actions payload
      view_id: body.view.id,
      hash: body.view.hash,
      view: {
        type: 'modal',
        callback_id: 'view-helpdesk',
        title: {
          type: 'plain_text',
          text: 'Submit an issue'
        },
        submit: {
          type: 'plain_text',
          text: 'Submit'
        },
        blocks: [
          {
            type: 'input',
            block_id: 'ticket-title',
            label: {
              type: 'plain_text',
              text: 'Ticket title'
            },
            element: {
              type: 'plain_text_input',
              action_id: 'ticket-title-value'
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

With Bolt for Python, `ack(response_action="clear")` closes the modal:

```python
    # Acknowledge the view submission and close the modal.
    ack(response_action="clear")
```

## Options / Props

| Goal | On `view_submission` (3 seconds) | On `block_actions` (ack first) |
| --- | --- | --- |
| Update visible view | `response_action: "update"` with `view` | `views.update` with `view_id` |
| Add a view | `response_action: "push"` with `view` | `views.push` with `trigger_id` |
| Close current view | Empty HTTP 200 | Not possible |
| Close all views | `response_action: "clear"` | Not possible |
| Show errors | `response_action: "errors"` | Not possible |

## Notes

- A stack holds at most 3 views; only the top one is visible. `views.push` needs a `trigger_id` from a component in the open modal.
- Input values survive `views.update` when blocks and elements keep identical `block_id` and `action_id`.
- Passing an outdated `hash` to `views.update` makes the call fail, which protects against out-of-order updates.
- Apps cannot close views in any other way; users can with cancel or x.
- To update a view pushed via `response_action`, give it an `external_id` (the payload's `view.id` is the submitted view).
- `private_metadata` carries data between views; it is hidden from users and returned in `view_submission` and `block_actions`.
- The source's `views.push` HTTP sample contains a trailing comma, so it is not valid JSON.

## Related

- [Modals](./modals.md)
- [Modal and Home view fields](./views.md)
- [`views.update`](https://docs.slack.dev/reference/methods/views.update)
- [`views.push`](https://docs.slack.dev/reference/methods/views.push)
