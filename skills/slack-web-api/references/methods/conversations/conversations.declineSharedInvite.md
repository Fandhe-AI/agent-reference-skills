---
source: https://docs.slack.dev/reference/methods/conversations.declineSharedInvite
---

# conversations.declineSharedInvite

Declines (does not approve) an accepted Slack Connect channel invite.

## Signature / Usage

```http
GET https://slack.com/api/conversations.declineSharedInvite
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api conversations.declineSharedInvite` |
| JavaScript (Bolt) | `app.client.conversations.declineSharedInvite` |
| Python (Bolt) | `app.client.conversations_declineSharedInvite` |
| Java (Bolt) | `app.client().conversationsDeclineSharedInvite` |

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
| `invite_id` | — | yes | — | ID of the Slack Connect invite being declined. IDs of accepted invites awaiting approval arrive in the `shared_channel_invite_accepted` event. |
| `target_team` | — | no | — | Team or enterprise ID of the other party in the invitation being declined. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `approval_inactive` | The approval is inactive, possibly because it expired or was declined. |
| `approval_not_found` | No Slack Connect approval was found for the given invite. |
| `inactive_invite` | The invitation is inactive, possibly expired or revoked. |
| `invite_not_found` | No Slack Connect invite matches the given ID. |
| `missing_target_team` | This request requires `target_team`. |
| `not_paid` | This workspace is not eligible for Slack Connect. |
| `restricted_action` | A team preference blocks the authenticated user from declining Slack Connect invites. |

## Notes

- To approve instead, use `conversations.approveSharedInvite`.
- Subscribing to `shared_channel_invite_accepted` helps track accepted invites still awaiting approval.
- A `—` in the Type column means the official page lists no type.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [conversations methods](./README.md)
- [Scopes](../../scopes/README.md)
