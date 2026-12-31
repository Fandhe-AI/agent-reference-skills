---
source: https://docs.slack.dev/reference/methods/slackLists.items.create
---

# slackLists.items.create

Creates an item (record) in an existing List.

## Signature / Usage

```http
POST https://slack.com/api/slackLists.items.create
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api slackLists.items.create` |
| JavaScript (Bolt) | `app.client.slackLists.items.create` |
| Python (Bolt) | `app.client.slackLists_items_create` |
| Java (Bolt) | `app.client().slackListsItemsCreate` |

Example success response:

```json
{
  "ok": true,
  "item": {
    "id": "Rec018ALE9718",
    "list_id": "F1234567",
    "date_created": 1758744345,
    "created_by": "W0AB1CDE2",
    "updated_by": "W0AB1CDE2",
    "fields": [],
    "updated_timestamp": "1758744345"
  }
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | `lists:write` |
| User token scopes | `lists:write` |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 3: 50+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Authentication token. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `list_id` | — | yes | — | ID of the target List. |
| `duplicated_item_id` | — | no | — | ID of an existing record to duplicate. |
| `parent_item_id` | — | no | — | ID of the parent record when creating a subtask. |
| `initial_fields` | array | no | — | Initial field data for the item. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `channel_not_found` | The channel couldn't be located. |
| `duplicated_item_not_found` | The item to be duplicated wasn't found. |
| `file_not_found` | The attachment file was not found. |
| `invalid_args` | The supplied arguments are invalid. |
| `invalid_attachment` | The attachment supplied is invalid. |
| `invalid_column_id` | The List has no column with the given ID. |
| `invalid_date` | The supplied date is not valid. |
| `invalid_email` | The supplied email is not valid. |
| `invalid_input_type` | The field value's type differs from the column type. |
| `invalid_message` | The message given is not valid. |
| `invalid_option_id` | The option ID does not match the column definition. |
| `invalid_phone_number` | The phone number is not valid. |
| `invalid_reference` | Bad reference; one reference cell can hold a single record or message. |
| `invalid_text_block` | The rich text payload is not valid. |
| `invalid_timestamp` | The supplied timestamp is not valid. |
| `invalid_vote_value` | A vote column received an invalid value. |
| `list_not_found` | No such List was found. |
| `over_cell_fields_limit` | A single field was given too many values. |
| `over_row_maximum` | Creating more items would exceed the row maximum. |
| `permission_denied` | The user is not permitted; for instance, frontline members cannot create List items. |
| `restricted_action` | A team preference blocks the action. |
| `team_not_found` | The team could not be located. |
| `uneditable_column` | Initial values were given for a column that is not editable. |
| `user_not_found` | The user cannot be located. |

## Notes

- Lists require a paid Slack plan.
- `initial_fields` sets the field values; every field maps to a column and needs a valid `column_id`.
- Text columns take `rich_text` blocks even for plain text; a `text` property may come back in responses but is not accepted in requests.
- The response returns the new item in the item object format of the Lists guide.
- Subtasks are created with `parent_item_id`, and copies of items with `duplicated_item_id`.
- Errors can arise from a full List, a value type not matching the column, too many values in one field, a missing attachment file or an invalid vote value.
- A `—` in the Type column means the official page lists no type.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [slackLists methods](./README.md)
- [Scopes](../../scopes/README.md)
