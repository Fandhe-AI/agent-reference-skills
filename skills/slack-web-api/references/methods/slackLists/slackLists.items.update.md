---
source: https://docs.slack.dev/reference/methods/slackLists.items.update
---

# slackLists.items.update

Updates the cells of a List.

## Signature / Usage

```http
POST https://slack.com/api/slackLists.items.update
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api slackLists.items.update` |
| JavaScript (Bolt) | `app.client.slackLists.items.update` |
| Python (Bolt) | `app.client.slackLists_items_update` |
| Java (Bolt) | `app.client().slackListsItemsUpdate` |

Example success response:

```json
{
  "ok": true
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
| `list_id` | string | yes | — | ID of the List whose cells are added or updated. Example: `F0123ABC456`. |
| `cells` | array | yes | — | Cells to change, from 1 to 100. Example: `[{"row_id":"Rec014K005UQJ","column_id":"Col014K005UQJ","user":["U01284PCR98", "U0137181B5H"]}]`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `channel_not_found` | The channel couldn't be located. |
| `column_id_not_provided` | Supply `column_id` or `column_id_to_create`. |
| `column_not_found` | No such column was found. |
| `file_not_found` | The file ID is not valid for this List. |
| `invalid_attachment` | The attachment supplied is invalid. |
| `invalid_blocks` | The rich text payload is invalid. |
| `invalid_column_id` | The column ID is not valid for this List. |
| `invalid_date` | The supplied date is not valid. |
| `invalid_email` | The supplied email is not valid. |
| `invalid_input_type` | The value key or value type does not suit the column type. |
| `invalid_link` | The message archive link is not valid. |
| `invalid_message` | The message given is not valid. |
| `invalid_option_id` | The supplied option is not valid. |
| `invalid_phone_number` | The phone number is not valid. |
| `invalid_row_id` | The row ID is not valid for this List. |
| `invalid_text_block` | The rich text payload is not valid. |
| `invalid_vote_value` | The vote value supplied is not valid. |
| `list_not_found` | No such List was found. |
| `over_cell_fields_limit` | The number of cell fields exceeds the maximum. |
| `permission_denied` | The user is not permitted to perform the action. |
| `restricted_action` | An admin has barred the caller from editing lists; this is returned only for lists the caller can see. |
| `row_id_not_provided` | Either `row_id` or `row_id_to_create` is required. |
| `row_not_found` | No such row was found. |
| `team_not_found` | The team could not be located. |
| `uneditable_column` | This column cannot be updated. |
| `user_not_found` | The user cannot be located. |

## Notes

- Lists require a paid Slack plan.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [slackLists methods](./README.md)
- [Scopes](../../scopes/README.md)
