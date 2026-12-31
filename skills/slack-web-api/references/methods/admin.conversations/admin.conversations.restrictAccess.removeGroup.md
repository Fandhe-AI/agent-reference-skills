---
source: https://docs.slack.dev/reference/methods/admin.conversations.restrictAccess.removeGroup
---

# admin.conversations.restrictAccess.removeGroup

Removes a linked IDP group from a private channel.

## Signature / Usage

```http
GET https://slack.com/api/admin.conversations.restrictAccess.removeGroup
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.conversations.restrictAccess.removeGroup` |
| JavaScript (Bolt) | `app.client.admin.conversations.restrictAccess.removeGroup` |
| Python (Bolt) | `app.client.admin_conversations_restrictAccess_removeGroup` |
| Java (Bolt) | `app.client().adminConversationsRestrictAccessRemoveGroup` |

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
| Bot token scopes | — |
| User token scopes | `admin.conversations:write` |
| Plan | Enterprise plan only |
| Content types | `application/x-www-form-urlencoded` |
| Rate limit | Tier 1: 1+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `team_id` | — | yes | — | Workspace containing the channel. Required when the channel is tied to only one workspace; optional for channels shared across the organization. |
| `group_id` | — | yes | — | ID of the IDP group to take off the private channel's allowlist. |
| `channel_id` | — | yes | — | ID of the channel to unlink the group from. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `channel_not_found` | No channel was found for `channel_id`. |
| `failed_to_remove_group_users` | Users could not be removed from the channel of the group being removed. |
| `failed_to_unlink_channel` | Removing the link from the database failed; retry. |
| `feature_not_enabled` | The feature is not enabled. |
| `group_not_found` | No `group_id` match was found. |
| `invalid_auth` | Either the token is not from an enterprise or the supplied team ID is outside this enterprise. |
| `invalid_channel` | Linking the channel to an IdP group failed, i.e. it is public or externally shared. |
| `link_not_found` | The channel and the IDP group are not linked. |
| `not_an_admin` | The token is not an Org Admin's or Owner's. |
| `team_not_found` | No team can be found for `team_id`. |
| `unable_to_unlink_idp_group_and_channel` | Unlinking the IdP group from the channel is not possible. |

## Notes

- Members who belonged only to this group, and to no other IDP group linked to the channel, are also removed from the channel.
- A `—` in the Type column means the official page lists no type.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.conversations methods](./README.md)
- [Scopes](../../scopes/README.md)
