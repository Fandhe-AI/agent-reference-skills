---
source: https://docs.slack.dev/messaging/work-objects-implementation
---

# Work Object entity schema

Structure of `entity_payload`, the supported entity types, and field value types.

## Signature / Usage

```jsonc
{
  "entity_payload": {
    "attributes": {},
    "fields": {}, 
    "custom_fields": [], // optional
    "display_order": [] // optional
  }
}
```

```jsonc
{
  "custom_fields": [ 
    {
      "key": "ticket_type", // key that will be used to reference this property
      "label": "Ticket Type", // property label that will be displayed in the Work Object body
      "value": "Epic", // property value that will be shown in the Work Object body
      "type": "string" // Slack data type
    }
  ]
}
```

## Options / Props

| `entity_type` | Recommended `fields` |
| --- | --- |
| `slack#/entities/file` | `preview`, `created_by`, `date_created`, `date_updated`, `last_modified_by`, `file_size`, `mime_type`; top-level `slack_file` |
| `slack#/entities/task` | `description`, `created_by`, `date_created`, `date_updated`, `assignee`, `status`, `due_date`, `priority` |
| `slack#/entities/incident` | `status`, `severity`, `created_by`, `assigned_to`, `date_created`, `date_updated`, `description`, `service` |
| `slack#/entities/content_item` | `preview`, `description`, `created_by`, `date_created`, `date_updated`, `last_modified_by` |
| `slack#/entities/calendar_event` | `start`, `end`, `all_day`, `recurrence`, `description`, `location`, `remind_minutes_before`, `meeting_url`, `dial_in_number`, `attendees`, `meeting_notes`, `summary`, `attachments`, `status`, `related_upcoming_events`, `created_by`, `date_created`, `date_updated` |
| `slack#/entities/item` | No `fields`; everything goes in `custom_fields` |

| `attributes` | Description |
| --- | --- |
| `title.text` | Required |
| `display_id`, `display_type` | Friendly ID; type label (default `File` or `Task`) |
| `product_name`, `product_icon` | Header branding; defaults are app name and icon |
| `full_size_preview` | `is_supported`, `preview_url`, `mime_type`, optional `error` (`file_not_supported`, `file_size_exceeded`, `custom`) |
| `metadata_last_modified` | UNIX timestamp for refresh decisions |

| Field property | Applies to / meaning |
| --- | --- |
| `value` | Required (not for images) |
| `type` | Required in `custom_fields` and some entity fields |
| `key`, `label` | Required in `custom_fields` |
| `icon` | `string` only; not with `tag_color` |
| `link` | `string`, `date`, `timestamp` |
| `tag_color` | `string`: `red`, `yellow`, `green`, `gray`, `blue` |
| `format` | `string`: `markdown`; not with `icon` or `link` |
| `long` | `string`: wider cell |
| `item_type` | Required for `array` |
| `image_url`, `alt_text` | `slack#/types/image` |
| `slack_file` | Image or file; required for `slack#/types/file` |
| `user`, `metadata` | `slack#/types/user` |
| `boolean`, `entity_ref` | Matching types; `entity_ref` is not editable |

| `type` value | Content |
| --- | --- |
| `string`, `integer`, `boolean`, `array` | Primitives |
| `slack#/types/user` | `user_id` or `text`, never both; optional `url`, `email`, `icon`, `caption` |
| `slack#/types/channel_id` | Conversation ID |
| `slack#/types/timestamp`, `slack#/types/date` | UNIX time; `YYYY-MM-DD` |
| `slack#/types/link`, `slack#/types/email` | URL; address |
| `slack#/types/image`, `slack#/types/file` | Public `image_url` or `slack_file`; files need `slack_file` with `id` or `url`, not both |
| `slack#/types/entity_ref` | Link to another entity of the same app: `entity_url` (canonical, no query) and `external_ref`; optional `title`, `display_type`, `icon` |

Arrays accept `string`, `integer`, `slack#/types/channel_id`, `user`, `entity_ref`, `image`, `file`.

| Boolean schema | Properties |
| --- | --- |
| `checkbox` | `type`, `text` required; `description` |
| `text` | `type` (`text`), `true_text`, `false_text` marked required (labels default to `Yes` / `No`); optional `true_description`, `false_description` |

User `metadata` (attendees only, sibling of `user`): `role`, and `rsvp_status` of `accepted`, `declined`, `tentative`, `needs_action` (default).

## Notes

- Use recommended field names (e.g. `created_by`, not `creator`); validation passes but downstream features break.
- `display_order` orders `fields` and `custom_fields`; otherwise entity order, custom last.
- Full size preview supports images and PDFs only. Its public URL must return `access-control-allow-origin:https://app.slack.com`. An unfurl may send just `is_supported: true` to get time-limited URLs generated. Omit `preview` when providing flexpane details for the preview modal.
- A `slack_file` in image fields, `product_icon` or `custom_fields` automatically shares the file to the conversation; create it first with `files.remote.add` or upload. `image_url` creates no share.
- Remote file providers should use one value for `remote_file.external_id` and `external_ref.id`.
- Calendar `start`, `end`, `all_day` and `recurrence` are merged and localized by Slack; position the result with `start` in `display_order`. Put viewer-specific fields (`meeting_notes`, `summary`, `attachments`, `related_upcoming_events`, `remind_minutes_before`) only in flexpane responses.
- Source errors: some `user` samples omit the colon after `"email"`; the flexpane preview sample has an extra brace; `title` in entity references is typed `required`.

## Related

- [Implementing Work Objects](./work-objects-implementation.md)
- [Editing and actions](./work-objects-editing-actions.md)
- [Files](./files.md)
