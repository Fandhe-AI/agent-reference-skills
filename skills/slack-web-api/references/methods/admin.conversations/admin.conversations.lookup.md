---
source: https://docs.slack.dev/reference/methods/admin.conversations.lookup
---

# admin.conversations.lookup

Returns the channels of the given teams that match the supplied filters.

## Signature / Usage

```http
POST https://slack.com/api/admin.conversations.lookup
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.conversations.lookup` |
| JavaScript (Bolt) | `app.client.admin.conversations.lookup` |
| Python (Bolt) | `app.client.admin_conversations_lookup` |
| Java (Bolt) | `app.client().adminConversationsLookup` |

Example success response:

```json
	{
		"ok": true,
		"channels": ["encoded_id_1", "encoded_id_2"]
	}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | — |
| User token scopes | `admin.conversations:read` |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded` |
| Rate limit | Tier 2: 20+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `team_ids` | array | yes | — | Array of team IDs used as a filter. |
| `last_message_activity_before` | integer | yes | — | Keeps only public channels whose latest message was sent before the given value. |
| `max_member_count` | integer | no | `1` | Keeps only public channels having at most this many members. |
| `cursor` | string | no | `*` | For the next page, pass the `next_cursor` value from the previous call. |
| `limit` | integer | no | `1000` | Maximum number of results to return, from 1 to 1000. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `feature_not_enabled` | The feature is not enabled. |
| `internal_error` | Something unexpected happened; retry shortly. |
| `invalid_cursor` | The `cursor` is invalid or has stopped being valid. |
| `no_valid_teams` | `team_ids` contains no valid team. |
| `not_an_admin` | Only org owners or Admins have access to this method. |
| `not_an_enterprise` | The workspace is neither an Enterprise organization nor an Enterprise+ workspace with Admin API access. |
| `restricted_action` | The caller is not an admin or owner of the workspace or org. |
| `two_factor_setup_required` | Two-factor authentication must be configured. |

## Notes

- The example response is adjusted: single quotes in the official sample were replaced with double quotes.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.conversations methods](./README.md)
- [Scopes](../../scopes/README.md)
