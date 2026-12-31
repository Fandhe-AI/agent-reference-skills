---
source:
  - https://docs.slack.dev/reference/scopes/admin.analytics.read
  - https://docs.slack.dev/reference/scopes/admin.app_activities.read
  - https://docs.slack.dev/reference/scopes/admin.apps.read
  - https://docs.slack.dev/reference/scopes/admin.apps.write
  - https://docs.slack.dev/reference/scopes/admin.barriers.read
  - https://docs.slack.dev/reference/scopes/admin.barriers.write
  - https://docs.slack.dev/reference/scopes/admin.chat.read
  - https://docs.slack.dev/reference/scopes/admin.chat.write
  - https://docs.slack.dev/reference/scopes/admin.conversations.manage_objects
  - https://docs.slack.dev/reference/scopes/admin.conversations.read
  - https://docs.slack.dev/reference/scopes/admin.conversations.write
  - https://docs.slack.dev/reference/scopes/admin.invites.read
  - https://docs.slack.dev/reference/scopes/admin.invites.write
  - https://docs.slack.dev/reference/scopes/admin
  - https://docs.slack.dev/reference/scopes/admin.roles.read
  - https://docs.slack.dev/reference/scopes/admin.roles.write
  - https://docs.slack.dev/reference/scopes/admin.skills.read
  - https://docs.slack.dev/reference/scopes/admin.skills.write
  - https://docs.slack.dev/reference/scopes/admin.teams.read
  - https://docs.slack.dev/reference/scopes/admin.teams.write
  - https://docs.slack.dev/reference/scopes/admin.usergroups.read
  - https://docs.slack.dev/reference/scopes/admin.usergroups.write
  - https://docs.slack.dev/reference/scopes/admin.users.read
  - https://docs.slack.dev/reference/scopes/admin.users.write
  - https://docs.slack.dev/reference/scopes/admin.workflows.read
  - https://docs.slack.dev/reference/scopes/admin.workflows.write
---

# admin scopes

OAuth scopes of the admin group and the methods and events each one opens.

## Signature / Usage

A call that needs `admin.analytics:read` (taken from https://docs.slack.dev/reference/methods/admin.analytics.channels.activity):

```http
GET https://slack.com/api/admin.analytics.channels.activity
```

## Options / Props

| Scope | Tokens | Description | Methods | Events |
| --- | --- | --- | --- | --- |
| `admin.analytics:read` | User | Allows reading the organization's analytics data. | `admin.analytics.channels.activity`, `admin.analytics.channels.metadata`, `admin.analytics.getFile`, `admin.analytics.members.activity`, `admin.analytics.members.metadata`, `admin.analytics.messages.activity`, `admin.analytics.messages.metadata`, `admin.analytics.slackbot.skills`, `admin.analytics.slackbot.tools` | — |
| `admin.app_activities:read` | User | Grants access to execution logs inside an organization. | `admin.apps.activities.list` | — |
| `admin.apps:read` | User | Allows seeing a workspace's apps and app requests. | `admin.apps.approved.list`, `admin.apps.config.lookup`, `admin.apps.mcp.servers.list`, `admin.apps.mcp.servers.permissions.list`, `admin.apps.permissions.list`, `admin.apps.requests.list`, `admin.apps.restricted.list` | `app_deleted`, `app_uninstalled_team` |
| `admin.apps:write` | User | Allows management of workspace apps. | `admin.apps.approve`, `admin.apps.clearResolution`, `admin.apps.config.set`, `admin.apps.mcp.servers.permissions.set`, `admin.apps.permissions.add`, `admin.apps.permissions.remove`, `admin.apps.permissions.set`, `admin.apps.requests.cancel`, `admin.apps.restrict`, `admin.apps.uninstall` | — |
| `admin.barriers:read` | User | Allows reading the organization's information barriers. | `admin.barriers.list` | — |
| `admin.barriers:write` | User | Allows management of information barriers across the organization. | `admin.barriers.create`, `admin.barriers.delete`, `admin.barriers.update` | — |
| `admin.chat:read` | User | Allows reading conversation messages. | `oversight.chat.info` | — |
| `admin.chat:write` | User | Allows conversation messages to be deleted, restored and updated. | `oversight.chat.delete`, `oversight.chat.restore`, `oversight.chat.tombstone`, `oversight.chat.update` | — |
| `admin.conversations:manage_objects` | User | Allows managing channel details, plus creating conversations tied to external connections, objects and records. | `admin.conversations.createForObjects`, `admin.conversations.linkObjects`, `admin.conversations.unlinkObjects` | — |
| `admin.conversations:read` | User | Exposes a channel's name, topic, purpose and member list. | `admin.conversations.ekm.listOriginalConnectedChannelInfo`, `admin.conversations.getConversationPrefs`, `admin.conversations.getCustomRetention`, `admin.conversations.getTeams`, `admin.conversations.lookup`, `admin.conversations.restrictAccess.listGroups`, `admin.conversations.search`, `oversight.conversations.info`, `oversight.conversations.list`, `oversight.conversations.members`, `oversight.user.conversations` | — |
| `admin.conversations:write` | User | Allows starting and modifying conversations, including changes to channel details. | `admin.conversations.archive`, `admin.conversations.bulkArchive`, `admin.conversations.bulkDelete`, `admin.conversations.bulkMove`, `admin.conversations.bulkSetExcludeFromSlackAi`, `admin.conversations.bulkSetProperties`, `admin.conversations.convertToPrivate`, `admin.conversations.convertToPublic`, `admin.conversations.create`, `admin.conversations.delete`, `admin.conversations.disconnectShared`, `admin.conversations.invite`, `admin.conversations.kick`, `admin.conversations.removeCustomRetention`, `admin.conversations.rename`, `admin.conversations.restrictAccess.addGroup`, `admin.conversations.restrictAccess.removeGroup`, `admin.conversations.setConversationPrefs`, `admin.conversations.setCustomRetention`, `admin.conversations.setTeams`, `admin.conversations.unarchive` | — |
| `admin.invites:read` | User | Allows viewing invites and invite requests for a workspace. | `admin.inviteRequests.approved.list`, `admin.inviteRequests.denied.list`, `admin.inviteRequests.list` | `invite_requested` |
| `admin.invites:write` | User | Allows inviting members into a workspace and approving or denying invitation requests. | `admin.inviteRequests.approve`, `admin.inviteRequests.deny` | — |
| `admin` | User | Grants workspace administration. | `admin.audit.anomaly.allow.getItem`, `admin.audit.anomaly.allow.updateItem`, `team.accessLogs`, `team.billableInfo`, `team.integrationLogs` | — |
| `admin.roles:read` | User | Lists the role assignments in your workspace. | `admin.roles.listAssignments` | — |
| `admin.roles:write` | User | Allows adding and removing your workspace's role assignments. | `admin.roles.addAssignments`, `admin.roles.removeAssignments` | — |
| `admin.skills:read` | User | Allows viewing every Slackbot skill in an organization. | `admin.slackbot.skills.list` | — |
| `admin.skills:write` | User | Allows publishing and deploying an organization's Slackbot skills. | `admin.slackbot.skills.publish`, `admin.slackbot.skills.setAutoEnabled`, `admin.slackbot.skills.unpublish` | — |
| `admin.teams:read` | User | Grants access to workspace information. | `admin.emoji.list`, `admin.teams.admins.list`, `admin.teams.list`, `admin.teams.owners.list`, `admin.teams.settings.info`, `oversight.enterprise.info` | — |
| `admin.teams:write` | User | Allows changing a workspace. | `admin.emoji.add`, `admin.emoji.addAlias`, `admin.emoji.remove`, `admin.emoji.rename`, `admin.teams.create`, `admin.teams.settings.setDefaultChannels`, `admin.teams.settings.setDescription`, `admin.teams.settings.setDiscoverability`, `admin.teams.settings.setIcon`, `admin.teams.settings.setName`, `admin.usergroups.addTeams`, `admin.usergroups.removeTeams` | — |
| `admin.usergroups:read` | User | Grants access to user group information. | `admin.usergroups.fetch`, `admin.usergroups.listChannels` | — |
| `admin.usergroups:write` | User | Allows changing your usergroups. | `admin.usergroups.addChannels`, `admin.usergroups.addUsers`, `admin.usergroups.create`, `admin.usergroups.removeChannels`, `admin.usergroups.removeUsers`, `admin.usergroups.update`, `admin.usergroups.uploadUsers` | — |
| `admin.users:read` | User | Grants access to the profile information of a workspace. | `admin.auth.policy.getEntities`, `admin.users.getExpiration`, `admin.users.list`, `admin.users.session.getSettings`, `admin.users.session.list`, `admin.users.unsupportedVersions.export`, `oversight.user.info`, `oversight.users.list` | — |
| `admin.users:write` | User | Allows account information to be modified. | `admin.auth.policy.assignEntities`, `admin.auth.policy.removeEntities`, `admin.users.access.pause`, `admin.users.access.resume`, `admin.users.assign`, `admin.users.deactivate`, `admin.users.invite`, `admin.users.remove`, `admin.users.session.clearSettings`, `admin.users.session.invalidate`, `admin.users.session.reset`, `admin.users.session.resetBulk`, `admin.users.session.setSettings`, `admin.users.setAdmin`, `admin.users.setExpiration`, `admin.users.setOwner`, `admin.users.setRegular` | — |
| `admin.workflows:read` | User | Allows viewing every workflow in a workspace. | `admin.functions.list`, `admin.functions.permissions.lookup`, `admin.functions.permissions.set`, `admin.workflows.permissions.lookup`, `admin.workflows.search` | — |
| `admin.workflows:write` | User | Allows management of workspace workflows. | `admin.workflows.collaborators.add`, `admin.workflows.collaborators.remove`, `admin.workflows.unpublish` | — |

## Related

- [Methods index](https://docs.slack.dev/reference/methods)
- [Events index](https://docs.slack.dev/reference/events)
