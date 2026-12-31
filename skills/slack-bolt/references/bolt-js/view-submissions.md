---
source: https://docs.slack.dev/tools/bolt-js/concepts/view-submissions
---

# View submissions

`app.view()` handles `view_submission` and `view_closed` requests.

## Signature / Usage

Replace the modal from the acknowledgement:

```javascript
// Update the view on submission
app.view('modal-callback-id', async ({ ack, body }) => {
  await ack({
    response_action: 'update',
    view: buildNewModalView(body),
  });
});
```

Handle closing:

```javascript
// Handle a view_closed request
app.view({ callback_id: 'view_b', type: 'view_closed' }, async ({ ack, body, view, client }) => {
  // Acknowledge the view_closed request
  await ack();
  // react on close request
});
```

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| `callback_id` | `string` \| `RegExp` | View identifier |
| `type` | constraint | `view_submission` (default behaviour for a plain ID) or `view_closed` |
| `view.state.values` | object | Input values keyed by `block_id`, then `action_id` |

## Notes

- `view_closed` arrives only when the view has `notify_on_close: true`, and needs the constraint object with `type: 'view_closed'`.
- Return field errors with `response_action: 'errors'`.

## Related

- [Acknowledging requests](./acknowledge.md)
- [Modals](./modals.md)
