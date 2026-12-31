---
source: https://docs.slack.dev/reference/methods/apps.collaborators.remove
---

# apps.collaborators.remove

Removes a collaborator from a managed app.

## Signature / Usage

```http
POST https://slack.com/api/apps.collaborators.remove
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api apps.collaborators.remove` |
| JavaScript (Bolt) | `app.client.apps.collaborators.remove` |
| Python (Bolt) | `app.client.apps_collaborators_remove` |
| Java (Bolt) | `app.client().appsCollaboratorsRemove` |

Example success response:

```json
{
  "ok": true,
  "warnings": [
    "Remember to rotate any secrets including app-level tokens that the removed app collaborator may have had access to"
  ]
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | — |
| User token scopes | `app_configurations:write` |
| Configuration token scopes | `app_configurations:write` |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded` |
| Rate limit | Tier 1: 1+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Manager app user token (only for apps it manages) or configuration token (skips that check; any app its user can manage). Example: `xxxx-xxxxxxxxx-xxxx`. |
| `app_id` | string | yes | — | App the user collaborates on. |
| `user_id` | string | yes | — | Collaborator user to remove. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `app_not_found` | The given app couldn't be located. |
| `app_not_owned_by_manager_app` | The calling manager app doesn't manage the specified app. |
| `cannot_abandon_app` | Removing the last collaborator isn't allowed. |
| `cannot_remove_collaborator` | The user can't remove the collaborator. |
| `cannot_remove_manager_app_bot` | While managed, the app's bot user can be removed only by its manager app; other callers (e.g. a configuration token) get this error. |
| `cannot_remove_owner` | The given user can't be removed. |
| `user_not_found` | The given user could not be located. |

## Notes

- Part of Add to Slack. Removing the last owner-level collaborator fails with `cannot_abandon_app`.
- While managed, only the manager app may remove its own bot user; others get `cannot_remove_manager_app_bot`.
- After `apps.disconnectManager`, the manager's calls return `app_not_owned_by_manager_app`; an app owner then has to remove the bot user from the Collaborators page in app settings.
- Success always includes a non-empty `warnings` array of plain strings (not objects as in `apps.manifest.validate`), reminding you to rotate secrets the removed user could access, including app-level tokens. It does not signal a failure.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [apps methods](./README.md)
- [Scopes](../../scopes/README.md)
