---
source: https://docs.slack.dev/reference/methods/admin.conversations.bulkMove
---

# admin.conversations.bulkMove

Moves multiple public or private channels at once.

## Signature / Usage

```http
POST https://slack.com/api/admin.conversations.bulkMove
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.conversations.bulkMove` |
| JavaScript (Bolt) | `app.client.admin.conversations.bulkMove` |
| Python (Bolt) | `app.client.admin_conversations_bulkMove` |
| Java (Bolt) | `app.client().adminConversationsBulkMove` |

Example success response:

```json
{
  "ok": true,
  "bulk_action_id": "Ab123456",
  "not_added": [
    {
      "channel_id": "C12346",
      "error": "invalid_channel"
    }
  ]
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | — |
| User token scopes | `admin.conversations:write` |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded` |
| Rate limit | Tier 2: 20+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `target_team_id` | string | yes | — | ID of the destination team. |
| `channel_ids` | array | yes | — | Array of 1 to 100 channel IDs. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `action_already_in_progress` | Another bulk action request is still running. |
| `internal_error` | Something unexpected happened; retry shortly. |
| `no_valid_channels` | Every channel passed in is invalid. |
| `restricted_action` | The user lacks permission for this action. |
| `target_team_not_found` | No team exists for the supplied target team ID. |
| `team_not_found` | The target team could not be found. |

## Notes

- Needs an `admin.*` scope via OAuth V2. An Enterprise admin or Owner must install the app on the whole org, not on a single workspace.
- The installing Org Admin or Owner needs the Channel Management role with access to Public and Private channels, otherwise installation fails with `not_allowed`.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.conversations methods](./README.md)
- [Scopes](../../scopes/README.md)
