---
source:
  - https://docs.slack.dev/tools/bolt-python/concepts/acknowledge
  - https://docs.slack.dev/tools/bolt-python/concepts/actions
  - https://docs.slack.dev/tools/bolt-python/concepts/commands
  - https://docs.slack.dev/tools/bolt-python/concepts/shortcuts
  - https://docs.slack.dev/tools/bolt-python/concepts/select-menu-options
---

# Actions, commands, shortcuts and options

Interactive requests are matched by `action()`, `command()`, `shortcut()` and `options()`, and must be acknowledged with `ack()`.

## Signature / Usage

```python
@app.action("approve_button")
def update_message(ack):
    ack()
    # Update the message to reflect the action
```

Constraint object on both IDs:

```python
@app.action({
    "block_id": "assign_ticket",
    "action_id": "select_user"
})
def update_message(ack, body, client):
    ack()
```

`respond()` posts through the `response_url`:

```python
@app.action("user_select")
def select_user(ack, action, respond):
    ack()
    respond(f"You selected <@{action['selected_user']}>")
```

Slash command:

```python
@app.command("/echo")
def repeat_text(ack, respond, command):
    ack()
    respond(f"{command['text']}")
```

Shortcut with a type constraint:

```python
@app.shortcut({"callback_id": "open_modal", "type": "message_action"})
def open_modal(ack, shortcut, client):
    ack()
```

Options for an `external_select`, filtered by what the user typed:

```python
@app.options("external_action")
def show_options(ack, payload):
    options = [
        {
            "text": {"type": "plain_text", "text": "Option 1"},
            "value": "1-1",
        },
    ]
    keyword = payload.get("value")
    if keyword is not None and len(keyword) > 0:
        options = [o for o in options if keyword in o["text"]["text"]]
    ack(options=options)
```

## Options / Props

| Method | Matches on | `ack()` payload |
| --- | --- | --- |
| `action()` | `action_id` (`str` / `re.Pattern`) or constraints with `block_id`, `action_id` | none |
| `command()` | command name (`str`) | optional message |
| `shortcut()` | `callback_id` (`str` / `re.Pattern`) or constraints with `callback_id`, `type` | none |
| `options()` | `action_id` or constraints | `options` or `option_groups` |

| `respond()` property | Meaning |
| --- | --- |
| `response_type` | `"in_channel"` or `"ephemeral"` |
| `replace_original` / `delete_original` | Replace or remove the source message |
| `unfurl_links` / `unfurl_media` | Link and media previews |

## Notes

- Slack reports a timeout if no acknowledgement arrives within 3 seconds, so call `ack()` before slow work. FaaS runtimes differ; see [Lazy listeners](./lazy-listeners.md).
- `shortcut()` covers both global and message shortcuts. Global ones carry no channel ID (ask with a `conversations_select` in a modal); message shortcuts do.
- Shortcuts, commands and interactions provide a `trigger_id` for opening modals.
- Commands and shortcuts use the Request URL ending in `/slack/events`; `external_select` needs an options load URL with the same suffix.
- Legacy dialogs are filtered by `callback_id` through a constraints object.

## Related

- [Modals and views](./modals.md)
- [Listener arguments](./listener-arguments.md)
- [Events and messages](./events-and-messages.md)
