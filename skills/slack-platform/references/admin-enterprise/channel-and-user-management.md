---
source:
  - https://docs.slack.dev/admins
  - https://docs.slack.dev/admins/managing-channels
  - https://docs.slack.dev/admins/managing-users
---

# Channel and user management (Admin APIs)

`admin.*` methods for channels, workspaces, users, roles, sessions, allowlists and IdP groups in an Enterprise org (Enterprise plan only).

## Signature / Usage

`prefs` for `admin.conversations.setConversationPrefs` is stringified JSON (no whitespace, single quotes):

```json
"prefs": "{'who_can_post':'type:admin,user:U1234','can_thread':'type:user'}"
```

## Options / Props

Scopes:

| Scope | Allows |
| --- | --- |
| `admin.conversations:read` | Read channel information |
| `admin.conversations:write` | Create and change channels |
| `admin.teams:write` | Create workspaces |
| `admin.teams:read` | List workspace owners and admins |
| `admin.users:write` | Assign, invite, remove users; set admin, owner, regular |

Channel methods:

| Method | Action |
| --- | --- |
| `admin.conversations.create` / `delete` / `rename` / `search` | Create, delete, rename, search |
| `admin.conversations.invite` | Invite users |
| `admin.conversations.archive` / `unarchive` | Archive state |
| `admin.conversations.convertToPrivate` / `convertToPublic` | Change visibility |
| `admin.conversations.setConversationPrefs` / `getConversationPrefs` | Who can post (`who_can_post`) and thread (`can_thread`) |
| `admin.conversations.setTeams` | Set connected workspaces; omitted ones are disconnected. `org_channel: true` makes it org-wide |
| `admin.conversations.getTeams` | List connected workspaces |
| `admin.conversations.disconnectShared` | Disconnect a workspace |
| `admin.conversations.restrictAccess.addGroup` / `removeGroup` / `listGroups` | Private channel IdP allowlist |

Workspace and user methods:

| Method | Action |
| --- | --- |
| `admin.teams.create` | Create a workspace |
| `admin.users.invite` | Invite by email (`channel_ids`, `is_restricted`, `is_ultra_restricted`) |
| `admin.users.assign` | Add an existing org user to a workspace, reinstating removed ones |
| `admin.users.remove` | Remove from workspace |
| `admin.users.setAdmin` / `setOwner` / `setRegular` | Promote or demote |
| `admin.teams.owners.list` / `admin.teams.admins.list` / `admin.users.list` | List owners, admins, users |
| `admin.users.session.reset` | Wipe login sessions (mobile, web or both) |
| `admin.roles.addAssignments` / `removeAssignments` / `listAssignments` | Role assignments and their permission scopes |
| `admin.usergroups.addChannels` | Add up to 100 default channels to an IdP group |
| `admin.usergroups.removeChannels` / `listChannels` | Remove or list default channels |
| `admin.usergroups.addTeams` | Link a workspace; group members join automatically |

`who_can_post` / `can_thread` values: `type:` (`admin` or `user`) and `user:U123ABC456`, comma-separated.

## Notes

- `admin.*` scopes: an Enterprise org admin or owner must start the OAuth install, on the org rather than one workspace.
- The channel guide's table prints `admin.conversation.disconnectShared` (singular) but links to `admin.conversations.disconnectShared`.
- Allowlists work only on private channels, including cross-workspace ones; not public or externally shared channels.
- Linking the first IdP group removes every non-member, bots included. Group members are not auto-added; a member must invite them. Each group needs its own API call.
- Unlinking a group removes members not covered by another group. Unlink a channel's only group before deleting it. With no groups left, it is an ordinary private channel.
- A single SCIM request removing over 1,000 users from a channel-linked group fails.

## Related

- [App management](./app-management.md)
- [Invite requests](./invite-requests.md)
- [SCIM API](./scim-api.md)
- [Admin Oversight API](./admin-oversight-api.md)
- [Audit Logs API](./audit-logs-api.md)
- [Legal Holds API](./legal-holds-api.md)
