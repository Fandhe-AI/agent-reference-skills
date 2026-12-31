# apps methods

| Name | Description | Path |
| --- | --- | --- |
| apps.activities.list | Returns the logs of a given app. | [apps.activities.list.md](./apps.activities.list.md) |
| apps.auth.external.delete | Deletes external auth tokens on Slack's side only. | [apps.auth.external.delete.md](./apps.auth.external.delete.md) |
| apps.auth.external.get | Retrieves the access token that corresponds to a token ID. | [apps.auth.external.get.md](./apps.auth.external.get.md) |
| apps.collaborators.add | Adds a collaborator to a managed app. | [apps.collaborators.add.md](./apps.collaborators.add.md) |
| apps.collaborators.list | Lists the collaborators of a managed app, page by page. | [apps.collaborators.list.md](./apps.collaborators.list.md) |
| apps.collaborators.remove | Removes a collaborator from a managed app. | [apps.collaborators.remove.md](./apps.collaborators.remove.md) |
| apps.connectManager | Connects an existing app to the calling manager app so that it can configure the app from then on. | [apps.connectManager.md](./apps.connectManager.md) |
| apps.connections.open | Returns a temporary WebSocket URL for receiving events and interactive payloads via Socket Mode. | [apps.connections.open.md](./apps.connections.open.md) |
| apps.datastore.bulkDelete | Deletes multiple datastore items in one call. | [apps.datastore.bulkDelete.md](./apps.datastore.bulkDelete.md) |
| apps.datastore.bulkGet | Fetches multiple datastore items in one call. | [apps.datastore.bulkGet.md](./apps.datastore.bulkGet.md) |
| apps.datastore.bulkPut | Creates or replaces multiple datastore items in one call. | [apps.datastore.bulkPut.md](./apps.datastore.bulkPut.md) |
| apps.datastore.count | Counts the datastore items matching a query. | [apps.datastore.count.md](./apps.datastore.count.md) |
| apps.datastore.delete | Deletes a single datastore item. | [apps.datastore.delete.md](./apps.datastore.delete.md) |
| apps.datastore.get | Fetches a single datastore item. | [apps.datastore.get.md](./apps.datastore.get.md) |
| apps.datastore.put | Creates a datastore item or replaces an existing one. | [apps.datastore.put.md](./apps.datastore.put.md) |
| apps.datastore.query | Queries a datastore and returns matching items. | [apps.datastore.query.md](./apps.datastore.query.md) |
| apps.datastore.update | Updates attributes of a datastore item, creating the item if it is absent. | [apps.datastore.update.md](./apps.datastore.update.md) |
| apps.disconnectManager | Releases a managed app from its manager app. | [apps.disconnectManager.md](./apps.disconnectManager.md) |
| apps.event.authorizations.list | Lists the authorizations (app installations) that can see the event identified by an event context. | [apps.event.authorizations.list.md](./apps.event.authorizations.list.md) |
| apps.icon.set | Sets an app's icon. | [apps.icon.set.md](./apps.icon.set.md) |
| apps.managed.permissions.set | Controls who can interact with a managed app. | [apps.managed.permissions.set.md](./apps.managed.permissions.set.md) |
| apps.managed.teamAccess.revoke | Removes a managed app's access to chosen workspaces while leaving its org install in place. | [apps.managed.teamAccess.revoke.md](./apps.managed.teamAccess.revoke.md) |
| apps.managedInstall | Installs a managed app for a manager app without the user going through OAuth; success returns the app's tokens. | [apps.managedInstall.md](./apps.managedInstall.md) |
| apps.manifest.create | Creates an app from an app manifest. | [apps.manifest.create.md](./apps.manifest.create.md) |
| apps.manifest.delete | Permanently deletes an app that was created through app manifests. | [apps.manifest.delete.md](./apps.manifest.delete.md) |
| apps.manifest.export | Exports the manifest of an existing app. | [apps.manifest.export.md](./apps.manifest.export.md) |
| apps.manifest.update | Updates an existing app from an app manifest. | [apps.manifest.update.md](./apps.manifest.update.md) |
| apps.manifest.validate | Validates an app manifest. | [apps.manifest.validate.md](./apps.manifest.validate.md) |
| apps.uninstall | Uninstalls your app from a workspace. | [apps.uninstall.md](./apps.uninstall.md) |
| apps.user.connection.bulkUpdate | Sets the connection status between an app and many users in a single call. | [apps.user.connection.bulkUpdate.md](./apps.user.connection.bulkUpdate.md) |
| apps.user.connection.requestAuth | Opens or updates the calling app's standardized authentication modal. | [apps.user.connection.requestAuth.md](./apps.user.connection.requestAuth.md) |
| apps.user.connection.update | Sets the connection status between a user and an app. | [apps.user.connection.update.md](./apps.user.connection.update.md) |
