---
source:
  - https://docs.slack.dev/reference/scopes/channels.history
  - https://docs.slack.dev/reference/scopes/channels.join
  - https://docs.slack.dev/reference/scopes/channels.manage
  - https://docs.slack.dev/reference/scopes/channels.read
  - https://docs.slack.dev/reference/scopes/channels.write.invites
  - https://docs.slack.dev/reference/scopes/channels.write
  - https://docs.slack.dev/reference/scopes/channels.write.topic
  - https://docs.slack.dev/reference/scopes/chat.write.customize
  - https://docs.slack.dev/reference/scopes/chat.write
  - https://docs.slack.dev/reference/scopes/chat.write.public
  - https://docs.slack.dev/reference/scopes/conversations.connect.manage
  - https://docs.slack.dev/reference/scopes/conversations.connect.read
  - https://docs.slack.dev/reference/scopes/conversations.connect.write
  - https://docs.slack.dev/reference/scopes/groups.history
  - https://docs.slack.dev/reference/scopes/groups.read
  - https://docs.slack.dev/reference/scopes/groups.write.invites
  - https://docs.slack.dev/reference/scopes/groups.write
  - https://docs.slack.dev/reference/scopes/groups.write.topic
  - https://docs.slack.dev/reference/scopes/im.history
  - https://docs.slack.dev/reference/scopes/im.read
  - https://docs.slack.dev/reference/scopes/im.write
  - https://docs.slack.dev/reference/scopes/im.write.topic
  - https://docs.slack.dev/reference/scopes/incoming-webhook
  - https://docs.slack.dev/reference/scopes/mpim.history
  - https://docs.slack.dev/reference/scopes/mpim.read
  - https://docs.slack.dev/reference/scopes/mpim.write
  - https://docs.slack.dev/reference/scopes/mpim.write.topic
---

# conversations-messaging scopes

OAuth scopes of the conversations-messaging group and the methods and events each one opens.

## Signature / Usage

A call that needs `channels:history` (taken from https://docs.slack.dev/reference/methods/conversations.history):

```http
GET https://slack.com/api/conversations.history
```

## Options / Props

| Scope | Tokens | Description | Methods | Events |
| --- | --- | --- | --- | --- |
| `channels:history` | Bot, User, Legacy Bot | For public channels where the app has been added, allows viewing messages and other content. | `conversations.history`, `conversations.replies` | `channel_history_changed`, `message`, `message.channels`, `message.session` |
| `channels:join` | Bot, Legacy Bot | Allows joining a workspace's public channels. | `conversations.join` | — |
| `channels:manage` | Bot, Legacy Bot | Create new public channels, and manage those your app has been added to. | `conversations.archive`, `conversations.close`, `conversations.create`, `conversations.invite`, `conversations.kick`, `conversations.leave`, `conversations.mark`, `conversations.open`, `conversations.rename`, `conversations.setPurpose`, `conversations.setTopic`, `conversations.unarchive` | — |
| `channels:read` | Bot, User, Legacy Bot | Exposes basic details of a workspace's public channels. | `conversations.info`, `conversations.list`, `conversations.members`, `users.conversations` | `channel_archive`, `channel_created`, `channel_deleted`, `channel_left`, `channel_rename`, `channel_shared`, `channel_unarchive`, `channel_unshared`, `member_joined_channel`, `member_left_channel` |
| `channels:write.invites` | Bot, User, Legacy Bot | Allows inviting members into public channels. | `conversations.invite` | — |
| `channels:write` | User | Acting for a user, manage their public channels and create new ones. | `conversations.archive`, `conversations.close`, `conversations.create`, `conversations.invite`, `conversations.join`, `conversations.kick`, `conversations.leave`, `conversations.mark`, `conversations.open`, `conversations.rename`, `conversations.setPurpose`, `conversations.setTopic`, `conversations.unarchive` | — |
| `channels:write.topic` | Bot, User, Legacy Bot | Allows setting a public channel's description. | `conversations.setPurpose`, `conversations.setTopic` | — |
| `chat:write.customize` | Bot, Legacy Bot | Lets your app post messages under a custom username and avatar. | — | — |
| `chat:write` | Bot, User | Lets your app send messages as itself. | `agents.sessions.rename`, `agents.sessions.setStatus`, `assistant.threads.setStatus`, `chat.appendStream`, `chat.delete`, `chat.deleteScheduledMessage`, `chat.meMessage`, `chat.postEphemeral`, `chat.postMessage`, `chat.scheduleMessage`, `chat.startStream`, `chat.stopStream`, `chat.update` | `agent_session_stopped`, `agent_session_title_changed` |
| `chat:write.public` | Bot, Legacy Bot | Allows posting to channels where your app is not a member. | — | — |
| `conversations.connect:manage` | Bot, Legacy Bot | Lets your app administer Slack Connect channels. | `conversations.approveSharedInvite`, `conversations.declineSharedInvite`, `conversations.externalInvitePermissions.set`, `conversations.listConnectInvites`, `conversations.requestSharedInvite.approve`, `conversations.requestSharedInvite.deny`, `conversations.requestSharedInvite.list`, `team.externalTeams.disconnect`, `team.externalTeams.list`, `users.discoverableContacts.lookup` | — |
| `conversations.connect:read` | Bot, Legacy Bot | Delivers Slack Connect invite events for channels that include your app. | — | — |
| `conversations.connect:write` | Bot, Legacy Bot | Create Slack Connect invitations for channels your app was added to. Also accept invitations that are sent to the app. | `conversations.acceptSharedInvite`, `conversations.inviteShared` | — |
| `groups:history` | Bot, User, Legacy Bot | For private channels where the app has been added, allows viewing messages and other content. | `conversations.history`, `conversations.replies` | `channel_history_changed`, `group_history_changed`, `message`, `message.groups`, `message.session` |
| `groups:read` | Bot, User, Legacy Bot | Exposes basic details of private channels that include your app. | `conversations.info`, `conversations.list`, `conversations.members`, `users.conversations` | `channel_shared`, `channel_unshared`, `group_archive`, `group_close`, `group_deleted`, `group_left`, `group_open`, `group_rename`, `group_unarchive`, `member_joined_channel`, `member_left_channel` |
| `groups:write.invites` | Bot, User, Legacy Bot | Allows inviting members into private channels. | `conversations.invite` | — |
| `groups:write` | Bot, User, Legacy Bot | Create new private channels, and manage those your app has been added to. | `conversations.archive`, `conversations.close`, `conversations.create`, `conversations.invite`, `conversations.kick`, `conversations.leave`, `conversations.mark`, `conversations.open`, `conversations.rename`, `conversations.setPurpose`, `conversations.setTopic`, `conversations.unarchive` | — |
| `groups:write.topic` | Bot, User, Legacy Bot | Allows setting a private channel's description. | `conversations.setPurpose`, `conversations.setTopic` | — |
| `im:history` | Bot, User, Legacy Bot | In direct messages where the app has been added, allows viewing messages and other content. | `conversations.history`, `conversations.replies` | `im_history_changed`, `message`, `message.im` |
| `im:read` | Bot, User, Legacy Bot | Exposes basic details of direct messages that include your app. | `conversations.info`, `conversations.list`, `conversations.members`, `users.conversations` | `im_close`, `im_created`, `im_open` |
| `im:write` | Bot, User, Legacy Bot | Allows opening direct messages with people. | `conversations.archive`, `conversations.close`, `conversations.create`, `conversations.invite`, `conversations.leave`, `conversations.mark`, `conversations.open`, `conversations.rename`, `conversations.setPurpose`, `conversations.setTopic`, `conversations.unarchive` | — |
| `im:write.topic` | Bot, User, Legacy Bot | Allows setting the description of a direct message. | `conversations.setPurpose`, `conversations.setTopic` | — |
| `incoming-webhook` | Bot, Legacy Bot | Allows posting messages into specific Slack channels. | — | — |
| `mpim:history` | Bot, User, Legacy Bot | In group direct messages where the app has been added, allows viewing messages and other content. | `conversations.history`, `conversations.replies` | `channel_history_changed`, `message`, `message.mpim` |
| `mpim:read` | Bot, User, Legacy Bot | Exposes basic details of group direct messages that include your app. | `conversations.info`, `conversations.list`, `conversations.members`, `users.conversations` | `member_joined_channel` |
| `mpim:write` | Bot, User, Legacy Bot | Allows opening group direct messages with people. | `conversations.archive`, `conversations.close`, `conversations.create`, `conversations.invite`, `conversations.leave`, `conversations.mark`, `conversations.open`, `conversations.rename`, `conversations.setPurpose`, `conversations.setTopic`, `conversations.unarchive` | — |
| `mpim:write.topic` | Bot, User, Legacy Bot | Allows setting the description of a group direct message. | `conversations.setPurpose`, `conversations.setTopic` | — |

## Related

- [Methods index](https://docs.slack.dev/reference/methods)
- [Events index](https://docs.slack.dev/reference/events)
