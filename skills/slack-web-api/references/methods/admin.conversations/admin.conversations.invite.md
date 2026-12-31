---
source: https://docs.slack.dev/reference/methods/admin.conversations.invite
---

# admin.conversations.invite

Invites users to a public or private channel.

## Signature / Usage

```http
POST https://slack.com/api/admin.conversations.invite
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.conversations.invite` |
| JavaScript (Bolt) | `app.client.admin.conversations.invite` |
| Python (Bolt) | `app.client.admin_conversations_invite` |
| Java (Bolt) | `app.client().adminConversationsInvite` |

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
| `user_ids` | array | yes | — | IDs of the users to invite; between `1` and `1000` items. Example: `U1234,U2345,U3456`. |
| `channel_id` | — | yes | — | ID of the channel to invite the users to. Example: `C12345`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `channel_not_found` | `channel_id` had an invalid value; also returned for channels of another workspace that aren't shared with the token's one. |
| `channel_type_not_supported` | The supplied `channel_id` was a DM, an MPDM or 'general'. |
| `default_org_wide_channel` | Inviting users to the default org-wide channel isn't allowed. |
| `failed_for_some_users` | The method failed for part of the supplied users. |
| `feature_not_enabled` | The supplied token has no access to this method. |
| `restricted_action` | A workspace preference blocks the authenticated user from sending invites. |
| `target_team_not_on_org` | `target_team` is outside the organization. |
| `user_must_be_admin` | The token must belong to an Org Admin or Owner. |

## Notes

- Requires an org-wide install (not one workspace) by an Enterprise org admin or owner.
- The installer must hold the Channel Management role with both Public channels and Private channels granted, or gets `not_allowed` when installing.
- A `—` in the Type column means the official page lists no type.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.conversations methods](./README.md)
- [Scopes](../../scopes/README.md)
