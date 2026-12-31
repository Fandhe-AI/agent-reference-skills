---
source: https://docs.slack.dev/reference/methods/conversations.requestSharedInvite.deny
---

# conversations.requestSharedInvite.deny

Denies a request to invite an external user to a channel.

## Signature / Usage

```http
POST https://slack.com/api/conversations.requestSharedInvite.deny
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api conversations.requestSharedInvite.deny` |
| JavaScript (Bolt) | `app.client.conversations.requestSharedInvite.deny` |
| Python (Bolt) | `app.client.conversations_requestSharedInvite_deny` |
| Java (Bolt) | `app.client().conversationsRequestSharedInviteDeny` |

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
| `invite_id` | — | yes | — | ID of the requested shared channel invite being denied. |
| `message` | string | no | — | Optional explanation of why the request was denied. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `channel_not_found` | The channel where the request originated wasn't found. |
| `internal_error` | Something unexpectedly went wrong. |
| `invite_already_approved` | The invite has already been approved. |
| `invite_already_denied` | The invite has already been denied. |
| `invite_expired` | The invite has expired. |
| `invite_not_found` | No Slack Connect channel invite matches the given ID. |
| `message_too_long` | The denial message exceeds 560 characters. |
| `restricted_action` | A team preference blocks denial of the invite. |
| `team_not_found` | The team that made the invite request was not found. |
| `user_not_found` | The user who made the invite request was not found. |

## Notes

- The external user gets no invitation and is not added; the requester is notified of the denial.
- A `—` in the Type column means the official page lists no type.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [conversations methods](./README.md)
- [Scopes](../../scopes/README.md)
