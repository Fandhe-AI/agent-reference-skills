---
source:
  - https://docs.slack.dev/apis/web-api/using-the-conversations-api
  - https://docs.slack.dev/apis/slack-connect
  - https://docs.slack.dev/apis/slack-connect/using-slack-connect-api-methods
  - https://docs.slack.dev/reference/slack-connect-api-reference
---

# Conversations API and Slack Connect

`conversations.*` methods cover every channel-like object, and must be used for channels shared between organizations through Slack Connect.

## Signature / Usage

Share events (`channel_shared` / `channel_unshared`) identify the channel and the other team:

```json
{
    "type": "channel_shared",
    "connected_team_id": "T123ABC456",
    "channel": "C123ABC456",
    "event_ts": "1565722340.000000"
}
```

In event payloads pushed to an app, a file from a Slack Connect channel is only a stub; call `files.info` for the full object:

```json
{
  "id": "F123ABC456",
  "mode": "file_access",
  "file_access": "check_file_info",
  "created": 0,
  "timestamp": 0,
  "user": ""
}
```

## Options / Props

| Conversation flag | Meaning |
| --- | --- |
| `is_private`, `is_mpim` | Private channel, group DM |
| `is_shared` | Shared with other workspaces, internal ones included |
| `is_ext_shared` | Shared with an external organization |
| `is_org_shared` | Shared within the Enterprise organization |

| Conversations scope | Covers |
| --- | --- |
| `channels:read` | Public channels |
| `groups:read` | Private channels |
| `im:read`, `mpim:read` | DMs, group DMs |

| Slack Connect scope | Allows |
| --- | --- |
| `conversations.connect:read` | Receive invite events for channels the app is in |
| `conversations.connect:write` | Create invites for channels the app is in; accept invites sent to the app |
| `conversations.connect:manage` | Approve, decline, list invites and manage channels; installable only by a workspace owner or admin |

| Method | Purpose |
| --- | --- |
| `conversations.inviteShared` | Invite by email or user ID (`conversations.connect:write`) |
| `conversations.acceptSharedInvite` | Accept; needs the invite ID, optional `channel_name`, `free_trial_accepted` |
| `conversations.approveSharedInvite` | Approve a pending invite (`:manage`) |
| `conversations.declineSharedInvite` | Decline a pending invite (`:manage`) |
| `conversations.listConnectInvites` | Invites not yet approved by all parties (`:manage`) |
| `conversations.requestSharedInvite.list` / `.approve` / `.deny` | Govern invites before they are sent |
| `conversations.externalInvitePermissions.set` | Switch between "can post only" and "can post and invite" (`:manage`) |
| `team.externalTeams.list` | Connected external teams (`:manage`) |
| `team.externalTeams.disconnect` | Disconnect all channels and DMs of an organization (`:manage` plus the relevant write scopes) |
| `users.discoverableContacts.lookup` | Check whether an email address is discoverable (`:manage`) |
| `admin.conversations.disconnectShared` | Disconnect a shared channel (`admin.conversations:write`) |

| Event | Meaning |
| --- | --- |
| `shared_channel_invite_received` | Invite sent; per the guide, only when `conversations.inviteShared` invites the app |
| `shared_channel_invite_accepted` | Invite accepted; supplies the ID for approve and decline |
| `shared_channel_invite_approved` | Invite approved |
| `shared_channel_invite_declined` | Invite declined |
| `shared_channel_invite_requested` | Invite awaiting approval before sending |
| `channel_shared`, `channel_unshared` | Sharing started or ended (`channels:read` / `groups:read`) |
| `channel_id_changed` | `old_channel_id` to `new_channel_id` for a private channel |

## Notes

Conversations API:

- IDs start with `C`, `G` or `D` and are not stable. A private `G` channel can become `C` as soon as a share is initiated, even if it never completes.
- Scopes filter what `conversations.*` returns.
- Results are cursor-paginated by default. A page can be short or even empty while `next_cursor` is set, especially for MPIMs.
- `conversations.members` lists membership, external members included.
- Do not use `channels.*`, `groups.*` or `ims.*`.

Slack Connect behaviour:

- A channel can connect up to 250 organizations. Not every free workspace supports Slack Connect.
- Names, public/private setting and retention can differ per organization. Rely on IDs, and on `is_ext_shared`, `is_private`, `is_mpim` rather than the ID prefix.
- After unsharing, the host keeps the channel ID and other workspaces get a new one; a `C` prefix stays even if private. A disconnected channel may show `"frozen_reason": "connection_severed"`, and the old ID returns `channel_not_found`.
- External users: `is_stranger: true` means no shared channel. `false` with a different team means an external user who does share one. Email needs `users:read.email` and `users:read`; locale is not returned.
- Use user IDs, not usernames.
- Slash commands and message actions work only for the installing workspace. `link_shared` is not delivered for external members unless the app is installed in their workspace.
- Ask for confirmation before exposing sensitive data to external members, and check who may use interactive elements (`authorized_users`).
- Incoming webhook messages are visible to all members; webhooks can DM only users on installed teams. Bots can DM external users who share a channel.
- Installing in several connected workspaces can produce multiple app homes and bot copies, and duplicated RTM deliveries.
- `conversations.list` does not return `connected_team_ids`.

Invitations and known issues:

- Many workspaces require admin approval in addition to user acceptance. Apps can invite first and wait; approving needs a user token from someone with that authority.
- Deno Slack SDK apps cannot subscribe to events; they use event triggers.
- `member_joined_channel` / `member_left_channel` may report a wrong `channel_type` in MPIMs with external users. Default user, conversation and channel select menus may list unexpected options in shared channels. History access can be unreliable after unsharing.
- Source issues: the guide writes `conversation.list` for `conversations.list`; it refers to `authorized_users` while the Events API page documents `authorizations`; the reference gives `shared_channel_invite_requested` the same description as `shared_channel_invite_received`.
- Corrected from the official docs: the guide also lists the `bot` scope for these events, which belongs to classic apps; the `channel_shared` and `channel_unshared` event pages require `channels:read` / `groups:read`.

## Related

- [Pagination](./pagination.md)
- [Events API](./events-api.md)
- [Conversation object](https://docs.slack.dev/reference/objects/conversation-object)
