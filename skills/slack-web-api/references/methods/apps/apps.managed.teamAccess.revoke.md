---
source: https://docs.slack.dev/reference/methods/apps.managed.teamAccess.revoke
---

# apps.managed.teamAccess.revoke

Removes a managed app's access to chosen workspaces while leaving its org install in place.

## Signature / Usage

```http
POST https://slack.com/api/apps.managed.teamAccess.revoke
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api apps.managed.teamAccess.revoke` |
| JavaScript (Bolt) | `app.client.apps.managed.teamAccess.revoke` |
| Python (Bolt) | `app.client.apps_managed_teamAccess_revoke` |
| Java (Bolt) | `app.client().appsManagedTeamAccessRevoke` |

Example success response:

```json
{
  "ok": true
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | `managed_apps:install` |
| User token scopes | `managed_apps:install` |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 2: 20+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Org-level user or bot token issued to the manager app. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `app_id` | string | yes | — | Encoded ID of an app the calling manager manages. |
| `team_ids` | array | yes | — | 1 to 100 workspace IDs. Enterprise IDs are rejected, so this cannot revoke the whole org or clear the org install or future-workspace grant setting. Ungranted workspaces are ignored, making resends safe. Example: `['T00000001', 'T00000002']`. |
| `exclude_future_workspaces` | boolean | no | — | `true` also stops auto-granting on later-created workspaces (set by an org-wide `apps.managedInstall`; revoking alone leaves it, so the app returns on the next new workspace). Cleared before any grant removal, so a failed request leaves grants intact and can be retried. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `app_not_org_aware` | The app isn't org-ready, hence there are no per-workspace grants to revoke. |
| `app_not_org_installed` | Without an org install, the app has no per-workspace grants that could be revoked. |
| `app_not_owned_by_manager_app` | The calling manager app doesn't manage this app; workspace access can only be revoked on managed apps. |
| `internal_error` | The app's org installation could not be read, so whether grants need revoking is unknown; retrying is safe. |
| `invalid_app_id` | The `app_id` does not refer to a valid app. |
| `invalid_arguments` | Validation failed, most often because `team_ids` is empty, exceeds 100 entries or has a non-workspace ID. |
| `manager_app_not_eligible` | This manager app does not qualify to manage app installations. |
| `manager_app_outside_org` | The token is for a different org; except for Add to Slack partners, a manager app can revoke workspace access only in its development org. |
| `restricted_action` | A workspace in `team_ids` is outside the token's org. |
| `revoke_failed` | Revoking the workspace grants failed; retrying is safe because revocation is idempotent and workspaces without a grant are ignored. |
| `team_not_found` | A workspace in `team_ids` is missing or deleted. |

## Notes

- Part of Add to Slack; inverse of `team_ids` on `apps.managedInstall`. Needs an org-level token but no admin scope. Only managed apps, within the manager's own org unless it is an Add to Slack partner. Workspace-level installs return `app_not_org_installed`.
- Removes each named workspace's grant, bot user and workspace tokens. Keeps the org install, its scopes and tokens, other grants, configuration and collaborators. Revoking everything does not uninstall; use `apps.manifest.delete` for that.
- Future workspaces are still auto-granted after an org-wide install unless `exclude_future_workspaces: true`.
- Idempotent: ungranted workspaces are ignored, and `ok` means none named still has a grant (not which were removed). Grants are deleted during the call; bot, token and event cleanup finishes shortly after.
- Rate limits count calls, not workspaces. A per-acting-user limit across all their tokens also returns `ratelimited` with HTTP `429`. A bot token works even if the authorizer is deactivated, and unlike `apps.managedInstall` the caller need not be a workspace member (workspaces must be in the token's org).
- The app gets `app_uninstalled` per workspace and `team_access_revoked` at org level if subscribed; the manager gets no event. Removals are audit-logged, but org admins are not notified.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [apps methods](./README.md)
- [Scopes](../../scopes/README.md)
