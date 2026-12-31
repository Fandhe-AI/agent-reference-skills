---
source: https://docs.slack.dev/reference/methods/apps.disconnectManager
---

# apps.disconnectManager

Releases a managed app from its manager app.

## Signature / Usage

```http
POST https://slack.com/api/apps.disconnectManager
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api apps.disconnectManager` |
| JavaScript (Bolt) | `app.client.apps.disconnectManager` |
| Python (Bolt) | `app.client.apps_disconnectManager` |
| Java (Bolt) | `app.client().appsDisconnectManager` |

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
| Bot token scopes | `app_configurations:write` |
| User token scopes | `app_configurations:write` |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 1: 1+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Manager app user or bot token; only apps it currently manages and that the token reaches: org or org-workspace tokens cover apps developed in the org, standalone workspace tokens only that workspace's apps. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `app_id` | string | yes | — | Managed app to disconnect. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `app_not_found` | The app is missing, deleted, or unreachable from the calling token; these are intentionally indistinguishable. |
| `app_not_managed` | No manager app currently manages the specified app. |
| `app_not_owned_by_manager_app` | Only currently managed apps can be disconnected, and the calling manager app doesn't manage this one. |
| `feature_not_enabled` | The manager app's home team does not have the bot token path enabled; call with the manager app's user token. |
| `invalid_app_id` | The supplied `app_id` is invalid. |
| `manager_app_not_found` | The token is not from a valid manager app. |

## Notes

- Part of Add to Slack. The app keeps working and its developer regains control of configuration and lifecycle, including distribution and Marketplace submission.
- Disconnect before deleting the manager app or removing its `app_configurations:write` scope: apps are not released automatically, and a deleted manager cannot release them.
- Re-adopt only with the same manager app via `apps.connectManager` with an owner's user token, while still eligible (not marked distributed, Marketplace-approved or published).
- Afterwards the app still shares your Web API and Events API rate limit bucket in its creation or connection org (separate bucket elsewhere), and API responses keep the original `manager_app_id`.
- A bot token works even if the installer of the manager app is gone, and unlike `apps.icon.set` or `apps.manifest.*`, the bot user need not be a collaborator; the caller only has to be the current manager.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [apps methods](./README.md)
- [Scopes](../../scopes/README.md)
