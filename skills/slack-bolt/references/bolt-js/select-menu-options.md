---
source: https://docs.slack.dev/tools/bolt-js/concepts/select-menu-options
---

# Select menu options

`app.options()` answers option-loading requests from external-data select menus.

## Signature / Usage

```javascript
// Example of responding to an external_select options request
app.options('external_action', async ({ options, ack }) => {
  // Get information specific to a team or channel
  const results = await db.get(options.team.id);

  if (results) {
    let options = [];
    // Collect information in options array to send in Slack ack response
    for (const result of results) {
      options.push({
        text: {
          type: 'plain_text',
          text: result.label,
        },
        value: result.value,
      });
    }

    await ack({
      options: options,
    });
  } else {
    await ack();
  }
});
```

## Notes

- Takes an `action_id` or a constraint object, like `action()`.
- Return the options by passing them to `ack()`.
- Legacy dialogs do not support Block Kit, so filter them by `callback_id` with a constraint object.

## Related

- [Actions](./actions.md)
- [External select element](https://docs.slack.dev/reference/block-kit/block-elements/select-menu-element#external_select)
