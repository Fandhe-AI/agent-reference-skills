---
source: https://docs.slack.dev/reference/methods/agents.conversations.listViews
---

# agents.conversations.listViews

Lists the views attached to a code channel.

## Signature / Usage

```http
POST https://slack.com/api/agents.conversations.listViews
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api agents.conversations.listViews` |
| JavaScript (Bolt) | `app.client.agents.conversations.listViews` |
| Python (Bolt) | `app.client.agents_conversations_listViews` |
| Java (Bolt) | `app.client().agentsConversationsListViews` |

Example success response:

```json
{
  "ok": true,
  "views": [
    {
      "view_id": "Ct0123456789",
      "view_key": "reports/coverage.html",
      "file_id": "F0123456789",
      "label": "Coverage",
      "content_version": 3,
      "date_added": 1794500000
    }
  ],
  "session_views": [
    {
      "view_id": "Ct0123456789",
      "type": "html",
      "view_key": "reports/coverage.html",
      "name": "Coverage",
      "file_id": "F0123456789",
      "owner_bot_user_id": "U0123456789",
      "content_version": 3,
      "date_added": 1794500000
    },
    {
      "view_id": "code",
      "type": "diff",
      "file_id": "F0123456790",
      "content_version": 2,
      "date_added": 1794500100
    },
    {
      "view_id": "Ct0123456791",
      "type": "diff",
      "view_key": "diffs/retry-fix",
      "name": "Retry fix",
      "file_id": "F0123456791",
      "owner_bot_user_id": "U0123456789",
      "content_version": 1,
      "date_added": 1794500150
    },
    {
      "view_id": "Ct0123456792",
      "type": "list",
      "name": "Launch checklist",
      "file_id": "F0123456792",
      "owner_bot_user_id": "U0123456789",
      "content_version": 1,
      "date_added": 1794500180
    },
    {
      "view_id": "Ct0123456790",
      "type": "pull_request",
      "view_key": "borant/billing#42",
      "name": "Migrate billing cron",
      "pr_url": "https://github.com/borant/billing/pull/42",
      "owner_bot_user_id": "U0123456789",
      "content_version": 1,
      "date_added": 1794500200
    }
  ]
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | `code_channels:manage` |
| User token scopes | — |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Special rate limits apply. |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Auth token with the `code_channels:manage` scope; it has to be a granular bot token. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `channel_id` | string | yes | — | Code channel whose views are listed. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `channel_not_found` | The specified value isn't a valid channel. |
| `not_agent_channel` | The channel given is not a code channel. |
| `not_authorized` | The caller is neither an authorized agent bot nor a member of the channel. |

## Notes

- Useful for restoring view state after a restart. No pagination: a channel holds at most 10 `pull_request` views and 10 of other types.
- Read `session_views` (all types in creation order, the list `setView` limits count). Legacy `views` holds only `html` views, with `label` in place of `name`.
- Entries have `view_id`, `type`, `content_version`, `date_added`; when applicable also `view_key`, `name`, `file_id`, `pr_url` (`pull_request` only, a github.com URL) and `owner_bot_user_id`.
- `view_key` is absent on the Code tab diff, `canvas` and `list` views. `file_id` is the backing file (the canvas or list itself for those types) and is absent for `pull_request`.
- `owner_bot_user_id` is the only bot able to update or remove the view, though any channel agent bot may remove `canvas` or `list`. It is absent if any channel agent bot can update the view, e.g. the Code tab diff.
- A `diff` without `view_key` is the Code tab diff, with `view_id` `code`; a keyed `diff` has its own tab, whose ID is its `view_id`.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [agents methods](./README.md)
- [Scopes](../../scopes/README.md)
