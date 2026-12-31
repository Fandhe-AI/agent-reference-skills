---
source: https://docs.slack.dev/admins/admin-oversight-api
---

# Admin Oversight API

Near real-time `oversight.*` methods for an Enterprise org to read channel, membership and single-message data and moderate messages.

## Signature / Usage

`POST https://slack.com/api/oversight.<method>`, `application/x-www-form-urlencoded`, user token. Request parameters of `oversight.chat.info`:

```json
{
  "token": "xxxx-xxxxxxxxx-xxxx",
  "ts": "1569520591.000500",
  "channel": "C0123ABC456",
  "team": "T123ABC456"
}
```

Deleted message response (`edits` shortened to the deletion entry):

```json
{
    "ok": true,
    "message": {
        "type": "deleted"
    },
    "edits": [
        {
            "type": "message",
            "user": "W123ABC456",
            "upload": false,
            "ts": "1569521860.000000",
            "text": "",
            "previous": {
                "text": "Never mind, I was able to move my other meeting. See you soon."
            },
            "original_ts": "1569520591.000500",
            "subtype": "message_deleted",
            "editor_id": "W123ABC456"
        }
    ]
}
```

## Options / Props

| Method | Required args | Optional args | Scope |
| --- | --- | --- | --- |
| `oversight.enterprise.info` | — | `cursor`, `limit` | `admin.teams:read` |
| `oversight.users.list` | — | `include_deleted`, `limit` (under 1000), `cursor` | `admin.users:read` |
| `oversight.user.info` | one of `user`, `email` | — | `admin.users:read` |
| `oversight.user.conversations` | `user` | `include_historical`, `limit` (under 1000), `only_im`, `only_mpim`, `only_private`, `only_public` | `admin.conversations:read` |
| `oversight.conversations.list` | — | `limit` (under 1000), `cursor`, `only_ext_shared`, `only_im`, `only_mpim`, `only_private`, `only_public`, `team` | `admin.conversations:read` |
| `oversight.conversations.info` | `channel` | `team` | `admin.conversations:read` |
| `oversight.conversations.members` | `channel` | `team`, `include_member_left`, `limit`, `cursor` | `admin.conversations:read` |
| `oversight.chat.info` | `channel`, `ts` | `team` | `admin.chat:read` |
| `oversight.chat.delete` | `channel`, `ts` | `team` | `admin.chat:write` |
| `oversight.chat.tombstone` | `channel`, `ts` | `team`, `content` (text shown to users) | `admin.chat:write` |
| `oversight.chat.restore` | `channel`, `ts` | `team` | `admin.chat:write` |
| `oversight.chat.update` | `channel`, `ts`, `text` | `team` | `admin.chat:write` |

Every method also requires `token`.

Errors worth handling (besides the usual Web API auth and argument errors):

| Error | Where |
| --- | --- |
| `ratelimited` | All; honor `Retry-After` |
| `team_added_to_org` | All; workspace is migrating |
| `team_access_not_granted`, `missing_scope`, `not_allowed_token_type` | All |
| `channel_not_found`, `team_not_found` | Several list, conversation and chat methods |
| `user_not_found` | `user.info`, `user.conversations`, `conversations.members` |
| `invalid_email`, `missing_team`, `missing_channel` | `user.info` |
| `message_not_found` | `chat.*` |
| `external_update_not_allowed` | `chat.delete`, `tombstone`, `restore`, `update` |
| `non_tombstoned_message_not_allowed` | `chat.restore`, `chat.update` |

## Notes

- Access must be requested by an Organization Owner from exports@slack.com. Org Owners install via OAuth.
- Not meant for bulk collection: message reads are capped at 100 per hour. `chat.info` and `chat.update` allow 100 requests per hour.
- Other methods: 1200 requests per minute, counted against an org-wide limit of about 30 requests per second.
- `enterprise.info` returns all workspaces in `teams`, paged at 1000 (lower with `limit`).
- `conversations.list` returns truncated metadata. DMs, MPDMs, org-shared and multi-workspace channels appear only when `team` is the Enterprise ID or omitted; single-workspace channels need that workspace ID.
- `name` is the channel name for channels, the channel ID for DMs and an `mpdm`-prefixed participant string for MPDMs.
- `user.conversations` type filters are exclusive (use one). `include_historical` adds left conversations; only the latest join and leave times are kept. For DMs and MPDMs, `team_id` is the Enterprise ID.
- `conversations.info` includes `retention` (`type` `custom` or `default`, `duration` in days). Deleted channels report `is_deleted: true` for about 24 hours, then `channel_not_found`.
- `conversations.members`: current members have `date_left` of `0`; rejoining resets it and updates `date_joined`.
- `chat.info` returns the current message; `edits` lists versions in ascending order (empty if unedited) when retention keeps edits and deletions.
- `chat.tombstone` removes content but keeps the message; `chat.update` (full parse mode) is meant for quarantine and restoration.
- Source inconsistencies: the `users.list`, `conversations.list` and `conversations.members` sample requests send `offset` although the argument is `cursor`; the `chat.update` sample sends `Text` although the argument is `text`; the `chat.restore` sample has no `token` and a trailing comma.

## Related

- [Channels and users](./channel-and-user-management.md)
- [Audit Logs API](./audit-logs-api.md)
