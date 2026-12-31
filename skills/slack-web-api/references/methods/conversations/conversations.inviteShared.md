---
source: https://docs.slack.dev/reference/methods/conversations.inviteShared
---

# conversations.inviteShared

Sends a Slack Connect channel invitation.

## Signature / Usage

```http
POST https://slack.com/api/conversations.inviteShared
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api conversations.inviteShared` |
| JavaScript (Bolt) | `app.client.conversations.inviteShared` |
| Python (Bolt) | `app.client.conversations_inviteShared` |
| Java (Bolt) | `app.client().conversationsInviteShared` |

Example success response:

```json
{
  "ok": true,
  "invite_id": "I02UKAJ6RJA",
  "is_legacy_shared_channel": false
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | `conversations.connect:write` |
| User token scopes | — |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 2: 20+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `channel` | string | yes | — | ID of your team's channel to be shared. |
| `emails` | array | no | — | Email address to receive the invite. Provide `emails` or `user_ids`; only one address or ID per call. |
| `user_ids` | array | no | — | User ID to receive the invite. Provide `user_ids` or `emails`; only one ID or address per call. |
| `external_limited` | boolean | no | — | Whether the invitee is an external limited member. Defaults to `true`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `already_in_channel` | The user is a channel member already. |
| `cannot_share_cross_workspace_channel` | Cross-workspace and org-wide channels can't be shared. |
| `cannot_share_mandatory_channel` | Sharing #general or mandatory channels isn't allowed. |
| `channel_archived` | Archived channels can't be shared. |
| `channel_not_found` | The provided channel couldn't be found. |
| `connection_limit_exceeded` | The channel has reached its external connection limit. |
| `connection_limit_exceeded_pending` | An invite is already pending for this channel. |
| `invalid_channel_type` | MPDMs and DMs cannot be shared. |
| `invalid_email` | One or more of the email addresses are invalid. |
| `invite_lookup_error` | Checking for existing invites failed. |
| `invite_not_found` | Inviting the users failed with an error. |
| `inviter_email_not_verified` | The inviter must verify their own account email before sending Slack Connect invites, which present that address as theirs. |
| `legacy_connection_limit_exceeded` | A legacy ESC channel cannot be shared with a third team. |
| `member_limit_exceeded` | The channel has reached its member limit. |
| `message_too_long` | The message is over 560 characters. |
| `no_external_invite_permission` | The user may not invite external users. |
| `not_allowed_for_grid_workspace` | Slack Connect is not enabled on this workspace. |
| `not_in_channel` | The app must be a member of the channel being invited to, but it is not. |
| `not_owner` | A request to share the channel can come only from its host organization. |
| `not_paid` | A paid team plan is required for this feature. |
| `not_supported` | The channel is not shareable. |
| `ratelimit` | The method's rate limit was reached; with the `emails` parameter it applies per user. |
| `recipients_not_specified` | Bots must specify the users to invite. |
| `restricted_action` | A team preference does not let this authorization send invites. |
| `too_many_emails` | The `emails` parameter has too many recipients. |
| `url_in_message` | The message includes a URL. |
| `user_not_found` | The user lookup failed. |

## Notes

- Invites users or bots in another workspace by shareable URL or email. The invitee must be known to your app (a channel is already shared between the two organizations). A non-Connect channel becomes a Slack Connect channel.
- With `user_ids` the recipient gets a Slack client notification to accept; with `emails` they get an email containing a join URL. Both accept arrays, but only one invitee per call.
- `external_limited=true` (the default) lets the recipient only send messages: no inviting members or bots, exporting history, or changing visibility, topic or name. The channel is private in the guest workspace.
- With `external_limited` set to `true`, some response fields are left out, including `conf_code` and `url`. Targeted invites (email or user ID) lack those two as well, even when the flag is `false`.
- Which invite types may be sent depends on the workspace setting for inviting people to channels; a disallowed type returns `restricted_action`.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [conversations methods](./README.md)
- [Scopes](../../scopes/README.md)
