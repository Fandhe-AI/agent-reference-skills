---
source: https://docs.slack.dev/reference/methods/apps.managed.permissions.set
---

# apps.managed.permissions.set

Controls who can interact with a managed app.

## Signature / Usage

```http
POST https://slack.com/api/apps.managed.permissions.set
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api apps.managed.permissions.set` |
| JavaScript (Bolt) | `app.client.apps.managed.permissions.set` |
| Python (Bolt) | `app.client.apps_managed_permissions_set` |
| Java (Bolt) | `app.client().appsManagedPermissionsSet` |

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | `app_configurations:write` |
| User token scopes | `app_configurations:write` |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 2: 20+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Manager app user or bot token; either works only for apps it manages. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `app_id` | — | yes | — | Encoded ID of the managed app. |
| `permissions` | string | yes | — | `everyone` (all members), `app_owner` (the owner only) or `specific_users` (only those in `user_ids` and `usergroup_ids`). Values: `everyone`, `app_owner`, `specific_users`. Example: `everyone`. |
| `user_ids` | array | no | — | Allowed members, only with `specific_users`: pass `user_ids`, `usergroup_ids` or both. The owner is excluded unless listed; both lists together hold at most 200 entries. Example: `["U00000001", "U00000002"]`. |
| `usergroup_ids` | array | no | — | Allowed user groups (org-level or IdP-synced, in the app's org), only with `specific_users`, with or instead of `user_ids`, Enterprise orgs only. Max 200. Example: `["S00000001", "S00000002"]`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `access_denied` | The token wasn't issued to a manager app eligible for configuring managed apps. |
| `acl_already_set` | The app already has other permissions (such as admin-set ones), which this method never alters, so nothing changed; a call matching the stored permissions exactly returns ok. |
| `app_acl_write_failed` | A temporary database error stopped the permission change from saving; nothing was applied, so retry. |
| `app_not_found` | The app is nonexistent, deleted, or outside the token's organization. |
| `app_not_managed` | No manager app currently manages the specified app. |
| `app_not_owned_by_manager_app` | Permissions can be set only for apps the manager app currently manages (created by it or connected via `apps.connectManager`). |
| `app_owner_not_found` | `app_owner` can't be applied because the app's owner couldn't be resolved. |
| `enterprise_only_feature` | Configuring who can interact with an app requires Enterprise Grid; upgrade the app's org to use app permissions. |
| `feature_not_enabled` | Three possible causes: the manager app's org does not have the method, bot tokens are not allowed on it, or the org cannot use `permissions` set to `specific_users` yet. |
| `internal_error` | Permissions are unchanged because the app's current installations could not be determined; retry. |
| `invalid_auth` | The authorization token is invalid. |
| `manager_app_not_eligible` | The token's manager app may not configure app permissions, e.g. because `app_configurations:write` is no longer in its configuration. |
| `named_entities_not_allowed` | `user_ids`/`usergroup_ids` are accepted only when permissions is `specific_users`, and `usergroup_ids` only for apps in an Enterprise org. |
| `named_entities_read_untrustworthy` | No change was applied because the app's current member list could not be read reliably; retry. |
| `named_entities_required` | With permissions set to `specific_users`, `user_ids` or `usergroup_ids` must contain entries. |
| `readback_failed` | Permissions were saved but could not be read back; call again to see the current values. |
| `too_many_named_entities` | `user_ids` and `usergroup_ids` combined exceed 200 entries. |
| `user_not_found` | Some `user_ids` are not active members visible to the caller in the app's organization (any org workspace counts). Retries are rechecked, so a user deactivated since the first call causes this error instead of ok. |
| `usergroup_not_found` | Some `usergroup_ids` are not active org-level or IdP-synced user groups in the app's organization. Retries are rechecked, so a group deleted since the first call causes this error instead of ok. |

## Notes

- Enterprise orgs only for now; elsewhere returns `enterprise_only_feature`.
- Call after `apps.manifest.create` and before installation. On an app that is already installed nothing changes, and the current permissions are returned.
- `specific_users` is not yet available in Enterprise sandbox orgs or GovSlack (`feature_not_enabled`).
- The manager app can set permissions just once; admins own them afterwards. Repeating identical values returns `ok` (safe after a timeout), while different values return `acl_already_set` and change nothing.
- A `—` in the Type column means the official page lists no type.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [apps methods](./README.md)
- [Scopes](../../scopes/README.md)
