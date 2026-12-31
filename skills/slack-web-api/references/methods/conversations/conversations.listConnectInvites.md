---
source: https://docs.slack.dev/reference/methods/conversations.listConnectInvites
---

# conversations.listConnectInvites

Lists sent or received shared channel invites not yet approved by all parties.

## Signature / Usage

```http
POST https://slack.com/api/conversations.listConnectInvites
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api conversations.listConnectInvites` |
| JavaScript (Bolt) | `app.client.conversations.listConnectInvites` |
| Python (Bolt) | `app.client.conversations_listConnectInvites` |
| Java (Bolt) | `app.client().conversationsListConnectInvites` |

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | `conversations.connect:manage` |
| User token scopes | — |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 1: 1+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `team_id` | string | no | — | Encoded ID of the workspace whose invites are retrieved; required with an org token. |
| `count` | integer | no | `100` | Maximum number of invites returned. |
| `cursor` | string | no | — | The `next_cursor` from the previous call, used to fetch the following page. Example: `5c3e53d5`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `invalid_arguments` | The method received an invalid argument. |
| `restricted_action` | A team preference blocks the authenticated user from seeing shared channel invites. |

## Notes

- Covers pending invites that have been neither denied nor approved and may later become shared channels; results are paginated.
- Slack Connect DM invites are not currently included.
- The source also says `unread_count` and `unread_count_display` appear only for DMs.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [conversations methods](./README.md)
- [Scopes](../../scopes/README.md)
