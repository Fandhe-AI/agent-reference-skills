---
source: https://docs.slack.dev/reference/methods/apps.collaborators.add
---

# apps.collaborators.add

Adds a collaborator to a managed app.

## Signature / Usage

```http
POST https://slack.com/api/apps.collaborators.add
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api apps.collaborators.add` |
| JavaScript (Bolt) | `app.client.apps.collaborators.add` |
| Python (Bolt) | `app.client.apps_collaborators_add` |
| Java (Bolt) | `app.client().appsCollaboratorsAdd` |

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
| Bot token scopes | — |
| User token scopes | `app_configurations:write` |
| Configuration token scopes | `app_configurations:write` |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded` |
| Rate limit | Tier 2: 20+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Manager app user token (only for apps it manages) or configuration token (skips that check; any app its user can manage). Example: `xxxx-xxxxxxxxx-xxxx`. |
| `app_id` | string | yes | — | App that receives the collaborator. |
| `user_id` | string | yes | — | User to add as collaborator. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `app_edit_disabled` | Editing this app is not possible. |
| `app_not_found` | The given app couldn't be located. |
| `app_not_owned_by_manager_app` | The calling manager app doesn't manage the specified app. |
| `cannot_add_collaborator` | The user couldn't be added as an app collaborator. |
| `user_already_collaborator` | The user already collaborates on this app. |
| `user_not_found` | The given user could not be located. |

## Notes

- Part of Add to Slack. Every collaborator is added as an owner; `user_id` may be a person or the manager app's bot user. Success returns just `ok`, so verify with `apps.collaborators.list`.
- Adding the manager bot user lets you manage the app with a bot token even after its creator is gone. Only a user token can do this, so use the creator's token right after creating the app.
- Rate limit: Tier 1 (about one request per minute) with a configuration token or Slack CLI; Tier 2 for other callers.
- A separate per-acting-user limit, counted over all their tokens and your managed apps, returns `ratelimited` with HTTP `429`; back off and retry.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [apps methods](./README.md)
- [Scopes](../../scopes/README.md)
