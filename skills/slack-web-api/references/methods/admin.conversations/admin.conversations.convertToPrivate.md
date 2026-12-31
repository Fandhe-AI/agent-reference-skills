---
source: https://docs.slack.dev/reference/methods/admin.conversations.convertToPrivate
---

# admin.conversations.convertToPrivate

Turns a public channel into a private one.

## Signature / Usage

```http
POST https://slack.com/api/admin.conversations.convertToPrivate
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.conversations.convertToPrivate` |
| JavaScript (Bolt) | `app.client.admin.conversations.convertToPrivate` |
| Python (Bolt) | `app.client.admin_conversations_convertToPrivate` |
| Java (Bolt) | `app.client().adminConversationsConvertToPrivate` |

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
| `channel_id` | — | yes | — | Channel to make private. Example: `C12345`. |
| `name` | string | no | — | Name for the private channel being created; honored only when converting an MPIM. Example: `new_private_channel_name`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `channel_not_found` | `channel` had an invalid value; also returned for channels of another workspace that aren't shared with the token's one. |
| `channel_type_not_supported` | `channel` referred to a DM, MPDM, private channel or 'general'. |
| `conversion_already_started` | The channel is already converting or having members added; retry shortly. |
| `could_not_convert_channel` | Converting the channel to private failed. |
| `default_org_wide_channel` | The default org-wide channel can't become private. |
| `external_channel_migrating` | A migrating external channel cannot be made private. |
| `feature_not_enabled` | The token cannot access this method. |
| `method_not_supported_for_channel_type` | This kind of conversation is not supported by the method. |
| `name_taken` | That name cannot be used to create a private channel. |
| `restricted_action` | A workspace preference blocks the authenticated user from creating private channels. |
| `target_team_not_on_org` | `target_team` is outside the organization. |

## Notes

- Needs an `admin.*` scope via OAuth V2. An Enterprise admin or Owner must install the app on the whole org, not on a single workspace.
- The installing Org Admin or Owner needs the Channel Management role with access to Public and Private channels, otherwise installation fails with `not_allowed`.
- A `—` in the Type column means the official page lists no type.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.conversations methods](./README.md)
- [Scopes](../../scopes/README.md)
