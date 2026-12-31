---
source: https://docs.slack.dev/reference/methods/conversations.externalInvitePermissions.set
---

# conversations.externalInvitePermissions.set

Switches a team's Slack Connect channel permission between 'can post only' and 'can post and invite'.

## Signature / Usage

```http
POST https://slack.com/api/conversations.externalInvitePermissions.set
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api conversations.externalInvitePermissions.set` |
| JavaScript (Bolt) | `app.client.conversations.externalInvitePermissions.set` |
| Python (Bolt) | `app.client.conversations_externalInvitePermissions_set` |
| Java (Bolt) | `app.client().conversationsExternalInvitePermissionsSet` |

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
| Bot token scopes | `conversations.connect:manage` |
| User token scopes | — |
| Plan | Enterprise plan only |
| Content types | `application/x-www-form-urlencoded` |
| Rate limit | Tier 2: 20+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `channel` | — | yes | — | ID of the channel whose external invite permissions are changed. Example: `C123456`. |
| `target_team` | — | yes | — | Encoded ID of the target team, which must be in the specified channel. Example: `T726G27TT`. |
| `action` | string | yes | — | The change to make: `upgrade` or `downgrade`. Values: `upgrade`, `downgrade`. Example: `upgrade`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `channel_not_found` | The channel can't be found. |
| `invalid_action` | No valid action was given; use `upgrade` or `downgrade`. |
| `invalid_target_team` | The given target team is not valid for this channel. |
| `not_supported` | The channel cannot be upgraded. |
| `restricted_action` | A team preference stops the user from doing this. |

## Notes

- Converts a team in a shared channel between external limited (external members can only post) and fully shared Slack Connect (they can post, invite and more).
- A `—` in the Type column means the official page lists no type.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [conversations methods](./README.md)
- [Scopes](../../scopes/README.md)
