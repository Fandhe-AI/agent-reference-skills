---
source: https://docs.slack.dev/reference/methods/todos.update
---

# todos.update

Changes one of the authorizing user's to-dos: complete, reopen, snooze, reschedule or retitle.

## Signature / Usage

```http
POST https://slack.com/api/todos.update
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api todos.update` |
| JavaScript (Bolt) | `app.client.todos.update` |
| Python (Bolt) | `app.client.todos_update` |
| Java (Bolt) | `app.client().todosUpdate` |

Example success response:

```json
{
    "ok": true,
    "todo": {
        "id": "bWVzc2FnZTpDMDEyMzQ1Njc4OToxNzUyODk5OTk5LjAwMDEwMDo",
        "title": "Review the gizmo launch doc",
        "status": "completed",
        "date_created": 1752900000,
        "date_due": 1753056000,
        "date_completed": 1753060000,
        "source_type": "message",
        "channel_id": "C0123456789",
        "message_ts": "1752899999.000100",
        "permalink": "https://example.slack.com/archives/C0123456789/p1752899999000100"
    }
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | — |
| User token scopes | `todos:write` |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 3: 50+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `todo_id` | string | yes | — | ID of the to-do to change, taken from `id` in a `todos.list` entry. Minimum length 1. Example: `bWVzc2FnZTpDMDEyMzQ1Njc4OToxNzUyODk5OTk5LjAwMDEwMDo`. |
| `status` | string | no | — | New status; omit to keep it. `snoozed` requires `date_snoozed_until`, and `pending` reopens a completed item or wakes a snoozed one. Values: `pending`, `completed`, `snoozed`. |
| `title` | string | no | — | New plain-text title, 1 to 500 characters; omit to keep it. Only `manual` to-dos have their own title; passing it for a message or file to-do returns `title_not_editable`. |
| `date_due` | integer | no | — | New due time in Unix seconds, `0` to `4294967295`; omit to keep it. `0` clears it: the to-do stays listed without `date_due` (stored as equal to `date_created`). |
| `date_snoozed_until` | integer | no | — | Unix seconds when a snoozed to-do resurfaces (`1` to `4294967295`). Required with `status` `snoozed`; alone it re-snoozes a snoozed item. Ignored for `pending` or `completed`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `date_snoozed_until_required` | `status` `snoozed` needs `date_snoozed_until` to say when the to-do wakes. |
| `feature_not_enabled` | `todos.update` is not available in this workspace. |
| `invalid_arguments` | Validation failed: bad enum value, `title` over 500 characters, or a timestamp outside 0 to 4294967295 (use seconds, not milliseconds). |
| `invalid_todo_id` | `todo_id` is malformed; use an `id` obtained from `todos.list`. |
| `no_fields_to_update` | Supply at least one of `status`, `title`, `date_due`, or `date_snoozed_until`. |
| `salesforce_task_not_editable` | For a Salesforce task to-do (`source_type` `salesforce_task`), completing, reopening, redating or retitling is refused because these sync with the Task; only `date_snoozed_until`, `status` `snoozed`, and `status` `pending` on an uncompleted to-do are accepted, so change the rest in Slack To-dos or Salesforce. |
| `title_not_editable` | Only manual to-dos (`source_type` `manual`) accept a new `title`; for message or file to-dos, edit the message or rename the file. |
| `todo_not_found` | The authenticated user has no to-do with that `todo_id`; it may be deleted, or its source message or file may be hidden now. |

## Notes

- Requires a user token with `todos:write`. Send `todo_id` (from `todos.list` or `todos.create`) and at least one field to change; omitted fields are kept.
- `status` of `completed` finishes a to-do (there is no delete method); `pending` reopens or wakes it.
- Snooze with `status` `snoozed` plus `date_snoozed_until`; for an already snoozed item, `date_snoozed_until` alone moves the time.
- A new `date_due` reschedules and `0` removes the due date. Only `manual` to-dos can be retitled; message and file to-dos take the source's title. All times are Unix seconds, not milliseconds.
- `salesforce_task` to-dos write status and due date back to Salesforce, so this method can only snooze or wake them; use Slack or Salesforce for other edits.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [todos methods](./README.md)
- [Scopes](../../scopes/README.md)
