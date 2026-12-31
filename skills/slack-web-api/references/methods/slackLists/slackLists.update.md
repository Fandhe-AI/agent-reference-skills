---
source: https://docs.slack.dev/reference/methods/slackLists.update
---

# slackLists.update

Updates a List's name, description or TODO mode.

## Signature / Usage

```http
POST https://slack.com/api/slackLists.update
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api slackLists.update` |
| JavaScript (Bolt) | `app.client.slackLists.update` |
| Python (Bolt) | `app.client.slackLists_update` |
| Java (Bolt) | `app.client().slackListsUpdate` |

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
| Rate limit | Tier 2: 20+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Authentication token. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `id` | — | yes | — | ID of the List being updated. |
| `name` | string | no | — | New name for the List. Example: `My List`. |
| `description_blocks` | array | no | — | Description of the List as rich text. Example: `[{"type":"rich_text","elements":[{"type":"rich_text_section","elements":[{"type":"text","text":"My list description!"}]}]}]`. |
| `todo_mode` | boolean | no | — | Whether to put the List in todo mode. Example: `true`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `file_channel_rename_error` | Renaming the file channel from the file title failed. |
| `list_editor_upsert_error` | Upserting the List editor failed. |
| `list_edits_update_error` | Updating the List metadata failed. |
| `list_not_found` | No such List was found. |
| `missing_arguments` | Nothing was supplied to update on the List. |
| `over_title_length_maximum` | The title is longer than allowed. |
| `permission_denied` | The user is not permitted to perform the action. |
| `restricted_action` | An admin has barred the caller from editing lists; this is returned only for lists the caller can see. |
| `team_not_found` | The team could not be located. |
| `unexpected_description_blocks_arg` | The description blocks argument was not expected. |
| `user_not_found` | The user cannot be located. |

## Notes

- Lists require a paid Slack plan.
- Clients use TODO mode to hide task fields when `todo_mode` is false, and to unhide or create them when true.
- Task fields: Completed (`todo_completed`, boolean), Assignee (`todo_assignee`, people) and Due date (`todo_due_date`, date).
- A `—` in the Type column means the official page lists no type.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [slackLists methods](./README.md)
- [Scopes](../../scopes/README.md)
