---
source: https://docs.slack.dev/reference/methods/slackLists.create
---

# slackLists.create

Creates a new standalone List owned by the acting user.

## Signature / Usage

```http
POST https://slack.com/api/slackLists.create
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api slackLists.create` |
| JavaScript (Bolt) | `app.client.slackLists.create` |
| Python (Bolt) | `app.client.slackLists_create` |
| Java (Bolt) | `app.client().slackListsCreate` |

Example success response:

```json
{
  "ok": true,
  "list_id": "F1234ABCD"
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
| Rate limit | Tier 2: 20+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `name` | string | yes | — | The List's name. Example: `My List`. |
| `description_blocks` | array | no | — | Description of the List as rich text. Example: `[{"type":"rich_text","elements":[{"type":"rich_text_section","elements":[{"type":"text","text":"List to keep track of tasks!"}]}]}]`. |
| `schema` | array | no | — | Definition of the List's columns. Example: `[{ "key": "task_name", "name": "Task Name", "type": "text", "is_primary_column": true }, { "key": "due_date", "name": "Due Date", "type": "date" }, { "key": "status", "name": "Status", "type": "select", "options": { "choices": [ { "value": "not_started", "label": "Not Started", "color": "red" }, { "value": "in_progress", "label": "In Progress", "color": "yellow" }, { "value": "completed", "label": "Completed", "color": "green" } ] } }, { "key": "assignee", "name": "Assignee", "type": "user" }]`. |
| `copy_from_list_id` | string | no | — | ID of an existing List to copy. Example: `F1234567`. |
| `include_copied_list_records` | boolean | no | — | Whether records are carried over when copying a List. Example: `false`. |
| `todo_mode` | boolean | no | — | Whether the List tracks todo tasks. Example: `true`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `invalid_column_type` | This column type is not allowed. |
| `invalid_copy_and_schema_args` | `copy_from_list_id` and `schema` cannot be sent together. |
| `invalid_primary_column` | There must be exactly one primary column (none or several were found). |
| `invalid_schema` | The schema is not valid. |
| `invalid_view_metadata` | The List cannot be copied because one of its views has unreadable settings. |
| `list_not_found` | No such List was found. |
| `missing_arg_copy_from_list_id` | The `copy_from_list_id` argument is missing. |
| `over_column_maximum` | The List would exceed the allowed number of columns. |
| `over_list_file_maximum` | No more List files can be created. |
| `over_title_length_maximum` | The title is longer than allowed. |
| `permission_denied` | The user is not permitted to perform the action. |
| `team_not_found` | The team could not be located. |
| `user_not_found` | The user cannot be located. |

## Notes

- Lists require a paid Slack plan.
- With no optional parameters, the List has a single text column.
- `todo_mode` true adds three task columns: Completed (`todo_completed`, boolean), Assignee (`todo_assignee`, people) and Due date (`todo_due_date`, date).
- Define columns through `schema`; the column schema section of the Lists guide describes fields, options and types.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [slackLists methods](./README.md)
- [Scopes](../../scopes/README.md)
