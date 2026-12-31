---
source: https://docs.slack.dev/reference/methods/todos.list
---

# todos.list

Lists the authorizing user's to-dos, including saved messages and files, hand-made items and Salesforce tasks.

## Signature / Usage

```http
POST https://slack.com/api/todos.list
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api todos.list` |
| JavaScript (Bolt) | `app.client.todos.list` |
| Python (Bolt) | `app.client.todos_list` |
| Java (Bolt) | `app.client().todosList` |

Example success response:

```json
{
    "ok": true,
    "todos": [
        {
            "id": "bWVzc2FnZTpDMDEyMzQ1Njc4OToxNzUyODk5OTk5LjAwMDEwMDo",
            "title": "Review the gizmo launch doc",
            "status": "pending",
            "date_created": 1752900000,
            "date_due": 1753056000,
            "source_type": "message",
            "channel_id": "C0123456789",
            "message_ts": "1752899999.000100",
            "permalink": "https://example.slack.com/archives/C0123456789/p1752899999000100"
        },
        {
            "id": "bWFudWFsOlRkMDlBQkNERUY",
            "title": "Book travel for the offsite",
            "status": "pending",
            "date_created": 1752812400,
            "source_type": "manual"
        }
    ],
    "response_metadata": {
        "next_cursor": ""
    }
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | — |
| User token scopes | `todos:read` |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 3: 50+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `status` | string | no | `pending` | Status filter for the listed to-dos; default is `pending`. Values: `pending`, `completed`, `snoozed`, `all`. |
| `sort_by` | string | no | `date_due` | Sort key, `date_due` (default) or `date_created`. Values: `date_due`, `date_created`. |
| `sort_direction` | string | no | `asc` | Sort order, `asc` (default) or `desc`. Values: `asc`, `desc`. |
| `limit` | integer | no | `20` | Page size from 1 to 50; default 20. |
| `cursor` | string | no | — | Pagination cursor: the `next_cursor` value from the previous response. Example: `dXNlcjpVMDYxTkZUVDI=`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `feature_not_enabled` | `todos.list` is not available in this workspace. |
| `invalid_arguments` | Validation failed, such as a bad enum value or out-of-range `limit`. |
| `invalid_cursor` | The `cursor` is invalid or has stopped being valid. |

## Notes

- Requires a user token with `todos:read`; only that user's items come back, with `source_type` showing the kind. Message or file to-dos appear only while the user still has access to the source.
- Default view is `pending` items ordered by `date_due`, earliest first. `status` also accepts `completed`, `snoozed` or `all`; reorder with `sort_by` and `sort_direction`.
- Timestamps are Unix seconds. Inapplicable fields are omitted, so a manual to-do lacks `channel_id`, `message_ts` and `permalink`.
- Treat each `id` as opaque (not the usual Slack ID format, and possibly longer); pass it to `todos.update`.
- Cursor pagination: up to 50 per page via `limit`, then send `response_metadata.next_cursor` as `cursor`.
- A cursor is valid only with the same `status`, `sort_by` and `sort_direction` that produced it, else `invalid_cursor`.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [todos methods](./README.md)
- [Scopes](../../scopes/README.md)
