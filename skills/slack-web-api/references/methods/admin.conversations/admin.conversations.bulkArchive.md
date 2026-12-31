---
source: https://docs.slack.dev/reference/methods/admin.conversations.bulkArchive
---

# admin.conversations.bulkArchive

Archives multiple public or private channels at once.

## Signature / Usage

```http
POST https://slack.com/api/admin.conversations.bulkArchive
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.conversations.bulkArchive` |
| JavaScript (Bolt) | `app.client.admin.conversations.bulkArchive` |
| Python (Bolt) | `app.client.admin_conversations_bulkArchive` |
| Java (Bolt) | `app.client().adminConversationsBulkArchive` |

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
| `channel_ids` | array | yes | — | Array of 1 to 100 IDs of the channels to archive. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `action_already_in_progress` | Another bulk action request is still running. |
| `internal_error` | Something unexpected happened; retry shortly. |
| `invalid_enterprise` | The Enterprise does not exist. |
| `no_valid_channels` | Every channel passed in is invalid. |
| `not_an_admin` | Only org owners or Admins have access to this method. |
| `not_an_enterprise` | The workspace is neither an Enterprise organization nor an Enterprise+ workspace with Admin API access. |
| `restricted_action` | The user lacks permission for this action. |
| `team_not_found` | The supplied team ID does not exist. |
| `two_factor_setup_required` | Two-factor authentication must be configured. |

## Notes

- Channels failing validation can be left out while the call still succeeds, so inspect the response.
- Needs an `admin.*` scope via OAuth V2. An Enterprise admin or Owner must install the app on the whole org, not on a single workspace.
- The installing Org Admin or Owner needs the Channel Management role with access to Public and Private channels, otherwise installation fails with `not_allowed`.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.conversations methods](./README.md)
- [Scopes](../../scopes/README.md)
