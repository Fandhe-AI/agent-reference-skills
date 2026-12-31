# methods

| Name | Description | Path |
| --- | --- | --- |
| admin.analytics | 9 methods: channels.activity, channels.metadata, getFile, members.activity, members.metadata, messages.activity, messages.metadata, slackbot.skills, slackbot.tools | [admin.analytics/README.md](./admin.analytics/README.md) |
| admin.apps | 18 methods: activities.list, approve, approved.list, clearResolution, config.lookup, config.set, mcp.servers.list, mcp.servers.permissions.list, mcp.servers.permissions.set, permissions.add, permissions.list, permissions.remove, permissions.set, requests.cancel, requests.list, restrict, restricted.list, uninstall | [admin.apps/README.md](./admin.apps/README.md) |
| admin.audit | 2 methods: anomaly.allow.getItem, anomaly.allow.updateItem | [admin.audit/README.md](./admin.audit/README.md) |
| admin.auth | 3 methods: policy.assignEntities, policy.getEntities, policy.removeEntities | [admin.auth/README.md](./admin.auth/README.md) |
| admin.barriers | 4 methods: create, delete, list, update | [admin.barriers/README.md](./admin.barriers/README.md) |
| admin.conversations | 31 methods: archive, bulkArchive, bulkDelete, bulkMove, bulkSetExcludeFromSlackAi, bulkSetProperties, convertToPrivate, convertToPublic, create, createForObjects, delete, disconnectShared, ekm.listOriginalConnectedChannelInfo, getConversationPrefs, getCustomRetention, getTeams, invite, kick, linkObjects, lookup, removeCustomRetention, rename, restrictAccess.addGroup, restrictAccess.listGroups, restrictAccess.removeGroup, search, setConversationPrefs, setCustomRetention, setTeams, unarchive, unlinkObjects | [admin.conversations/README.md](./admin.conversations/README.md) |
| admin.emoji | 5 methods: add, addAlias, list, remove, rename | [admin.emoji/README.md](./admin.emoji/README.md) |
| admin.functions | 3 methods: list, permissions.lookup, permissions.set | [admin.functions/README.md](./admin.functions/README.md) |
| admin.inviteRequests | 5 methods: approve, approved.list, denied.list, deny, list | [admin.inviteRequests/README.md](./admin.inviteRequests/README.md) |
| admin.roles | 3 methods: addAssignments, listAssignments, removeAssignments | [admin.roles/README.md](./admin.roles/README.md) |
| admin.slackbot | 4 methods: skills.list, skills.publish, skills.setAutoEnabled, skills.unpublish | [admin.slackbot/README.md](./admin.slackbot/README.md) |
| admin.teams | 10 methods: admins.list, create, list, owners.list, settings.info, settings.setDefaultChannels, settings.setDescription, settings.setDiscoverability, settings.setIcon, settings.setName | [admin.teams/README.md](./admin.teams/README.md) |
| admin.usergroups | 11 methods: addChannels, addTeams, addUsers, create, fetch, listChannels, removeChannels, removeTeams, removeUsers, update, uploadUsers | [admin.usergroups/README.md](./admin.usergroups/README.md) |
| admin.users | 20 methods: access.pause, access.resume, assign, deactivate, getExpiration, invite, list, remove, session.clearSettings, session.getSettings, session.invalidate, session.list, session.reset, session.resetBulk, session.setSettings, setAdmin, setExpiration, setOwner, setRegular, unsupportedVersions.export | [admin.users/README.md](./admin.users/README.md) |
| admin.workflows | 7 methods: collaborators.add, collaborators.remove, permissions.lookup, search, triggers.types.permissions.lookup, triggers.types.permissions.set, unpublish | [admin.workflows/README.md](./admin.workflows/README.md) |
| agents | 11 methods: conversations.archive, conversations.create, conversations.getCanvas, conversations.listViews, conversations.removeView, conversations.setCanvasContent, conversations.setCommands, conversations.setProperties, conversations.setView, sessions.rename, sessions.setStatus | [agents/README.md](./agents/README.md) |
| api | 1 methods: test | [api/README.md](./api/README.md) |
| apps | 32 methods: activities.list, auth.external.delete, auth.external.get, collaborators.add, collaborators.list, collaborators.remove, connectManager, connections.open, datastore.bulkDelete, datastore.bulkGet, datastore.bulkPut, datastore.count, datastore.delete, datastore.get, datastore.put, datastore.query, datastore.update, disconnectManager, event.authorizations.list, icon.set, managed.permissions.set, managed.teamAccess.revoke, managedInstall, manifest.create, manifest.delete, manifest.export, manifest.update, manifest.validate, uninstall, user.connection.bulkUpdate, user.connection.requestAuth, user.connection.update | [apps/README.md](./apps/README.md) |
| assistant | 5 methods: search.context, search.info, threads.setStatus, threads.setSuggestedPrompts, threads.setTitle | [assistant/README.md](./assistant/README.md) |
| auth | 3 methods: revoke, teams.list, test | [auth/README.md](./auth/README.md) |
| blocks | 1 methods: validate | [blocks/README.md](./blocks/README.md) |
| bookmarks | 4 methods: add, edit, list, remove | [bookmarks/README.md](./bookmarks/README.md) |
| bots | 1 methods: info | [bots/README.md](./bots/README.md) |
| calls | 6 methods: add, end, info, participants.add, participants.remove, update | [calls/README.md](./calls/README.md) |
| canvases | 7 methods: access.delete, access.set, create, delete, edit, getContent, sections.lookup | [canvases/README.md](./canvases/README.md) |
| chat | 13 methods: appendStream, delete, deleteScheduledMessage, getPermalink, meMessage, postEphemeral, postMessage, scheduleMessage, scheduledMessages.list, startStream, stopStream, unfurl, update | [chat/README.md](./chat/README.md) |
| conversations | 28 methods: acceptSharedInvite, approveSharedInvite, archive, canvases.create, close, create, declineSharedInvite, externalInvitePermissions.set, history, info, invite, inviteShared, join, kick, leave, list, listConnectInvites, mark, members, open, rename, replies, requestSharedInvite.approve, requestSharedInvite.deny, requestSharedInvite.list, setPurpose, setTopic, unarchive | [conversations/README.md](./conversations/README.md) |
| dialog | 1 methods: open | [dialog/README.md](./dialog/README.md) |
| dnd | 5 methods: endDnd, endSnooze, info, setSnooze, teamInfo | [dnd/README.md](./dnd/README.md) |
| emoji | 1 methods: list | [emoji/README.md](./emoji/README.md) |
| entity | 3 methods: acknowledgeCommentAction, presentComments, presentDetails | [entity/README.md](./entity/README.md) |
| files | 15 methods: comments.delete, completeUploadExternal, delete, getUploadURLExternal, info, list, remote.add, remote.info, remote.list, remote.remove, remote.share, remote.update, revokePublicURL, sharedPublicURL, upload | [files/README.md](./files/README.md) |
| functions | 8 methods: completeError, completeSuccess, distributions.permissions.add, distributions.permissions.list, distributions.permissions.remove, distributions.permissions.set, workflows.steps.list, workflows.steps.responses.export | [functions/README.md](./functions/README.md) |
| migration | 1 methods: exchange | [migration/README.md](./migration/README.md) |
| oauth | 6 methods: access, v2.access, v2.beginShortTokenRotation, v2.completeShortTokenRotation, v2.exchange, v2.user.access | [oauth/README.md](./oauth/README.md) |
| openid | 2 methods: connect.token, connect.userInfo | [openid/README.md](./openid/README.md) |
| pins | 3 methods: add, list, remove | [pins/README.md](./pins/README.md) |
| reactions | 4 methods: add, get, list, remove | [reactions/README.md](./reactions/README.md) |
| reminders | 5 methods: add, complete, delete, info, list | [reminders/README.md](./reminders/README.md) |
| rtm | 2 methods: connect, start | [rtm/README.md](./rtm/README.md) |
| search | 3 methods: all, files, messages | [search/README.md](./search/README.md) |
| slackLists | 12 methods: access.delete, access.set, create, download.get, download.start, items.create, items.delete, items.deleteMultiple, items.info, items.list, items.update, update | [slackLists/README.md](./slackLists/README.md) |
| slackbot | 18 methods: feedback.list, skillSets.create, skillSets.delete, skillSets.info, skillSets.items.add, skillSets.items.remove, skillSets.library.add, skillSets.library.remove, skillSets.list, skillSets.update, skills.create, skills.delete, skills.info, skills.library.add, skills.library.remove, skills.list, skills.update, traces.list | [slackbot/README.md](./slackbot/README.md) |
| stars | 3 methods: add, list, remove | [stars/README.md](./stars/README.md) |
| team | 9 methods: accessLogs, billableInfo, billing.info, externalTeams.disconnect, externalTeams.list, info, integrationLogs, preferences.list, profile.get | [team/README.md](./team/README.md) |
| todos | 3 methods: create, list, update | [todos/README.md](./todos/README.md) |
| tooling | 1 methods: tokens.rotate | [tooling/README.md](./tooling/README.md) |
| usergroups | 7 methods: create, disable, enable, list, update, users.list, users.update | [usergroups/README.md](./usergroups/README.md) |
| users | 13 methods: conversations, deletePhoto, discoverableContacts.lookup, getPresence, identity, info, list, lookupByEmail, profile.get, profile.set, setActive, setPhoto, setPresence | [users/README.md](./users/README.md) |
| views | 4 methods: open, publish, push, update | [views/README.md](./views/README.md) |
| workflows | 8 methods: featured.add, featured.list, featured.remove, featured.set, triggers.permissions.add, triggers.permissions.list, triggers.permissions.remove, triggers.permissions.set | [workflows/README.md](./workflows/README.md) |
