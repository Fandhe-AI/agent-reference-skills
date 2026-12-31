---
source: https://docs.slack.dev/reference/methods/conversations.members
---

# conversations.members

Returns the user IDs of a conversation's members.

## Signature / Usage

```http
GET https://slack.com/api/conversations.members
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api conversations.members` |
| JavaScript (Bolt) | `app.client.conversations.members` |
| Python (Bolt) | `app.client.conversations_members` |
| Java (Bolt) | `app.client().conversationsMembers` |

Example success response:

```json
{
  "ok": true,
  "members": [
    "U023BECGF",
    "U061F7AUR",
    "W012A3CDE"
  ],
  "response_metadata": {
    "next_cursor": "e3VzZXJfaWQ6IFcxMjM0NTY3fQ=="
  }
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | `groups:read`, `im:read`, `mpim:read`, `channels:read` |
| User token scopes | `groups:read`, `im:read`, `mpim:read`, `channels:read` |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded` |
| Rate limit | Tier 4: 100+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `channel` | string | yes | — | ID of the conversation whose members are fetched. |
| `cursor` | string | no | — | Pagination cursor: pass the `next_cursor` from an earlier response's `response_metadata`; omit for the first page. Example: `dXNlcjpVMDYxTkZUVDI=`. |
| `limit` | number | no | `100` | Maximum number of items to return. Fewer may come back even before the end of the results is reached. Example: `20`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `channel_not_found` | An invalid `channel` was passed. |
| `external_channel_migrating` | The Slack Connect channel is migrating to an Enterprise organization; retry after the migration completes. |
| `fetch_members_failed` | The conversation's members could not be fetched. |
| `invalid_cursor` | The `cursor` value is invalid. |
| `invalid_limit` | An invalid `limit` was supplied. |
| `method_not_supported_for_channel_type` | This kind of conversation is not supported by the method. |
| `missing_scope` | The calling token lacks required scopes for the operation. |

## Notes

- Cursor pagination: set `limit` under `1000` (no more than `200` recommended) and pass `response_metadata.next_cursor` back as `cursor`.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [conversations methods](./README.md)
- [Scopes](../../scopes/README.md)
