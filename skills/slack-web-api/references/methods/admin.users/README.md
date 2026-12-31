# admin.users methods

| Name | Description | Path |
| --- | --- | --- |
| admin.users.access.pause | Pauses organization-wide access for up to 1,000 frontline members. Success only means the request was queued, not completed. | [admin.users.access.pause.md](./admin.users.access.pause.md) |
| admin.users.access.resume | Restores organization-wide access for up to 1,000 frontline members. Success only means the request was queued, not completed. | [admin.users.access.resume.md](./admin.users.access.resume.md) |
| admin.users.assign | Assigns an Enterprise user to a workspace. | [admin.users.assign.md](./admin.users.assign.md) |
| admin.users.deactivate | Deactivates a user in an Enterprise organization and in all of its workspaces. | [admin.users.deactivate.md](./admin.users.deactivate.md) |
| admin.users.getExpiration | Returns when a guest account expires. | [admin.users.getExpiration.md](./admin.users.getExpiration.md) |
| admin.users.invite | Invites a person to a workspace. | [admin.users.invite.md](./admin.users.invite.md) |
| admin.users.list | Returns the users of a workspace. | [admin.users.list.md](./admin.users.list.md) |
| admin.users.remove | Removes a user from a workspace. | [admin.users.remove.md](./admin.users.remove.md) |
| admin.users.session.clearSettings | Clears user-specific session settings (session duration and client-close behavior) for a list of users. | [admin.users.session.clearSettings.md](./admin.users.session.clearSettings.md) |
| admin.users.session.getSettings | Returns user-specific session settings for the given users: maximum session duration and whether closing the client ends the session. | [admin.users.session.getSettings.md](./admin.users.session.getSettings.md) |
| admin.users.session.invalidate | Revokes one session of a user on a workspace, forcing a new login. | [admin.users.session.invalidate.md](./admin.users.session.invalidate.md) |
| admin.users.session.list | Lists active login sessions in an organization. | [admin.users.session.list.md](./admin.users.session.list.md) |
| admin.users.session.reset | Wipes a user's valid sessions on all devices, leaving them signed out. | [admin.users.session.reset.md](./admin.users.session.reset.md) |
| admin.users.session.resetBulk | Queues an asynchronous job that wipes all valid sessions on every device for a list of users. | [admin.users.session.resetBulk.md](./admin.users.session.resetBulk.md) |
| admin.users.session.setSettings | Sets user-level session settings (session duration and client-close behavior) for one or more users. | [admin.users.session.setSettings.md](./admin.users.session.setSettings.md) |
| admin.users.setAdmin | Promotes an existing regular user or owner to workspace or org admin. | [admin.users.setAdmin.md](./admin.users.setAdmin.md) |
| admin.users.setExpiration | Sets an expiration time for a guest user. | [admin.users.setExpiration.md](./admin.users.setExpiration.md) |
| admin.users.setOwner | Promotes an existing regular user or admin to workspace or org owner. | [admin.users.setOwner.md](./admin.users.setOwner.md) |
| admin.users.setRegular | Changes an existing guest, admin or owner into a regular user. | [admin.users.setRegular.md](./admin.users.setRegular.md) |
| admin.users.unsupportedVersions.export | Requests an export, as a zipped CSV file, of workspace members who use unsupported software. | [admin.users.unsupportedVersions.export.md](./admin.users.unsupportedVersions.export.md) |
