---
source: https://docs.slack.dev/reference/methods/conversations.approveSharedInvite
---

# conversations.approveSharedInvite

Approves an accepted Slack Connect channel invitation.

## Signature / Usage

```http
POST https://slack.com/api/conversations.approveSharedInvite
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api conversations.approveSharedInvite` |
| JavaScript (Bolt) | `app.client.conversations.approveSharedInvite` |
| Python (Bolt) | `app.client.conversations_approveSharedInvite` |
| Java (Bolt) | `app.client().conversationsApproveSharedInvite` |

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
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 3: 50+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `invite_id` | — | yes | — | ID of the shared channel invite to approve. |
| `target_team` | — | no | — | Team or enterprise ID of the receiving party in the invitation. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `already_approved` | This team has already approved the invite. |
| `approval_inactive` | The approval tied to the invite ID isn't active. |
| `approval_not_found` | No approval linked to the given invite ID was found. |
| `channel_conversion_in_progress` | A channel conversion is underway. |
| `channel_not_found` | The invite's channel wasn't found. |
| `invalid_action` | The action no longer applies, such as approving an already approved invite. |
| `invalid_link` | The supplied link is invalid. |
| `invite_not_found` | The specified invite does not exist. |
| `missing_target_team` | `target_team` is required and must be provided by the inviting team. |
| `not_paid` | The approving team is on an unpaid plan and therefore ineligible. |
| `restricted_action` | A team preference blocks the authenticated user from creating private channels. |

## Notes

- Anyone may accept an invite, but many workspaces then require approval by an admin or a user with elevated permissions.
- Works for invitations sent from your workspaces or received by their users. The installing user must be able to approve Slack Connect channels.
- Subscribe to `shared_channel_invite_accepted` to track invites awaiting approval.
- A `—` in the Type column means the official page lists no type.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [conversations methods](./README.md)
- [Scopes](../../scopes/README.md)
