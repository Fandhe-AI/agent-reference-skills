---
source: https://docs.slack.dev/reference/methods/conversations.requestSharedInvite.list
---

# conversations.requestSharedInvite.list

Lists requests to add external users to channels, with optional filters.

## Signature / Usage

```http
POST https://slack.com/api/conversations.requestSharedInvite.list
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api conversations.requestSharedInvite.list` |
| JavaScript (Bolt) | `app.client.conversations.requestSharedInvite.list` |
| Python (Bolt) | `app.client.conversations_requestSharedInvite_list` |
| Java (Bolt) | `app.client().conversationsRequestSharedInviteList` |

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
| `user_id` | — | no | — | Filters requests by the inviting user. |
| `include_expired` | boolean | no | — | Includes expired invitation requests when true; they are excluded otherwise. |
| `include_approved` | boolean | no | — | Includes approved invitation requests when true; they are excluded otherwise. |
| `include_denied` | boolean | no | — | Includes denied invitation requests when true; they are excluded otherwise. |
| `invite_ids` | array | no | — | Invitation IDs to look up (minimum 1, maximum 1000 items). |
| `limit` | integer | no | `200` | Number of items to return, from 1 to 1000 inclusive. |
| `cursor` | string | no | — | Cursor for pagination; set it to `next_cursor` from a prior response's `response_metadata`. Example: `bG9nX2lkOjc5NjQ1NA==`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `internal_error` | Something unexpectedly went wrong. |
| `invalid_cursor` | The cursor you provided is not valid. |
| `not_implemented` | The method is not implemented. |
| `restricted_action` | A team preference blocks the user from listing invitation requests. |

## Notes

- Requires administrator access to a workspace on an Enterprise plan.
- In the Admin Dashboard's Slack Connect Settings, enable applying automation rules before channel invitations are sent, and under Channels enable either sending post-only invitations or invitations with permission to post, invite and more.
- Approved, denied and expired requests are excluded by default; enable them with `include_approved`, `include_denied` and `include_expired`. `invite_ids` combines with all other filters.
- Results are ordered by ID, ascending. Cursor pagination: set `limit` under `1000` (no more than `200` recommended) and pass `response_metadata.next_cursor` back as `cursor`.
- A `—` in the Type column means the official page lists no type.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [conversations methods](./README.md)
- [Scopes](../../scopes/README.md)
