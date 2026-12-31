# events

| Name | Description | Path |
| --- | --- | --- |
| accounts_changed | Signals a change in which accounts a user is logged into. | [accounts_changed.md](./accounts_changed.md) |
| agent_session_stopped | Fires when a user presses the native stop button on an agent session. | [agent_session_stopped.md](./agent_session_stopped.md) |
| agent_session_title_changed | Fires when a user renames an agent session. | [agent_session_title_changed.md](./agent_session_title_changed.md) |
| app_context_changed | Reports that the context changed while an app was visible. | [app_context_changed.md](./app_context_changed.md) |
| app_deleted | Fires when an app is deleted from a team or organization it belongs to. | [app_deleted.md](./app_deleted.md) |
| app_home_opened | Fires when a user enters your app's App Home. | [app_home_opened.md](./app_home_opened.md) |
| app_installed | Fires when an app is installed on a team or organization. | [app_installed.md](./app_installed.md) |
| app_mention | Delivers only the messages that directly mention your app or bot user. | [app_mention.md](./app_mention.md) |
| app_rate_limited | Warns that your app's event subscriptions are being rate limited. | [app_rate_limited.md](./app_rate_limited.md) |
| app_requested | Fires when a user requests to install an app. | [app_requested.md](./app_requested.md) |
| app_uninstalled | Fires when your app is completely uninstalled. | [app_uninstalled.md](./app_uninstalled.md) |
| app_uninstalled_team | Fires when an app is uninstalled from a team or organization. | [app_uninstalled_team.md](./app_uninstalled_team.md) |
| assistant_thread_context_changed | Reports that the context changed while an AI assistant thread was visible. | [assistant_thread_context_changed.md](./assistant_thread_context_changed.md) |
| assistant_thread_started | Fires when a user starts a new AI assistant thread. | [assistant_thread_started.md](./assistant_thread_started.md) |
| bot_added | Reports that an integration bot user was added to the workspace. | [bot_added.md](./bot_added.md) |
| bot_changed | Reports that an integration bot user was updated. | [bot_changed.md](./bot_changed.md) |
| call_rejected | Fires when a user rejects a call. | [call_rejected.md](./call_rejected.md) |
| channel_archive | Reports that a channel was archived. | [channel_archive.md](./channel_archive.md) |
| channel_created | Reports that a new channel was created. | [channel_created.md](./channel_created.md) |
| channel_deleted | Reports that a channel was deleted. | [channel_deleted.md](./channel_deleted.md) |
| channel_history_changed | Reports bulk changes to a channel's message history. | [channel_history_changed.md](./channel_history_changed.md) |
| channel_id_changed | Reports that a channel was given a new ID. | [channel_id_changed.md](./channel_id_changed.md) |
| channel_joined | Tells a user's connections that the user joined a channel. | [channel_joined.md](./channel_joined.md) |
| channel_left | Tells a user's connections that the user left a channel. | [channel_left.md](./channel_left.md) |
| channel_marked | Reports that your read cursor in a channel moved. | [channel_marked.md](./channel_marked.md) |
| channel_rename | Reports that a channel was renamed. | [channel_rename.md](./channel_rename.md) |
| channel_shared | Reports that a channel is now shared with an external workspace. | [channel_shared.md](./channel_shared.md) |
| channel_unarchive | Reports that a channel was unarchived. | [channel_unarchive.md](./channel_unarchive.md) |
| channel_unshared | Reports that an external workspace was removed from a shared channel. | [channel_unshared.md](./channel_unshared.md) |
| commands_changed | Reports that a workspace slash command was added, removed or changed. | [commands_changed.md](./commands_changed.md) |
| dnd_updated | Reports a change to the current user's Do Not Disturb settings. | [dnd_updated.md](./dnd_updated.md) |
| dnd_updated_user | Reports a change to a workspace member's Do Not Disturb settings. | [dnd_updated_user.md](./dnd_updated_user.md) |
| email_domain_changed | Reports that the workspace's email domain settings changed. | [email_domain_changed.md](./email_domain_changed.md) |
| emoji_changed | Reports that the workspace's custom emoji were added, removed, renamed or updated. | [emoji_changed.md](./emoji_changed.md) |
| entity_comments_requested | Asks your app for comments when a user opens, refreshes or pages through the comments tab of a Work Object flexpane. | [entity_comments_requested.md](./entity_comments_requested.md) |
| entity_details_requested | Fires when a user clicks a Work Object unfurl or refreshes its flexpane. | [entity_details_requested.md](./entity_details_requested.md) |
| external_org_migration_finished | Reports that an external workspace completed its migration to an Enterprise organization. | [external_org_migration_finished.md](./external_org_migration_finished.md) |
| external_org_migration_started | Reports that an external workspace began migrating to an Enterprise organization. | [external_org_migration_started.md](./external_org_migration_started.md) |
| file_change | Reports that some property of a file changed. | [file_change.md](./file_change.md) |
| file_created | Reports that a user uploaded a file to Slack. | [file_created.md](./file_created.md) |
| file_deleted | Reports that a file was deleted. | [file_deleted.md](./file_deleted.md) |
| file_public | Reports that a file was made public. | [file_public.md](./file_public.md) |
| file_shared | Reports that a file was shared. | [file_shared.md](./file_shared.md) |
| file_unshared | Reports that a file was unshared. | [file_unshared.md](./file_unshared.md) |
| function_executed | Fires when a custom function from your app runs as a step in a workflow. | [function_executed.md](./function_executed.md) |
| goodbye | Signals that the server expects to close the connection soon. | [goodbye.md](./goodbye.md) |
| grid_migration_finished | Reports that a workspace with your app installed completed migration to an Enterprise organization. | [grid_migration_finished.md](./grid_migration_finished.md) |
| grid_migration_started | Reports that a workspace with your app installed began migrating to an Enterprise organization. | [grid_migration_started.md](./grid_migration_started.md) |
| group_archive | Reports that a private channel was archived. | [group_archive.md](./group_archive.md) |
| group_close | Reports that you closed a private channel. | [group_close.md](./group_close.md) |
| group_deleted | Reports that a private channel was deleted. | [group_deleted.md](./group_deleted.md) |
| group_history_changed | Reports bulk changes to a private channel's message history. | [group_history_changed.md](./group_history_changed.md) |
| group_joined | Tells a user's connections that the user joined a private channel. | [group_joined.md](./group_joined.md) |
| group_left | Tells a user's connections that the user left a private channel. | [group_left.md](./group_left.md) |
| group_marked | Fires when a user moves their read cursor in a private channel, reaching all of that user's open connections. | [group_marked.md](./group_marked.md) |
| group_open | Fires on all of a user's connections when that user opens a group DM (`mpim`). | [group_open.md](./group_open.md) |
| group_rename | Notifies every member connection that a private channel was renamed. | [group_rename.md](./group_rename.md) |
| group_unarchive | Notifies every member connection that a private channel was unarchived. | [group_unarchive.md](./group_unarchive.md) |
| hello | Sent once a connection to the message server opens successfully. | [hello.md](./hello.md) |
| im_close | Fires on all of a user's connections when that user closes a direct message channel. | [im_close.md](./im_close.md) |
| im_created | Fires on all of a user's connections when a new DM channel that includes them is created. | [im_created.md](./im_created.md) |
| im_history_changed | Tells all clients in a DM channel that its history was changed in bulk. | [im_history_changed.md](./im_history_changed.md) |
| im_marked | Fires when a user moves their read cursor in a DM, reaching all of that user's open connections. | [im_marked.md](./im_marked.md) |
| im_open | Fires on all of a user's connections when that user opens a direct message channel. | [im_open.md](./im_open.md) |
| invite_requested | Fires when a user requests an invite. | [invite_requested.md](./invite_requested.md) |
| link_shared | Fires when a link matching one of your app's registered URL domains is typed or posted. | [link_shared.md](./link_shared.md) |
| managed_app_deleted | Tells a manager app that an app it manages was deleted, so it can clean up related resources. | [managed_app_deleted.md](./managed_app_deleted.md) |
| manual_presence_change | Fires on all of a user's connections when that user changes their presence manually. | [manual_presence_change.md](./manual_presence_change.md) |
| member_joined_channel | Fires when a user joins a public channel, private channel or MPDM; two-person DMs are excluded. | [member_joined_channel.md](./member_joined_channel.md) |
| member_left_channel | Fires when a user leaves a public or private channel. | [member_left_channel.md](./member_left_channel.md) |
| message-subtypes-channel | Subtypes of the message event: channel_archive, channel_convert_to_private, channel_convert_to_public, channel_join, channel_leave, channel_name, channel_posting_permissions, channel_purpose, channel_topic, channel_unarchive, ekm_access_denied, group_archive, group_join, group_leave, group_name, group_purpose, group_topic, group_unarchive | [message-subtypes-channel.md](./message-subtypes-channel.md) |
