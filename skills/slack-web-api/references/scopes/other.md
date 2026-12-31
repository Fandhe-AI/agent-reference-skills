---
source:
  - https://docs.slack.dev/reference/scopes/app_configurations.read
  - https://docs.slack.dev/reference/scopes/app_configurations.write
  - https://docs.slack.dev/reference/scopes/app_mentions.read
  - https://docs.slack.dev/reference/scopes/assistant.write
  - https://docs.slack.dev/reference/scopes/auditlogs.read
  - https://docs.slack.dev/reference/scopes/authorizations.read
  - https://docs.slack.dev/reference/scopes/bookmarks.read
  - https://docs.slack.dev/reference/scopes/bookmarks.write
  - https://docs.slack.dev/reference/scopes/bot
  - https://docs.slack.dev/reference/scopes/calls.read
  - https://docs.slack.dev/reference/scopes/calls.write
  - https://docs.slack.dev/reference/scopes/canvases.read
  - https://docs.slack.dev/reference/scopes/canvases.write
  - https://docs.slack.dev/reference/scopes/client
  - https://docs.slack.dev/reference/scopes/code_channels.manage
  - https://docs.slack.dev/reference/scopes/commands
  - https://docs.slack.dev/reference/scopes/connections.write
  - https://docs.slack.dev/reference/scopes/datastore.read
  - https://docs.slack.dev/reference/scopes/datastore.write
  - https://docs.slack.dev/reference/scopes/developer_accounts.write
  - https://docs.slack.dev/reference/scopes/developer_sandboxes.read
  - https://docs.slack.dev/reference/scopes/developer_sandboxes.write
  - https://docs.slack.dev/reference/scopes/emoji.read
  - https://docs.slack.dev/reference/scopes/files.read
  - https://docs.slack.dev/reference/scopes/files.write
  - https://docs.slack.dev/reference/scopes/hosting.read
  - https://docs.slack.dev/reference/scopes/links.embed.write
  - https://docs.slack.dev/reference/scopes/links.read
  - https://docs.slack.dev/reference/scopes/links.write
  - https://docs.slack.dev/reference/scopes/lists.read
  - https://docs.slack.dev/reference/scopes/lists.write
  - https://docs.slack.dev/reference/scopes/managed_apps.install
  - https://docs.slack.dev/reference/scopes/mcp.connect
  - https://docs.slack.dev/reference/scopes/metadata.message.read
  - https://docs.slack.dev/reference/scopes/pins.read
  - https://docs.slack.dev/reference/scopes/pins.write
  - https://docs.slack.dev/reference/scopes/reactions.read
  - https://docs.slack.dev/reference/scopes/reactions.write
  - https://docs.slack.dev/reference/scopes/reminders.read
  - https://docs.slack.dev/reference/scopes/reminders.write
  - https://docs.slack.dev/reference/scopes/remote_files.read
  - https://docs.slack.dev/reference/scopes/remote_files.share
  - https://docs.slack.dev/reference/scopes/remote_files.write
  - https://docs.slack.dev/reference/scopes/search.read.enterprise
  - https://docs.slack.dev/reference/scopes/search.read.files
  - https://docs.slack.dev/reference/scopes/search.read.im
  - https://docs.slack.dev/reference/scopes/search.read
  - https://docs.slack.dev/reference/scopes/search.read.mpim
  - https://docs.slack.dev/reference/scopes/search.read.private
  - https://docs.slack.dev/reference/scopes/search.read.public
  - https://docs.slack.dev/reference/scopes/search.read.users
  - https://docs.slack.dev/reference/scopes/skills.read
  - https://docs.slack.dev/reference/scopes/skills.write
  - https://docs.slack.dev/reference/scopes/slackbot.metrics.read
  - https://docs.slack.dev/reference/scopes/stars.read
  - https://docs.slack.dev/reference/scopes/stars.write
  - https://docs.slack.dev/reference/scopes/todos.read
  - https://docs.slack.dev/reference/scopes/todos.write
  - https://docs.slack.dev/reference/scopes/tokens.basic
  - https://docs.slack.dev/reference/scopes/triggers.read
  - https://docs.slack.dev/reference/scopes/triggers.write
  - https://docs.slack.dev/reference/scopes/workflows.templates.read
  - https://docs.slack.dev/reference/scopes/workflows.templates.write
---

# other scopes

OAuth scopes of the other group and the methods and events each one opens.

## Signature / Usage

A call that needs `app_configurations:read` (taken from https://docs.slack.dev/reference/methods/apps.collaborators.list):

```http
POST https://slack.com/api/apps.collaborators.list
```

## Options / Props

| Scope | Tokens | Description | Methods | Events |
| --- | --- | --- | --- | --- |
| `app_configurations:read` | Bot, User, Configuration | Read app configuration data through the App Manifest APIs. A manager app using this scope is limited to the apps it manages. | `apps.collaborators.list`, `apps.manifest.export`, `functions.distributions.permissions.list` | — |
| `app_configurations:write` | Bot, User, Configuration | Create apps and write their configuration through the App Manifest APIs. A manager app using this scope is limited to the apps it manages. | `apps.collaborators.add`, `apps.collaborators.remove`, `apps.connectManager`, `apps.disconnectManager`, `apps.icon.set`, `apps.managed.permissions.set`, `apps.manifest.create`, `apps.manifest.delete`, `apps.manifest.update`, `apps.manifest.validate`, `functions.distributions.permissions.add`, `functions.distributions.permissions.remove`, `functions.distributions.permissions.set` | — |
| `app_mentions:read` | Bot, Legacy Bot | In conversations where your app is present, allows viewing messages that mention it directly. | — | `app_mention` |
| `assistant:write` | Bot, Legacy Bot | Lets your app function as an App Agent. | `assistant.threads.setSuggestedPrompts`, `assistant.threads.setTitle` | `app_context_changed` |
| `auditlogs:read` | User | Enterprise orgs only: view events from all users, channels and workspaces. | — | — |
| `authorizations:read` | App-level | Permits listing the authorizations tied to the Events API. | `apps.event.authorizations.list` | — |
| `bookmarks:read` | Bot, User, Legacy Bot | Allows listing bookmarks. | `bookmarks.list`, `workflows.featured.list` | — |
| `bookmarks:write` | Bot, User, Legacy Bot | Allows bookmarks to be created, edited and removed. | `bookmarks.add`, `bookmarks.edit`, `bookmarks.remove`, `workflows.featured.add`, `workflows.featured.remove`, `workflows.featured.set` | — |
| `bot` | Legacy Bot | Enables people to send direct messages to `@your_slack_app` or mention it. | — | — |
| `calls:read` | Bot, User, Legacy Bot | Allows viewing details of both current and past calls. | `calls.info` | — |
| `calls:write` | Bot, User, Legacy Bot | Allows starting and managing workspace calls. | `calls.add`, `calls.end`, `calls.participants.add`, `calls.participants.remove`, `calls.update` | — |
| `canvases:read` | Bot, User, Legacy Bot | Grants access to the contents of canvases that were created within Slack. | `canvases.getContent`, `canvases.sections.lookup` | — |
| `canvases:write` | Bot, User | Lets your app create, edit and remove canvases. | `canvases.access.delete`, `canvases.access.set`, `canvases.create`, `canvases.delete`, `canvases.edit`, `conversations.canvases.create` | — |
| `client` | — | Delivers all of a workspace's events in real time. | `admin.workflows.triggers.types.permissions.lookup`, `admin.workflows.triggers.types.permissions.set` | — |
| `code_channels:manage` | Bot | Allows creating code channels and managing them and their properties. | `agents.conversations.archive`, `agents.conversations.create`, `agents.conversations.getCanvas`, `agents.conversations.listViews`, `agents.conversations.removeView`, `agents.conversations.setCanvasContent`, `agents.conversations.setCommands`, `agents.conversations.setProperties`, `agents.conversations.setView` | — |
| `commands` | Bot | Lets you add slash commands and shortcuts for people to use. | — | — |
| `connections:write` | App-level | Permits generating WebSocket URIs and connecting to Socket Mode. | `apps.connections.open` | — |
| `datastore:read` | Bot, Legacy Bot | Allows viewing data held in the Slack App Datastore. | `apps.datastore.bulkGet`, `apps.datastore.count`, `apps.datastore.get`, `apps.datastore.query` | — |
| `datastore:write` | Bot, Legacy Bot | Allows writing into the Slack App Datastore. | `apps.datastore.bulkDelete`, `apps.datastore.bulkPut`, `apps.datastore.delete`, `apps.datastore.put`, `apps.datastore.update` | — |
| `developer_accounts:write` | Bot | Allows creating a Slack developer account on a user's behalf. | — | — |
| `developer_sandboxes:read` | Bot | Allows viewing details of the sandboxes belonging to a developer. | — | — |
| `developer_sandboxes:write` | Bot | Allows creating a sandbox on a developer's behalf. | — | — |
| `emoji:read` | Bot, User, Legacy Bot | Allows viewing a workspace's custom emoji. | `emoji.list` | `emoji_changed` |
| `files:read` | Bot, User, Legacy Bot | Where your app has been added, allows viewing files shared in those channels and conversations. | `files.info`, `files.list` | `file_change`, `file_created`, `file_deleted`, `file_public`, `file_shared`, `file_unshared` |
| `files:write` | Bot, User | Lets your app upload, edit and delete files as itself. | `files.comments.delete`, `files.completeUploadExternal`, `files.delete`, `files.getUploadURLExternal`, `files.revokePublicURL`, `files.sharedPublicURL`, `files.upload` | — |
| `hosting:read` | User | Allows viewing information on Slack apps. | `apps.activities.list` | — |
| `links.embed:write` | Bot, User | Allows embedding video player URLs within messages and app surfaces. | — | — |
| `links:read` | Bot, User, Legacy Bot | Allows seeing URLs contained in messages. | — | `link_shared` |
| `links:write` | Bot, User, Legacy Bot | Allows displaying previews for URLs in messages. | `chat.unfurl` | — |
| `lists:read` | Bot, User | Allows viewing Slack Lists. | `slackLists.download.get`, `slackLists.download.start`, `slackLists.items.info`, `slackLists.items.list` | — |
| `lists:write` | Bot, User | Allows Slack Lists to be created, edited and deleted. | `slackLists.access.delete`, `slackLists.access.set`, `slackLists.create`, `slackLists.items.create`, `slackLists.items.delete`, `slackLists.items.deleteMultiple`, `slackLists.items.update`, `slackLists.update` | — |
| `managed_apps:install` | Bot, User | Allows installing managed child apps onto workspaces. | `apps.managed.teamAccess.revoke`, `apps.managedInstall` | — |
| `mcp:connect` | Bot | Lets your app use Model Context Protocol (MCP) servers to connect to the AI features of Slack. | — | — |
| `metadata.message:read` | Bot, Legacy Bot | In channels where your app has been added, lets it read the metadata of messages. | — | `message_metadata_deleted`, `message_metadata_posted`, `message_metadata_updated` |
| `pins:read` | Bot, User, Legacy Bot | Where your app has been added, allows viewing what is pinned in those channels and conversations. | `pins.list` | `pin_added`, `pin_removed` |
| `pins:write` | Bot, User, Legacy Bot | Allows pinning messages and files, and removing those pins. | `pins.add`, `pins.remove` | — |
| `reactions:read` | Bot, User, Legacy Bot | Where your app has been added, view emoji reactions in those channels and conversations, along with the content tied to them. | `reactions.get`, `reactions.list` | `reaction_added`, `reaction_removed` |
| `reactions:write` | Bot, User, Legacy Bot | Allows adding and editing emoji reactions. | `reactions.add`, `reactions.remove` | — |
| `reminders:read` | Bot, User, Legacy Bot | Allows viewing reminders that your app created. | `reminders.info`, `reminders.list` | — |
| `reminders:write` | Bot, User, Legacy Bot | Allows reminders to be added, removed or marked complete. | `reminders.add`, `reminders.complete`, `reminders.delete` | — |
| `remote_files:read` | Bot, User, Legacy Bot | Allows viewing the remote files that the app added in a workspace. | `files.remote.info`, `files.remote.list` | — |
| `remote_files:share` | Bot, User, Legacy Bot | Allows sharing remote files on a user's behalf. | `files.remote.share` | — |
| `remote_files:write` | Bot, Legacy Bot | Acting for a user, add, edit and delete remote files. | `files.remote.add`, `files.remote.remove`, `files.remote.update` | — |
| `search:read.enterprise` | Bot, Legacy Bot | Allows searching content across your enterprise. | — | — |
| `search:read.files` | Bot, Legacy Bot, User | Allows searching workspace content in files. | `assistant.search.context` | — |
| `search:read.im` | User | Allows searching workspace content within direct messages. | `assistant.search.context` | — |
| `search:read` | User | Allows searching the content of a workspace. | `search.all`, `search.files`, `search.messages` | — |
| `search:read.mpim` | User | Allows searching workspace content within group direct messages. | `assistant.search.context` | — |
| `search:read.private` | User | Allows searching workspace content within private channels. | `assistant.search.context` | — |
| `search:read.public` | Bot, User | Allows searching workspace content within public channels. | `assistant.search.context`, `assistant.search.info` | — |
| `search:read.users` | Bot, User | Allows searching the users of a workspace. | `assistant.search.context` | — |
| `skills:read` | Bot, User | Allows viewing the Slackbot skills that a user or app has access to. | `slackbot.skillSets.info`, `slackbot.skillSets.list`, `slackbot.skills.info`, `slackbot.skills.list` | — |
| `skills:write` | Bot, User | As a user or app, create, edit and remove Slackbot skills and manage that user's or app's skill library. | `slackbot.skillSets.create`, `slackbot.skillSets.delete`, `slackbot.skillSets.items.add`, `slackbot.skillSets.items.remove`, `slackbot.skillSets.library.add`, `slackbot.skillSets.library.remove`, `slackbot.skillSets.update`, `slackbot.skills.create`, `slackbot.skills.delete`, `slackbot.skills.library.add`, `slackbot.skills.library.remove`, `slackbot.skills.update` | — |
| `slackbot.metrics:read` | User | Allows viewing an organization's Slackbot traces and feedback. | `slackbot.feedback.list`, `slackbot.traces.list` | — |
| `stars:read` | User | Allows viewing the messages and files a user has starred. | `stars.list` | `star_added`, `star_removed` |
| `stars:write` | User | Allows stars to be added or removed for a user. | `stars.add`, `stars.remove` | — |
| `todos:read` | User | Allows viewing the to-dos of a user. | `todos.list` | — |
| `todos:write` | User | Allows creating and updating a user's to-dos. | `todos.create`, `todos.update` | — |
| `tokens.basic` | User, Bot, Legacy Bot | Permits running methods that require no scope. | `migration.exchange` | — |
| `triggers:read` | Bot | Allows reading new Platform triggers. | `workflows.triggers.permissions.list` | — |
| `triggers:write` | Bot | Allows creating new Platform triggers. | `workflows.triggers.permissions.add`, `workflows.triggers.permissions.remove`, `workflows.triggers.permissions.set` | — |
| `workflows.templates:read` | Bot, User | Allows managing a Slack workflow template on a user's behalf. | — | — |
| `workflows.templates:write` | Bot, User | Allows writing a Slack workflow template on a user's behalf. | — | — |

## Related

- [Methods index](https://docs.slack.dev/reference/methods)
- [Events index](https://docs.slack.dev/reference/events)
