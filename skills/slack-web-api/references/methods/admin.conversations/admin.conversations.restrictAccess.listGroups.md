---
source: https://docs.slack.dev/reference/methods/admin.conversations.restrictAccess.listGroups
---

# admin.conversations.restrictAccess.listGroups

Lists the IDP groups linked to a channel.

## Signature / Usage

```http
GET https://slack.com/api/admin.conversations.restrictAccess.listGroups
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.conversations.restrictAccess.listGroups` |
| JavaScript (Bolt) | `app.client.admin.conversations.restrictAccess.listGroups` |
| Python (Bolt) | `app.client.admin_conversations_restrictAccess_listGroups` |
| Java (Bolt) | `app.client().adminConversationsRestrictAccessListGroups` |

Example success response:

```json
{
  "ok": true,
  "group_ids": [
    "YOUR_GROUP_ID"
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
| Content types | `application/x-www-form-urlencoded` |
| Rate limit | Tier 2: 20+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `channel_id` | — | yes | — | ID of the channel whose linked groups to list. |
| `team_id` | — | no | — | Workspace containing the channel. Required when the channel is tied to only one workspace; optional for channels shared across the organization. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `channel_not_found` | `channel_id` wasn't found. |
| `feature_not_enabled` | The feature is not enabled. |
| `invalid_auth` | Either the token is not from an enterprise or the supplied team ID is outside this enterprise. |
| `invalid_channel` | The requested channel could not be linked to an IdP group, possibly because it is public or externally shared. |
| `not_an_admin` | This token is not held by an Org Admin or Owner. |
| `team_not_found` | `team_id` did not match any team. |

## Notes

- The listed groups are those allowed into the private channel; nobody outside them may access it.
- A `—` in the Type column means the official page lists no type.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.conversations methods](./README.md)
- [Scopes](../../scopes/README.md)
