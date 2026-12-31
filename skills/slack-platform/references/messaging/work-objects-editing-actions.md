---
source: https://docs.slack.dev/messaging/work-objects-implementation
---

# Work Object editing and actions

Make fields editable in the flexpane and add buttons or an RSVP menu.

## Signature / Usage

```json
{
  "fields": {
    "meeting_url": {
      "value": "Zoom",
      "type": "string",
      "link": "https://example.zoom.us/j/123456789",
      "edit": {
        "enabled": true
      }
    }
  }
}
```

Server-side field errors returned from `view_submission` `ack`:

```json
{
  "response_action": "errors",
  "errors": {
    "due_date": "You cannot select a date in the past"
  }
}
```

Buttons (part of `entity_payload`):

```jsonc
{
  "actions": { 
    "primary_actions": [], // up to two actions here
    "overflow_actions": [] // up to five actions here
  }
}
```

## Options / Props

| `edit` property | Description |
| --- | --- |
| `enabled` | Turns editing on |
| `placeholder`, `hint` | `plain_text` objects; `emoji` only for `hint` |
| `optional` | May be blank |
| `select` | `current_value`, `current_values`, `static_options`, `fetch_options_dynamically` (default false) |
| `number` | `min_value`, `max_value` |
| `text` | `min_length`, `max_length` (0 to 3000) |
| `boolean` | `input_type`: `checkbox`, `radio`, `select` |

`static_options`: `value` (required, max 150), `text` (required, max 75), `description` (max 75).

`boolean.input_type` defaults to `select`, or `checkbox` when view mode is a checkbox.

| Block Kit input | Support |
| --- | --- |
| Checkboxes, date, datetime, time, email, number, URL | Supported; Checkboxes is a single box |
| Plain text | Max 3000 characters; larger values cannot be edited |
| Select, multi-select | Arrays map to multi-select; user and channel types become users / conversations selects |
| File, radio buttons, rich text | Not supported (use selects, or raw markdown text) |

| Button action | Required | Description |
| --- | --- | --- |
| `text` | Yes | Label |
| `action_id` | Yes | Max 255 |
| `value` | No | Max 2000 |
| `style` | No | `primary` or `danger` |
| `url` | No | Max 3000 |
| `accessibility_label` | No | Max 75 |

| Action menu | Required | Description |
| --- | --- | --- |
| `action_id` | Yes | Identifier |
| `options` | Yes | Up to three `text` / `value` pairs |
| `initial_option` | No | Selected option |

## Notes

- Save sends `view_submission` with `view.type` `entity_detail`; values are in `view.state.values`, keyed by field name. Reply with `entity.presentDetails` using the `trigger_id`.
- A string with `link` shows a second URL input: `block_id` `<field>.link`, `action_id` `<field>.link.input`. Select fields do not get it; the link stays unchanged.
- `fetch_options_dynamically` sends a [`block_suggestion`](https://docs.slack.dev/reference/block-kit/block-elements/select-menu-element) request (`block_id` is the field name, `action_id` `<field>.input`); respond with `options`.
- Validation levels: client-side from `edit`; field errors in `ack` within 3 seconds; form errors via `entity.presentDetails` with `error.status` `edit_error` and `custom_message`.
- Security: `entity_url` and `external_ref` are caller-supplied. Authorize the user against your own system before saving; marking a field editable is not authorization.
- Buttons: up to two primary and five overflow, on the card and/or flexpane, may differ. Clicks send `block_actions`; `container.type` is `message_attachment` (unfurl) or `entity_detail` (flexpane) with `entity_url`, `external_ref`, `app_unfurl_url`, `message_ts`, `thread_ts`, `channel_id`.
- Action menus: an entry in `primary_actions`, `Calendar Event` flexpane only (shown as RSVP); other types get an `entity_type_does_not_support_an_action_menu` warning. Slack does not persist the choice; send an updated `initial_option`.
- For button auth call `entity.presentDetails` with `user_auth_required=true` plus a valid `user_auth_url`; other errors do not open the flexpane (DM the user instead).
- Source inconsistency: the dynamic select sample payload `type` reads `block_suggestions`; the text says `block_suggestion`.

## Related

- [Implementing Work Objects](./work-objects-implementation.md)
- [Entity schema](./work-objects-schema.md)
- [Comments](./work-objects-comments.md)
