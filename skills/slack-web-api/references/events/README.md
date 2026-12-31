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
| message | A message sent to a conversation; also the object returned by `conversations.history`. | [message.md](./message.md) |
| message-subtypes-channel | Subtypes of the message event: channel_archive, channel_convert_to_private, channel_convert_to_public, channel_join, channel_leave, channel_name, channel_posting_permissions, channel_purpose, channel_topic, channel_unarchive, ekm_access_denied, group_archive, group_join, group_leave, group_name, group_purpose, group_topic, group_unarchive | [message-subtypes-channel.md](./message-subtypes-channel.md) |
| message-subtypes-content | Subtypes of the message event: assistant_app_thread, bot_message, document_mention, file_mention, file_share, me_message, message_changed, message_deleted, message_replied, pinned_item, reminder_add, reply_broadcast, thread_broadcast, unpinned_item | [message-subtypes-content.md](./message-subtypes-content.md) |
| message.app_home | Fires when a user messages an app through the DM-like App Home interface. | [message.app_home.md](./message.app_home.md) |
| message.channels | Fires when a message is posted to a public channel. | [message.channels.md](./message.channels.md) |
| message.groups | Fires when a message is posted to a private channel. | [message.groups.md](./message.groups.md) |
| message.im | Fires when a message is posted in a direct message channel. | [message.im.md](./message.im.md) |
| message.mpim | Fires when a message is posted in a group DM (multiparty direct message). | [message.mpim.md](./message.mpim.md) |
| message.session | Fires when a message is posted in a code channel; messages from other channels are not delivered by this subscription. | [message.session.md](./message.session.md) |
| message_metadata_deleted | The metadata attached to a message was deleted. | [message_metadata_deleted.md](./message_metadata_deleted.md) |
| message_metadata_posted | A message carrying metadata was sent in Slack. | [message_metadata_posted.md](./message_metadata_posted.md) |
| message_metadata_updated | The metadata on a message was modified. | [message_metadata_updated.md](./message_metadata_updated.md) |
| pin_added | An item was pinned to a channel. | [pin_added.md](./pin_added.md) |
| pin_removed | An item was unpinned from a channel. | [pin_removed.md](./pin_removed.md) |
| pref_change | A user preference of yours was changed. | [pref_change.md](./pref_change.md) |
| presence_change | A member's presence status changed. | [presence_change.md](./presence_change.md) |
| presence_query | Asks the message server for the current presence of a list of users. | [presence_query.md](./presence_query.md) |
| presence_sub | Subscribes your connection to presence events for chosen users. | [presence_sub.md](./presence_sub.md) |
| reaction_added | A member reacted to an item with an emoji. | [reaction_added.md](./reaction_added.md) |
| reaction_removed | A member took back an emoji reaction. | [reaction_removed.md](./reaction_removed.md) |
| reconnect_url | Experimental event that is currently unsupported. | [reconnect_url.md](./reconnect_url.md) |
| shared_channel_invite_accepted | An invitation to a shared channel was accepted. | [shared_channel_invite_accepted.md](./shared_channel_invite_accepted.md) |
| shared_channel_invite_approved | An invitation to a shared channel was approved. | [shared_channel_invite_approved.md](./shared_channel_invite_approved.md) |
| shared_channel_invite_declined | An invitation to a shared channel was declined. | [shared_channel_invite_declined.md](./shared_channel_invite_declined.md) |
| shared_channel_invite_received | A Slack user was sent an invitation to a shared channel. | [shared_channel_invite_received.md](./shared_channel_invite_received.md) |
| shared_channel_invite_requested | Someone requested a shared channel invitation. | [shared_channel_invite_requested.md](./shared_channel_invite_requested.md) |
| star_added | A member starred an item or saved it for later. | [star_added.md](./star_added.md) |
| star_removed | A member unstarred an item or removed it from saved for later. | [star_removed.md](./star_removed.md) |
| subteam_created | A new User Group was created in the workspace. | [subteam_created.md](./subteam_created.md) |
| subteam_members_changed | Users were added to or removed from an existing User Group. | [subteam_members_changed.md](./subteam_members_changed.md) |
| subteam_self_added | You were added to an existing User Group. | [subteam_self_added.md](./subteam_self_added.md) |
| subteam_self_removed | You were removed from an existing User Group. | [subteam_self_removed.md](./subteam_self_removed.md) |
| subteam_updated | An existing User Group's details or membership changed. | [subteam_updated.md](./subteam_updated.md) |
| team_access_granted | Your org app was given access to a set of workspaces. | [team_access_granted.md](./team_access_granted.md) |
| team_access_revoked | Your org app lost access to a set of workspaces. | [team_access_revoked.md](./team_access_revoked.md) |
| team_domain_change | The workspace's domain was changed. | [team_domain_change.md](./team_domain_change.md) |
| team_join | Someone new joined the workspace. | [team_join.md](./team_join.md) |
| team_migration_started | The workspace is about to move to a different server. | [team_migration_started.md](./team_migration_started.md) |
| team_plan_change | The workspace's billing plan changed. | [team_plan_change.md](./team_plan_change.md) |
| team_pref_change | A workspace preference was changed. | [team_pref_change.md](./team_pref_change.md) |
| team_profile_change | A Workspace Admin updated the profile field definitions. | [team_profile_change.md](./team_profile_change.md) |
| team_profile_delete | A Workspace Admin deleted profile field definitions. | [team_profile_delete.md](./team_profile_delete.md) |
| team_profile_reorder | A Workspace Admin changed the order of the profile field definitions. | [team_profile_reorder.md](./team_profile_reorder.md) |
| team_rename | An admin changed the workspace name. | [team_rename.md](./team_rename.md) |
| tokens_revoked | Some of your app's API tokens were revoked. | [tokens_revoked.md](./tokens_revoked.md) |
| url_verification | Challenge request that verifies ownership of an Events API Request URL. | [url_verification.md](./url_verification.md) |
| user_change | A member's profile or other data was updated. | [user_change.md](./user_change.md) |
| user_connection | A user asked to connect or disconnect their account with your app. | [user_connection.md](./user_connection.md) |
| user_connection_status_requested | Slack asks your app whether a given user is connected to it. | [user_connection_status_requested.md](./user_connection_status_requested.md) |
| user_guest_status_changed | A user's guest status was changed. | [user_guest_status_changed.md](./user_guest_status_changed.md) |
| user_huddle_changed | A user's huddle status changed. | [user_huddle_changed.md](./user_huddle_changed.md) |
| user_profile_changed | A user's profile was updated. | [user_profile_changed.md](./user_profile_changed.md) |
| user_status_changed | A user's status was updated. | [user_status_changed.md](./user_status_changed.md) |
| user_typing | Someone in a channel is typing a message. | [user_typing.md](./user_typing.md) |
