---
source: https://docs.slack.dev/reference/methods/admin.conversations.create
---

# admin.conversations.create

Creates a public or private channel.

## Signature / Usage

```http
POST https://slack.com/api/admin.conversations.create
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.conversations.create` |
| JavaScript (Bolt) | `app.client.admin.conversations.create` |
| Python (Bolt) | `app.client.admin_conversations_create` |
| Java (Bolt) | `app.client().adminConversationsCreate` |

Example success response:

```json
{
  "ok": true,
  "channel_id": "C12345"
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
| `name` | string | yes | — | Name for the new public or private channel. Example: `mychannel`. |
| `is_private` | boolean | yes | — | Set to `true` to make the channel private rather than public. Example: `true`. |
| `description` | string | no | — | Description for the new channel. Example: `It's a good channel, Bront.`. |
| `org_wide` | boolean | no | `false` | Set to `true` for an org-wide channel. Otherwise `team_id` must be given. Example: `true`. |
| `team_id` | — | no | — | Workspace that will hold the channel; required unless `org_wide=true`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `could_not_create_channel` | Channel creation failed. |
| `feature_not_enabled` | The supplied token has no access to this method. |
| `invalid_name` | The `name` value is not valid. |
| `invalid_team` | The workspace given is not valid. |
| `name_taken` | That name cannot be used to create a channel. |
| `no_local_user_on_team` | The given workspace has no users. |
| `restricted_action` | A workspace preference blocks the authenticated user from creating channels. |
| `target_team_not_on_org` | `target_team` is outside the organization. |
| `team_id_or_org_required` | Pass `team_id`, or set `org_wide` to `true`. |
| `team_not_found` | The given `team_id` matches no workspace. |

## Notes

- Needs an `admin.*` scope via OAuth V2. An Enterprise admin or Owner must install the app on the whole org, not on a single workspace.
- The installing Org Admin or Owner needs the Channel Management role with access to Public and Private channels, otherwise installation fails with `not_allowed`.
- A `—` in the Type column means the official page lists no type.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.conversations methods](./README.md)
- [Scopes](../../scopes/README.md)
