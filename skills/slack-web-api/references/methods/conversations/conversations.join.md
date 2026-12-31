---
source: https://docs.slack.dev/reference/methods/conversations.join
---

# conversations.join

Joins an existing conversation.

## Signature / Usage

```http
POST https://slack.com/api/conversations.join
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api conversations.join` |
| JavaScript (Bolt) | `app.client.conversations.join` |
| Python (Bolt) | `app.client.conversations_join` |
| Java (Bolt) | `app.client().conversationsJoin` |

Example success response:

```json
{
  "ok": true,
  "channel": {
    "id": "C061EG9SL",
    "name": "general",
    "is_channel": true,
    "is_group": false,
    "is_im": false,
    "created": 1449252889,
    "creator": "U061F7AUR",
    "is_archived": false,
    "is_general": true,
    "unlinked": 0,
    "name_normalized": "general",
    "is_shared": false,
    "is_ext_shared": false,
    "is_org_shared": false,
    "pending_shared": [],
    "is_pending_ext_shared": false,
    "is_member": true,
    "is_private": false,
    "is_mpim": false,
    "topic": {
      "value": "Which widget do you worry about?",
      "creator": "",
      "last_set": 0
    },
    "purpose": {
      "value": "For widget discussion",
      "creator": "",
      "last_set": 0
    },
    "previous_names": []
  },
  "warning": "already_in_channel",
  "response_metadata": {
    "warnings": [
      "already_in_channel"
    ]
  }
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | `channels:join` |
| User token scopes | `channels:write` |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 3: 50+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `channel` | string | yes | — | ID of the conversation to join. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `app_cannot_join_channel` | The app is unable to join this channel. |
| `channel_is_limited_access` | The user can't access the channel; applies only to private Salesforce record channels. |
| `channel_not_found` | An invalid `channel` was passed. |
| `is_archived` | The channel is archived. |
| `method_not_supported_for_channel_type` | This kind of conversation is not supported by the method. |
| `missing_scope` | The calling token lacks required scopes for the operation. |
| `not_workspace_member` | The user is not a member of the channel's workspace. |
| `too_many_members` | The channel is at maximum membership, so no one else can join. |

## Notes

- Success returns a conversation object; if the token is already a member, the response includes a warning.
- Archived conversations cannot be joined; the call returns an error.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [conversations methods](./README.md)
- [Scopes](../../scopes/README.md)
