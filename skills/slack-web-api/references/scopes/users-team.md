---
source:
  - https://docs.slack.dev/reference/scopes/dnd.read
  - https://docs.slack.dev/reference/scopes/dnd.write
  - https://docs.slack.dev/reference/scopes/email
  - https://docs.slack.dev/reference/scopes/identify
  - https://docs.slack.dev/reference/scopes/identity.basic
  - https://docs.slack.dev/reference/scopes/openid
  - https://docs.slack.dev/reference/scopes/profile
  - https://docs.slack.dev/reference/scopes/team.billing.read
  - https://docs.slack.dev/reference/scopes/team.preferences.read
  - https://docs.slack.dev/reference/scopes/team.read
  - https://docs.slack.dev/reference/scopes/usergroups.read
  - https://docs.slack.dev/reference/scopes/usergroups.write
  - https://docs.slack.dev/reference/scopes/users.profile.read
  - https://docs.slack.dev/reference/scopes/users.profile.write
  - https://docs.slack.dev/reference/scopes/users.read.email
  - https://docs.slack.dev/reference/scopes/users.read
  - https://docs.slack.dev/reference/scopes/users.write
---

# users-team scopes

OAuth scopes of the users-team group and the methods and events each one opens.

## Signature / Usage

A call that needs `dnd:read` (taken from https://docs.slack.dev/reference/methods/dnd.info):

```http
GET https://slack.com/api/dnd.info
```

## Options / Props

| Scope | Tokens | Description | Methods | Events |
| --- | --- | --- | --- | --- |
| `dnd:read` | Bot, User | Allows viewing the Do Not Disturb settings of people in a workspace. | `dnd.info`, `dnd.teamInfo` | `dnd_updated`, `dnd_updated_user` |
| `dnd:write` | User | Allows changing a user's Do Not Disturb settings. | `dnd.endDnd`, `dnd.endSnooze`, `dnd.setSnooze` | — |
| `email` | User | Exposes the email address of a user. | — | — |
| `identify` | User | Exposes information about who a user is. | — | — |
| `identity.basic` | User | Exposes basic identity information for a user. | `users.identity` | — |
| `openid` | User | Exposes information on a user's identity. | `openid.connect.userInfo` | — |
| `profile` | User | Exposes a user's Slack avatar plus basic information about the Slack workspace. | — | — |
| `team.billing:read` | Bot, User, Legacy Bot | Lets your app read the billing plan of each workspace where it is installed. | `team.billing.info` | — |
| `team.preferences:read` | Bot, User, Legacy Bot | Lets your app read the preferences of each workspace where it is installed. | `team.preferences.list` | — |
| `team:read` | Bot, User | For workspaces connected to your app, exposes the name, icon and email domain. | `team.externalTeams.list`, `team.info`, `users.discoverableContacts.lookup` | `email_domain_changed`, `team_domain_change`, `team_rename` |
| `usergroups:read` | Bot, User, Legacy Bot | Allows viewing a workspace's user groups. | `usergroups.list`, `usergroups.users.list` | `subteam_created`, `subteam_members_changed`, `subteam_self_added`, `subteam_self_removed`, `subteam_updated` |
| `usergroups:write` | Bot, User, Legacy Bot | Allows user groups to be created and managed. | `usergroups.create`, `usergroups.disable`, `usergroups.enable`, `usergroups.update`, `usergroups.users.update` | — |
| `users.profile:read` | Bot, User, Legacy Bot | Allows viewing profile details of workspace members. | `team.profile.get`, `users.profile.get` | — |
| `users.profile:write` | User | Allows editing the status and profile information of a user. | `users.deletePhoto`, `users.profile.set`, `users.setPhoto` | — |
| `users:read.email` | Bot, User, Legacy Bot | Exposes the email addresses of workspace members. | `users.lookupByEmail` | — |
| `users:read` | Bot, User, Legacy Bot | Allows viewing the people in a workspace. | `bots.info`, `users.getPresence`, `users.info`, `users.list` | `team_join`, `user_change`, `user_guest_status_changed`, `user_profile_changed`, `user_status_changed` |
| `users:write` | Bot, User, Legacy Bot | Allows setting your app's presence. | `users.setActive`, `users.setPresence` | — |

## Related

- [Methods index](https://docs.slack.dev/reference/methods)
- [Events index](https://docs.slack.dev/reference/events)
