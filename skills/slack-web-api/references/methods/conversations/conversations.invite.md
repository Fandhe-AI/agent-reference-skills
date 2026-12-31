---
source: https://docs.slack.dev/reference/methods/conversations.invite
---

# conversations.invite

Invites users to a public or private channel.

## Signature / Usage

```http
POST https://slack.com/api/conversations.invite
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api conversations.invite` |
| JavaScript (Bolt) | `app.client.conversations.invite` |
| Python (Bolt) | `app.client.conversations_invite` |
| Java (Bolt) | `app.client().conversationsInvite` |

Example success response:

```json
{
  "ok": true,
  "channel": {
    "id": "C012AB3CD",
    "name": "general",
    "is_channel": true,
    "is_group": false,
    "is_im": false,
    "created": 1449252889,
    "creator": "W012A3BCD",
    "is_archived": false,
    "is_general": true,
    "unlinked": 0,
    "name_normalized": "general",
    "is_read_only": false,
    "is_shared": false,
    "is_ext_shared": false,
    "is_org_shared": false,
    "pending_shared": [],
    "is_pending_ext_shared": false,
    "is_member": true,
    "is_private": false,
    "is_mpim": false,
    "last_read": "1502126650.228446",
    "topic": {
      "value": "For public discussion of generalities",
      "creator": "W012A3BCD",
      "last_set": 1449709364
    },
    "purpose": {
      "value": "This part of the workspace is for fun. Make fun here.",
      "creator": "W012A3BCD",
      "last_set": 1449709364
    },
    "previous_names": [
      "specifics",
      "abstractions",
      "etc"
    ]
  }
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | `channels:write.invites`, `groups:write.invites`, `channels:manage`, `groups:write`, `im:write`, `mpim:write` |
| User token scopes | `channels:write.invites`, `groups:write.invites`, `channels:write`, `groups:write`, `im:write`, `mpim:write` |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 3: 50+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `channel` | string | yes | — | ID of the public or private channel receiving the invitees. |
| `users` | string | yes | — | Comma-separated user IDs, at most 1000. |
| `force` | boolean | no | `false` | With multiple user IDs, `true` keeps inviting the valid ones and ignores invalid IDs. Default `false`. Example: `true`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `already_in_channel` | The invited user is a channel member already. |
| `app_cannot_join_channel` | The app can't be invited into this channel. |
| `cant_invite` | The user can't be invited into this channel. |
| `cant_invite_self` | You can't invite yourself (the authenticated user) to a channel. |
| `channel_not_found` | An invalid `channel` was passed. |
| `external_channel_migrating` | An external channel migration is underway. |
| `invitee_cant_see_channel` | The multi-workspace channel in the Enterprise org isn't shared to any workspace the invitee currently belongs to. |
| `is_archived` | The channel is archived. |
| `method_not_supported_for_channel_type` | This kind of conversation is not supported by the method. |
| `missing_scope` | The calling token lacks required scopes for the operation. |
| `no_external_invite_permission` | The user may not invite this particular external user to the channel. |
| `no_permission` | The user may not invite that particular user to the channel. |
| `no_user` | `users` got no value. |
| `not_in_channel` | The authenticated user is not a channel member. |
| `org_user_not_in_team` | Some invitees are in the Enterprise organization but not in the workspace being used. |
| `ura_max_channels` | An invited single-channel guest ('ultra restricted') is already in the maximum number of conversations. |
| `user_is_restricted` | An invited guest is restricted from accessing this conversation. |
| `user_not_found` | The `users` value is invalid. |

## Notes

- Accepts 1-1000 users per call, and the caller must already be a channel member.
- If any one invite fails, the other valid users are not invited either. Removed (former) workspace members cannot be invited and cause an error response. Use `force` to skip invalid IDs.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [conversations methods](./README.md)
- [Scopes](../../scopes/README.md)
