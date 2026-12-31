---
source: https://docs.slack.dev/reference/methods/admin.conversations.ekm.listOriginalConnectedChannelInfo
---

# admin.conversations.ekm.listOriginalConnectedChannelInfo

Lists formerly connected, now disconnected channels with their original channel IDs, for EKM key revocation.

## Signature / Usage

```http
POST https://slack.com/api/admin.conversations.ekm.listOriginalConnectedChannelInfo
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.conversations.ekm.listOriginalConnectedChannelInfo` |
| JavaScript (Bolt) | `app.client.admin.conversations.ekm.listOriginalConnectedChannelInfo` |
| Python (Bolt) | `app.client.admin_conversations_ekm_listOriginalConnectedChannelInfo` |
| Java (Bolt) | `app.client().adminConversationsEkmListOriginalConnectedChannelInfo` |

Example success response:

```json
{
  "ok": true,
  "channels": [
    {
      "id": "string",
      "internal_team_ids": "array",
      "original_connected_host_id": "string",
      "original_connected_channel_id": "string"
    }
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
| `channel_ids` | string | no | — | Comma-separated channel list used to filter the results. |
| `team_ids` | string | no | — | Comma-separated list of workspaces that own the channels you want returned. |
| `limit` | integer | no | `100` | Maximum items to return, from 1 to 1000 inclusive. Example: `100`. |
| `cursor` | string | no | — | Pass the previous call's `next_cursor` here to get the next page. Example: `5c3e53d5`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `invalid_cursor` | The cursor is invalid. |
| `invalid_limit` | The `limit` value is not valid. |
| `not_an_admin` | You must be an Org owner or Admin to use this method. |
| `not_enabled` | Your team does not have this API endpoint enabled. |
| `restricted_action` | This API caller may not perform the operation. |
| `unsupported_arguments` | Some method arguments are unsupported. |

## Notes

- Only for Enterprise organizations that use Enterprise Key Management with Slack Connect channels.
- Returns the original connected channel IDs tied to EKM encryption keys. Use it to revoke keys on read-only (frozen) channels, which can arise when a channel shared with another org is disconnected.
- With `team_ids`, returns all frozen channels on those workspaces and their original IDs; with `channel_ids`, filters to the originals of the given frozen channels.
- Needs an `admin.*` scope via OAuth V2. An Enterprise admin or Owner must install the app on the whole org, not on a single workspace.
- The installing Org Admin or Owner needs the Channel Management role with access to Public and Private channels, otherwise installation fails with `not_allowed`.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.conversations methods](./README.md)
- [Scopes](../../scopes/README.md)
