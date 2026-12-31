---
source:
  - https://docs.slack.dev/tools/bolt-python/concepts/opening-modals
  - https://docs.slack.dev/tools/bolt-python/concepts/updating-pushing-views
  - https://docs.slack.dev/tools/bolt-python/concepts/view-submissions
  - https://docs.slack.dev/tools/bolt-python/tutorial/modals
  - https://docs.slack.dev/tools/bolt-python/tutorial/order-confirmation
---

# Modals and views

Open a modal with `views_open`, change it with `views_update` / `views_push`, and receive input with `app.view()`.

## Signature / Usage

```python
@app.shortcut("open_modal")
def open_modal(ack, body, client):
    ack()
    client.views_open(
        trigger_id=body["trigger_id"],
        view={
            "type": "modal",
            "callback_id": "view_1",
            "title": {"type": "plain_text", "text": "My App"},
            "submit": {"type": "plain_text", "text": "Submit"},
            "blocks": [
                {
                    "type": "input",
                    "block_id": "input_c",
                    "label": {"type": "plain_text", "text": "What are your hopes and dreams?"},
                    "element": {
                        "type": "plain_text_input",
                        "action_id": "dreamy_input",
                        "multiline": True
                    }
                }
            ]
        }
    )
```

Update an open view:

```python
@app.action("button_abc")
def update_modal(ack, body, client):
    ack()
    client.views_update(
        view_id=body["view"]["id"],
        hash=body["view"]["hash"],
        view={
            "type": "modal",
            "callback_id": "view_1",
            "title": {"type": "plain_text", "text": "Updated modal"},
            "blocks": [
                {
                    "type": "section",
                    "text": {"type": "plain_text", "text": "You updated the modal!"}
                },
            ]
        }
    )
```

Validate a submission:

Adapted (not in the official docs): the input's `value` is read from its state object, and a missing value fails validation.

```python
@app.view("view_1")
def handle_submission(ack, body, client, view, logger):
    hopes_and_dreams = view["state"]["values"]["input_c"]["dreamy_input"]["value"]
    errors = {}
    if hopes_and_dreams is None or len(hopes_and_dreams) <= 5:
        errors["input_c"] = "The value must be longer than 5 characters"
    if len(errors) > 0:
        ack(response_action="errors", errors=errors)
        return
    ack()
```

Carry data between steps with `private_metadata` and read selections from `state` (excerpt from a delivery-approval handler):

```python
def handle_approve_delivery_view(ack, client, view, logger: Logger):
    try:
        ack()

        delivery_id = view["private_metadata"]
        values = view["state"]["values"]
        notes = values["notes"]["notes_input"]["value"]
        channel = values["channel"]["channel_select"]["selected_channel"]

    except Exception as e:
        logger.error(f"Error in approve_delivery_view: {e}")
```

## Options / Props

| Item | Detail |
| --- | --- |
| `trigger_id` | From a slash command, button, shortcut or select menu; use within 3 seconds |
| `hash` | View state string passed to `views_update` against race conditions |
| `state.values` | Keyed by `block_id`, then `action_id` |
| `response_action` | `update` (with a new `view`) or `errors` in the `ack()` of a submission |
| `notify_on_close: True` | Required to receive `view_closed` |
| `app.view_closed(callback_id)` | Listener for dismissals; acknowledge with `ack()` |
| `app.view(callback_id)` | `str` or `re.Pattern` |

## Notes

- To receive the values of input blocks, handle `view_submission`.
- Corrected from the official docs: the validation example measures the state object `dreamy_input` instead of its `value` string, so the length check counts dictionary keys.
- After the root view, at most two more can be pushed.
- A slash-command modal needs the `commands` scope and interactivity enabled; the tutorial manifest also adds `chat:write` and Socket Mode.
- In the delivery tutorial, the button message is replaced with `chat_update` so it cannot be pressed twice.
- Source issues: the delivery tutorial imports from `.sample_view` while naming the file `sample_views.py`; its Salesforce query interpolates a string into SOQL (it keeps digits only). The `App.view()` docstring example uses block ID `block_c` where this guide uses `input_c`.

## Related

- [Actions, commands, shortcuts and options](./interactivity.md)
- [App Home](./app-home.md)
