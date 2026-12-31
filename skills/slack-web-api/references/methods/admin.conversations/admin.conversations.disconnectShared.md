---
source: https://docs.slack.dev/reference/methods/admin.conversations.disconnectShared
---

# admin.conversations.disconnectShared

Disconnects one or more workspaces from a connected channel.

## Signature / Usage

```http
POST https://slack.com/api/admin.conversations.disconnectShared
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.conversations.disconnectShared` |
| JavaScript (Bolt) | `app.client.admin.conversations.disconnectShared` |
| Python (Bolt) | `app.client.admin_conversations_disconnectShared` |
| Java (Bolt) | `app.client().adminConversationsDisconnectShared` |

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
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 2: 20+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `channel_id` | — | yes | — | Channel to disconnect from certain workspaces. Example: `C12345`. |
| `leaving_team_ids` | array | no | — | Team to disconnect from the shared channel; only a single team ID can be passed per call. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `cannot_kick_home_team` | The originating workspace can't be removed from the channel. |
| `cannot_kick_team` | Only a connected channel's originating workspace can remove other workspaces. |
| `channel_not_found` | `channel_id` had an invalid value; also returned for channels of another workspace that aren't shared with the token's one. |
| `channel_type_not_supported` | `channel_id` pointed to an MPDM, DM or the 'general' channel. |
| `default_org_wide_channel` | This method doesn't support default org-wide channels. |
| `external_channel_migrating` | This externally shared channel is currently under migration. |
| `feature_not_enabled` | The supplied token has no access to this method. |
| `leaving_team_not_in_channel` | The workspace to remove is not connected to this channel. |
| `leaving_team_required` | With more than two teams in the channel, `leaving_team_id` must be supplied. |
| `missing_scope` | The token does not have the scopes this method requires. |
| `no_teams_to_disconnect` | The channel is not shared, so no workspace can be disconnected. |
| `not_an_admin` | The token is not tied to an Org Admin or Owner. |
| `not_an_enterprise` | The endpoint can be called only on behalf of an Enterprise organization. |
| `not_supported` | `channel_id` pointed to a DM, MPDM or the 'general' channel. |
| `restricted_action` | A workspace preference blocks the authenticated user from disconnecting a channel. |
| `target_team_not_on_org` | `target_team` is outside the organization. |
| `team_not_found` | One or more `leaving_team_ids` values are invalid. |

## Notes

- The originating workspace (where the channel was first created) cannot be disconnected. For channels shared with other organizations, only the originating organization may call this.
- Afterwards an event goes to all users in the workspace, telling clients to complete the disconnection safely.
- Needs an `admin.*` scope via OAuth V2. An Enterprise admin or Owner must install the app on the whole org, not on a single workspace.
- The installing Org Admin or Owner needs the Channel Management role with access to Public and Private channels, otherwise installation fails with `not_allowed`.
- A `—` in the Type column means the official page lists no type.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.conversations methods](./README.md)
- [Scopes](../../scopes/README.md)
