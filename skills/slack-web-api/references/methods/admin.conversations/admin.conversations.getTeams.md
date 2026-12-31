---
source: https://docs.slack.dev/reference/methods/admin.conversations.getTeams
---

# admin.conversations.getTeams

Lists the workspaces within your Enterprise organization that a public or private channel is connected to.

## Signature / Usage

```http
POST https://slack.com/api/admin.conversations.getTeams
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.conversations.getTeams` |
| JavaScript (Bolt) | `app.client.admin.conversations.getTeams` |
| Python (Bolt) | `app.client.admin_conversations_getTeams` |
| Java (Bolt) | `app.client().adminConversationsGetTeams` |

Example success response:

```json
{
  "ok": true,
  "team_ids": [
    "T1234",
    "T5679"
  ]
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | — |
| User token scopes | `admin.conversations:read` |
| Plan | Enterprise plan only |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 3: 50+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `channel_id` | — | yes | — | ID of the channel whose connected workspaces in the organization you want. Example: `C12345`. |
| `cursor` | string | no | — | Pass the previous call's `next_cursor` to get the next page. Example: `5c3e53d5`. |
| `limit` | integer | no | `100` | Maximum items to return, from 1 to 1000 inclusive. Example: `100`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `channel_not_found` | The channel is missing or not connected to multiple workspaces. |
| `channel_type_not_supported` | `channel_id` referred to a DM, MPDM or the 'general' channel. |
| `could_not_get_teams` | The workspaces sharing the channel in this organization couldn't be fetched. |
| `default_org_wide_channel` | This method doesn't support default org-wide channels. |
| `external_channel_migrating` | Active migration of the channel is in progress. |
| `feature_not_enabled` | The supplied token has no access to this method. |
| `invalid_cursor` | The supplied cursor was not valid. |
| `invalid_limit` | An unacceptable `limit` was sent. |
| `not_supported` | The method does not support this channel type. |
| `restricted_action` | A workspace preference blocks the authenticated user from listing a channel's connected workspaces. |
| `target_team_not_on_org` | `target_team` is outside the organization. |
| `unsupported_team_type` | Only Enterprise organizations can call this endpoint. |

## Notes

- Workspaces belonging to other Enterprise organizations connected to the same channel are not listed.
- An Enterprise org admin or owner must install the app on the entire org rather than a single workspace.
- The installing admin needs the Channel Management role including Public and Private channel access, otherwise installation returns `not_allowed`.
- A `—` in the Type column means the official page lists no type.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.conversations methods](./README.md)
- [Scopes](../../scopes/README.md)
