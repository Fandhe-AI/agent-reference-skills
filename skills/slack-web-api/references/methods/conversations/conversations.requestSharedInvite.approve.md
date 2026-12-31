---
source: https://docs.slack.dev/reference/methods/conversations.requestSharedInvite.approve
---

# conversations.requestSharedInvite.approve

Approves a pending request to bring an external user into a channel; Slack then sends the Slack Connect invite.

## Signature / Usage

```http
POST https://slack.com/api/conversations.requestSharedInvite.approve
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api conversations.requestSharedInvite.approve` |
| JavaScript (Bolt) | `app.client.conversations.requestSharedInvite.approve` |
| Python (Bolt) | `app.client.conversations_requestSharedInvite_approve` |
| Java (Bolt) | `app.client().conversationsRequestSharedInviteApprove` |

Example success response:

```json
{
  "ok": true,
  "invite_id": "I012345ABCD"
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | `conversations.connect:manage` |
| User token scopes | — |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 2: 20+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `invite_id` | — | yes | — | ID of the requested shared channel invite being approved. |
| `is_external_limited` | boolean | no | — | Whether the invited team gets post-only permission; overrides the value on the request. |
| `channel_id` | string | no | — | Channel to invite the external user to; overrides the channel on the request. |
| `message` | object | no | — | Object with the text sent with the invite; `text` and `is_override` are both required. `is_override` `true` replaces the original message, otherwise `text` is appended. The message cannot exceed 560 characters; when appending, `text` plus the requester's message must be under 560. Example: `{"text": "hello", "is_override": true}`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `cant_invite` | The user can't be invited into this channel. |
| `channel_not_found` | The channel wasn't found or is no longer visible to the user who requested the invite. |
| `feature_not_enabled` | Admin approval of Slack Connect invitations is not included in the team's plan. |
| `internal_error` | Something unexpectedly went wrong. |
| `invite_already_approved` | The invite has already been approved. |
| `invite_already_denied` | The invite has already been denied. |
| `invite_expired` | The invite has expired. |
| `invite_not_found` | No Slack Connect channel invite matches the given ID. |
| `message_too_long` | The approval message exceeds 560 characters. |
| `no_external_invite_permission` | A channel manager has restricted external invites for this channel. |
| `restricted_action` | A team preference blocks approval of the invite. |
| `team_not_found` | The team that requested the invite cannot be found. |
| `two_factor_setup_required` | Set up two-factor authentication on the calling user before using this method. |
| `user_not_found` | The user who requested the invite cannot be found. |

## Notes

- The external user receives an email invitation, or may be added directly if their workspace is already connected to the channel. A non-Connect channel becomes a Slack Connect channel.
- Requires administrator access to a workspace on an Enterprise plan.
- In the Admin Dashboard's Slack Connect Settings, enable applying automation rules before channel invitations are sent, and under Channels enable either sending post-only invitations or invitations with permission to post, invite and more.
- `channel_id` overrides the source channel; it must be visible to the requester.
- `is_external_limited` overrides the requested value; the requester must be permitted to send invites with that value.
- A `—` in the Type column means the official page lists no type.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [conversations methods](./README.md)
- [Scopes](../../scopes/README.md)
