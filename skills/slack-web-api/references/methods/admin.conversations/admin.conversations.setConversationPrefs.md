---
source: https://docs.slack.dev/reference/methods/admin.conversations.setConversationPrefs
---

# admin.conversations.setConversationPrefs

Sets posting permissions and related preferences for a public or private channel.

## Signature / Usage

```http
POST https://slack.com/api/admin.conversations.setConversationPrefs
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.conversations.setConversationPrefs` |
| JavaScript (Bolt) | `app.client.admin.conversations.setConversationPrefs` |
| Python (Bolt) | `app.client.admin_conversations_setConversationPrefs` |
| Java (Bolt) | `app.client().adminConversationsSetConversationPrefs` |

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
| Rate limit | Tier 3: 50+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `channel_id` | string | yes | — | ID of the channel whose preferences to set. Example: `C1234`. |
| `prefs` | string | yes | — | The channel's preferences as a stringified JSON value. Example: `{'who_can_post':'type:admin,user:U1234'}`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `channel_mention_sync_required` | When setting channel mention restriction prefs, pass both mention prefs with identical values. |
| `channel_not_found` | An invalid `channel` was passed. |
| `channel_type_not_supported` | `channel_id` pointed to #general. |
| `could_not_set_channel_pref` | The preference or permission couldn't be set. |
| `default_org_wide_channel` | Returned on attempts to modify a default org wide channel. |
| `feature_not_enabled` | Admin APIs are not enabled for this team. |
| `invalid_value` | The preference values are not valid. |
| `missing_scope` | The calling token lacks required scopes for the operation. |
| `not_an_admin` | An org admin token is required; this one is not associated with one. |
| `restricted_action` | A workspace preference blocks the authenticated user from archiving. |
| `target_team_not_on_org` | `target_team` is outside the organization. |

## Notes

- `prefs` is stringified JSON: whitespace removed and fields marked with single quotes, with no further encoding needed. The token's user must have permission to change conversation preferences (managed in the org's Channel Management settings).
- `who_can_post` and `can_thread` (thread replies) may be sent together and take `type:` values or `user:U1234,user:U5678` lists (up to 100 per channel, else possibly `could_not_set_channel_pref`). Type `user` is honored only alongside `admin` or `org_admin`.
- `org_admin` only works on Org-Wide channels (else possibly `invalid_value`). The initial empty state cannot be restored, but `ra` lets everyone post again.
- Slack Connect (set by the home workspace): `type:ra` = all home and away members and guests; `type:regular` = home members only; `type:admin` = home admins only; `type:org_admin` = home org admins only. User lists may include home and away IDs.
- `can_huddle` controls starting huddles. `enable_at_channel` and `enable_at_here` restrict channel, here and everyone mentions (allowed if never set); set both together with the same value.
- Org-wide install by an Enterprise org admin or owner is required; the installer needs the Channel Management role with Public and Private channel access, else `not_allowed`.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.conversations methods](./README.md)
- [Scopes](../../scopes/README.md)
