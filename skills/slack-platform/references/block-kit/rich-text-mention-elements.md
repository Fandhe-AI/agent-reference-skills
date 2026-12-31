---
source:
  - https://docs.slack.dev/reference/block-kit/block-elements/user-element
  - https://docs.slack.dev/reference/block-kit/block-elements/usergroup-element
  - https://docs.slack.dev/reference/block-kit/block-elements/channel-element
  - https://docs.slack.dev/reference/block-kit/block-elements/team-element
  - https://docs.slack.dev/reference/block-kit/block-elements/broadcast-element
  - https://docs.slack.dev/reference/block-kit/block-elements/canvas-user-mention-element
  - https://docs.slack.dev/reference/block-kit/block-elements/message-mention-element
  - https://docs.slack.dev/reference/block-kit/block-elements/attachment-mention-element
  - https://docs.slack.dev/reference/block-kit/block-elements/work-object-mention-element
  - https://docs.slack.dev/reference/block-kit/block-elements/workflow-mention-element
---

# Rich text mention elements

Inline elements that mention or point to users, groups, channels, teams, messages, attachments, Work Objects and workflows.

## Signature / Usage

### user

```json
{
    "type": "user",
    "user_id": "U123ABC456"
}
```

### usergroup

```json
{
    "type": "usergroup",
    "usergroup_id": "G123ABC456"
}
```

### channel

```json
{
    "type": "channel",
    "channel_id": "C123ABC456"
}
```

### team

```json
{
    "type": "team",
    "team_id": "T123ABC456"
}
```

### broadcast

```json
{
    "type": "broadcast",
    "range": "here"
}
```

### canvas_user_mention

```json
{
    "type": "canvas_user_mention",
    "user_id": "U123ABC456"
}
```

### message_mention

```json
{
    "type": "message_mention",
    "channel_id": "C123ABC456",
    "message_ts": "1720710212.123456"
}
```

### attachment_mention

```json
{
    "type": "attachment_mention",
    "url": "https://example.com/tickets/1234",
    "text": "Borant ticket 1234",
    "app_id": "A0123456789",
    "entity_id": "E0123456789",
    "product_name": "Borant Tickets"
}
```

### work_object_mention

```json
{
    "type": "work_object_mention",
    "entity_id": "E123ABC456",
    "app_id": "A123ABC456",
    "text": "Work object",
    "url": "https://example.com/work-object"
}
```

### workflow_mention

```json
{
    "type": "workflow_mention",
    "workflow_id": "Wf123ABC456",
    "function_trigger_id": "Ft123ABC456",
    "text": "Run workflow"
}
```

## Options / Props

### Compatibility

| Source page | Available in surfaces | Works with blocks |
| --- | --- | --- |
| `user-element` | Modals, Messages, Home tabs | Rich text |
| `usergroup-element` | Modals, Messages, Home tabs | Rich text |
| `channel-element` | Modals, Messages, Home tabs | Rich text |
| `team-element` | Modals, Messages, Home tabs | Rich text |
| `broadcast-element` | Modals, Messages, Home tabs | Rich text |
| `canvas-user-mention-element` | Modals, Messages, Home tabs | Rich text |
| `message-mention-element` | Modals, Messages, Home tabs | Rich text |
| `attachment-mention-element` | Modals, Messages, Home tabs | Rich text |
| `work-object-mention-element` | Modals, Messages, Home tabs | Rich text |
| `workflow-mention-element` | Modals, Messages, Home tabs | Rich text |

### user

| Field | Type | Required | Description |
| --- | --- | --- | --- |
| `type` | string | Required | Always `user`. |
| `user_id` | string | Required | User to mention. |
| `from_llm` | boolean | Optional | Produced by an LLM. |
| `style` | object | Optional | See [Style object](#style-object). |

### usergroup

| Field | Type | Required | Description |
| --- | --- | --- | --- |
| `type` | string | Required | Always `usergroup`. |
| `usergroup_id` | string | Required | User group to mention. |
| `style` | object | Optional | See [Style object](#style-object). |

### channel

| Field | Type | Required | Description |
| --- | --- | --- | --- |
| `type` | string | Required | Always `channel`. |
| `channel_id` | string | Required | Channel to mention. |
| `tab_id` | string | Optional | Opens a specific tab of the channel. |
| `from_llm` | boolean | Optional | Produced by an LLM. |
| `style` | object | Optional | See [Style object](#style-object). |

### team

| Field | Type | Required | Description |
| --- | --- | --- | --- |
| `type` | string | Required | Always `team`. |
| `team_id` | string | Required | Workspace or team ID. |
| `style` | object | Optional | See [Style object](#style-object). |

### broadcast

| Field | Type | Required | Description |
| --- | --- | --- | --- |
| `type` | string | Required | Always `broadcast`. |
| `range` | string | Required | `here` (active channel members), `channel` (all channel members), `everyone` (everyone in **#general**). |
| `style` | object | Optional | See [Style object](#style-object). |

### canvas_user_mention

| Field | Type | Required | Description |
| --- | --- | --- | --- |
| `type` | string | Required | Always `canvas_user_mention`. |
| `user_id` | string | Required | User mentioned in canvas content. |
| `thread_id` | string | Optional | Thread ID. |
| `style` | object | Optional | See [Style object](#style-object). |

### message_mention

| Field | Type | Required | Description |
| --- | --- | --- | --- |
| `type` | string | Required | Always `message_mention`. |
| `channel_id` | string | Required | Channel holding the message. |
| `message_ts` | string | Required | Timestamp of the linked message. |
| `author_id` | string | Optional | Message author's user ID. |
| `thread_ts` | string | Optional | Parent timestamp, for thread replies. |
| `text` | string | Optional | Text representing the message. |
| `url` | string | Optional | Message URL. |
| `style` | object | Optional | See [Style object](#style-object). |

### attachment_mention

| Field | Type | Required | Description |
| --- | --- | --- | --- |
| `type` | string | Required | Always `attachment_mention`. |
| `url` | string | Required | Attachment or entity URL. |
| `text` | string | Optional | Fallback when the attachment is not found. |
| `app_id` | string | Optional | Unfurling app; its profile is used for rendering. |
| `entity_id` | string | Optional | Entity ID for a Work Object. |
| `icon_url` | string | Optional | Icon override, typically a product icon. |
| `channel_id` | string | Optional | Encoded channel ID of the attachment. |
| `ts` | string | Optional | Encoded message timestamp of the attachment. |
| `full_size_preview_enabled` | boolean | Optional | Work Object supports full size preview. |
| `icon_name` | string | Optional | E.g. `sf-account`, `sf-record`, `sf-list` (Salesforce). |
| `reference_object_type` | string | Optional | E.g. `list_view`, `record` (Salesforce). |
| `product_name` | string | Optional | E.g. Google Docs; decides click behavior if the attachment is unavailable. |
| `style` | object | Optional | See [Style object](#style-object). |

### work_object_mention

| Field | Type | Required | Description |
| --- | --- | --- | --- |
| `type` | string | Required | Always `work_object_mention`. |
| `entity_id` | string | Required | Entity ID. |
| `app_id` | string | Required | Associated app ID. |
| `text` | string | Required | Displayed text. |
| `url` | string | Required | Work Object URL. |
| `icon_url` | string | Optional | Product icon URL. |
| `full_size_preview_enabled` | boolean | Optional | Supports full size preview. |
| `product_name` | string | Optional | Selects the click behavior for that product. |
| `style` | object | Optional | See [Style object](#style-object). |

### workflow_mention

| Field | Type | Required | Description |
| --- | --- | --- | --- |
| `type` | string | Required | Always `workflow_mention`. |
| `workflow_id` | string | Required | Workflow to link. |
| `function_trigger_id` | string | Required | Function trigger of the workflow. |
| `text` | string | Required | Link text. |
| `url` | string | Optional | Workflow URL. |
| `channel_id` | string | Optional | Encoded channel ID of the mention. |
| `ts` | string | Optional | Encoded message timestamp of the mention. |
| `style` | object | Optional | See [Style object](#style-object). |

### Style object

| Property | Type | Effect |
| --- | --- | --- |
| `bold` | boolean | Bold. |
| `italic` | boolean | Italics. |
| `strike` | boolean | Strikethrough. |
| `highlight` | boolean | Highlight. |
| `client_highlight` | boolean | Slack client highlight style. |
| `underline` | boolean | Underline. |
| `unlink` | boolean | Plain text rather than a link. |

## Notes

- Place these in a `rich_text_section` or `rich_text_quote`; in a list, inside an item's section.
- `user`, `usergroup` and `broadcast` mentions notify people (`usergroup` reaches every member; `broadcast` everyone in its `range`, so use it sparingly).
- Style properties default to `false` on the pages that document the object in detail (`user`, `usergroup`, `channel`, `team`, `broadcast`).
- The source `message_mention` example has a `url` with channel `C0123456789` while `channel_id` is `C123ABC456`.

## Related

- [Inline elements](./rich-text-inline-elements.md)
- [Rich text section element](./rich-text-section-element.md)
- [Work Objects overview](https://docs.slack.dev/messaging/work-objects-overview)
- [Usergroup object](https://docs.slack.dev/reference/objects/usergroup-object)
