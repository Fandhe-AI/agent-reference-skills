---
source: https://docs.slack.dev/reference/methods/slackLists.items.list
---

# slackLists.items.list

Retrieves multiple records from one List.

## Signature / Usage

```http
POST https://slack.com/api/slackLists.items.list
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api slackLists.items.list` |
| JavaScript (Bolt) | `app.client.slackLists.items.list` |
| Python (Bolt) | `app.client.slackLists_items_list` |
| Java (Bolt) | `app.client().slackListsItemsList` |

Example success response:

```json
{
  "ok": true,
  "items": [],
  "response_metadata": {
    "next_cursor": ""
  }
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | `lists:read` |
| User token scopes | `lists:read` |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 2: 20+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Authentication token. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `list_id` | string | yes | — | The List's ID. Example: `F12345678`. |
| `limit` | integer | no | `5000` | Most records to return, capped by the List row limit of 5000. Example: `100`. |
| `cursor` | string | no | — | Pagination cursor for the next page. Example: `bGlzdF9pZDoxMjIxNzk3NzMyNDgzO2lkOjEyNzAxMjMxNTEzOTQ7ZGF0ZV9jcmVhdGVkOjE3NTE1NTkyMTU=`. |
| `archived` | boolean | no | — | Selects archived items instead of normal ones. Example: `true`. |
| `include_list` | boolean | no | — | When `true`, also returns the parent `list` object (title, column schema, total row count). Default `false` keeps responses small. Example: `true`. |
| `view_id` | string | no | — | View ID from `list_metadata.views`: returns that view's items in its order, applying its filters, sorts and completed-items setting, without subtasks. Grouped views follow group order and may repeat an item `id` (once per group); pages count entries. Cursors are view-specific; not combinable with `archived`. Changes between pages can skip or repeat items. Example: `View0123ABCD`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `archive_not_supported` | Archiving isn't supported. |
| `invalid_cursor` | The `cursor` is invalid or has stopped being valid. |
| `list_not_found` | No such List was found. |
| `team_not_found` | The team could not be located. |
| `user_not_found` | The user cannot be located. |
| `view_archived_not_supported` | Do not combine `view_id` with `archived`. |
| `view_id_not_enabled` | This user cannot read a view by `view_id`. |
| `view_not_found` | The list does not contain that view. |

## Notes

- Lists require a paid Slack plan.
- Items use the item object format from the Lists guide.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [slackLists methods](./README.md)
- [Scopes](../../scopes/README.md)
