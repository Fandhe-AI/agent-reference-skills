---
source: https://docs.slack.dev/tools/bolt-js/concepts/custom-steps-dynamic-options
---

# Custom step dynamic options

A step input can fetch its choices in Workflow Builder from another custom step named in `dynamic_options`.

## Signature / Usage

```js
"project": {
    "type": "string",
    "title": "Project",
    "description": "A project from the issue tracking system",
    "is_required": true,
    "dynamic_options": {
        "function": "#/functions/get-projects",
        "inputs": {}
    }
},
```

Handler that completes before acknowledging:

Adapted (not in the official docs): `complete()` is awaited and a failure is reported with `fail()` before the acknowledgement.

```js
app.function('get-projects', { autoAcknowledge: false }, async ({ ack, complete, fail, logger }) => {
  try {
    await complete({
      outputs: {
        options: [
          {
            text: {
              type: 'plain_text',
              text: 'Secret Squirrel Project',
            },
            value: 'p1',
          },
        ],
      },
    });
  } catch (error) {
    logger.error(error);
    await fail({ error: `Failed to handle a function request: ${error}` });
  } finally {
    await ack();
  }
});
```

## Options / Props

| UI in Workflow Builder | Input `type` | Provider output `options` type |
| --- | --- | --- |
| Single-select menu | `string` | `slack#/types/options_select` |
| Multi-select menu | `array` with `items.type: "string"` | `slack#/types/options_select` |
| Key-value fields | `object` | `slack#/types/options_field` |

| Placeholder in `inputs` values | Meaning |
| --- | --- |
| `{{input_parameters.<PARAMETER_NAME>}}` | Another input of the consuming step |
| `{{client.query}}` | Query value |
| `{{client.builder_context}}` | `user_context` of the person building the workflow |

## Notes

- The `function_executed` event for a provider step must be handled synchronously: finish with `complete` / `fail` first, acknowledge afterwards. Bolt handles these events asynchronously by default.
- `autoAcknowledge: false` gives manual control of `ack()`.
- Corrected from the official docs: the sample left `complete` un-awaited, so `ack()` could run first, against the ordering the same page requires for these events.
- A provider step may belong to another app.
- One source manifest snippet for fields omits a comma before `selection_type: "key-value"`.

## Related

- [Custom steps](./custom-steps.md)
- [`options_select` type](https://docs.slack.dev/reference/types/options_select-type)
