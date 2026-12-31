---
source:
  - https://docs.slack.dev/tools/bolt-python/concepts/custom-steps
  - https://docs.slack.dev/tools/bolt-python/concepts/custom-steps-dynamic-options
  - https://docs.slack.dev/tools/bolt-python/tutorial/custom-steps
  - https://docs.slack.dev/tools/bolt-python/tutorial/custom-steps-workflow-builder-new
  - https://docs.slack.dev/tools/bolt-python/tutorial/custom-steps-workflow-builder-existing
  - https://docs.slack.dev/tools/bolt-python/tutorial/custom-steps-for-jira
---

# Custom steps

`app.function(callback_id)` implements a Workflow Builder step declared in the manifest `functions`.

## Signature / Usage

```python
@app.function("sample_custom_step")
def sample_step_callback(inputs: dict, fail: Fail, complete: Complete):
    try:
        message = inputs["message"]
        complete(
            outputs={
                "message": f":wave: You submitted the following message: \n\n>{message}"
            }
        )
    except Exception as e:
        fail(f"Failed to handle a custom step request (error: {e})")
        raise e
```

Finish a step later, from a button inside it:

```python
@app.action("sample_click")
def handle_sample_click(ack, body, context, client, complete, fail):
    ack()
    try:
        client.chat_update(
            channel=context.channel_id,
            ts=body["message"]["ts"],
            text="Congrats! You clicked the button",
        )

        complete({"user_id": context.actor_user_id})
    except Exception as e:
        fail(f"Failed to handle a function request (error: {e})")
```

Manifest definition for a step with callback ID `sample_step`, separate from the listeners above (manifest v2 marks mandatory keys in `required`):

Adapted (not in the official docs): the trailing comma after `output_parameters` is removed.

```json
"functions": {
    "sample_step": {
        "title": "Sample step",
        "description": "Runs sample step",
        "input_parameters": {
          "properties": {
            "user_id": {
                "type": "slack#/types/user_id",
                "title": "User",
                "description": "Message recipient",
                "hint": "Select a user in the workspace",
                "name": "user_id"
            }
          },
          "required": [
            "user_id"
          ]
        },
        "output_parameters": {
          "properties": {
            "user_id": {
                "type": "slack#/types/user_id",
                "title": "User",
                "description": "User that received the message",
                "name": "user_id"
            }
          },
          "required": [
            "user_id"
          ]
        }
    }
}
```

Dynamic options step, handled synchronously (`auto_acknowledge=False`):

Adapted (not in the official docs): the indentation of `finally:` is fixed.

```py
@app.function("get-projects", auto_acknowledge=False)
def handle_get_projects(ack: Ack, complete: Complete):
    try:
        complete(
            outputs={
                "options": [
                    {
                        "text": {
                            "type": "plain_text",
                            "text": "Secret Squirrel Project",
                        },
                        "value": "p1",
                    },
                ]
            }
        )
    finally:
        ack()
```

Point an input at that step:

```json
"dynamic_options": {
    "function": "#/functions/get-projects",
    "inputs": {}
}
```

## Options / Props

| Listener argument | Behaviour |
| --- | --- |
| `inputs` | `dict` of the step's input values |
| `complete(outputs=...)` | Calls `functions.completeSuccess` |
| `fail(error)` | Calls `functions.completeError`; `error` is a `str` |

| Manifest item | Rule |
| --- | --- |
| `callback_id` (key in `functions`) | Up to 100 characters; must match the listener |
| `title` | Required, up to 255 characters |
| `settings.org_deploy_enabled` | `true`; required before adding custom steps |
| `settings.function_runtime` | `"remote"` when editing the manifest by hand (the settings UI adds it) |
| Event subscription | `function_executed` |

| Dynamic option input type | Rendered as | Output type of the options step |
| --- | --- | --- |
| `string` | single-select | `slack#/types/options_select` |
| `array` of `string` | multi-select | `slack#/types/options_select` |
| `object` | key-value fields | `slack#/types/options_field` |

## Notes

- Placeholders in `dynamic_options.inputs`: `{{input_parameters.<PARAMETER_NAME>}}`, `{{client.query}}`, `{{client.builder_context}}`.
- Needs a paid plan (a developer sandbox works). The existing-app tutorial requires Bolt 1.20.0 or later.
- Every step must end in `complete()` or `fail()`; if it waits for user interaction, call it from that handler, which gets the same `inputs`, `complete` and `fail`.
- Install at organization level (an Org Admin may be needed), otherwise steps do not show in Workflow Builder.
- Apps with custom steps cannot be publicly distributed or listed in the Marketplace.
- A dynamic options step must finish (complete or fail) before it acknowledges.
- Corrected from the official docs: the dynamic-options example has a mis-indented `finally:`, a Python syntax error.
- Corrected from the official docs: the official manifest sample has a trailing comma that strict JSON rejects.
- Source issue: one manifest snippet lacks a comma before `"selection_type": "key-value"`.
- The listener snippets omit their imports (`Ack`, `Complete`, `Fail`).

## Related

- [App class](./app-class.md)
- [Steps from apps (legacy)](./legacy-steps-from-apps.md)
