---
source: https://docs.slack.dev/reference/methods/apps.connectManager
---

# apps.connectManager

Connects an existing app to the calling manager app so that it can configure the app from then on.

## Signature / Usage

```http
POST https://slack.com/api/apps.connectManager
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api apps.connectManager` |
| JavaScript (Bolt) | `app.client.apps.connectManager` |
| Python (Bolt) | `app.client.apps_connectManager` |
| Java (Bolt) | `app.client().appsConnectManager` |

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
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 1: 1+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Manager app user token of an owner of `app_id`, on the manager app's org (or its standalone workspace). An org or org-workspace token reaches any app developed in the org; a standalone workspace token only apps developed there. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `app_id` | string | yes | — | App to connect to the calling manager app. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `app_already_managed` | The calling manager app already manages the specified app. |
| `app_managed_by_other_manager_app` | A different manager app created or currently manages the app; an app can only connect to the manager app it already belongs to. |
| `app_not_eligible` | A manager app can't manage this app; see the eligibility section of `apps.connectManager` for qualifying apps. |
| `app_not_found` | The app is missing, deleted, unreachable from the token, or not owned by the calling user; these are intentionally indistinguishable. |
| `invalid_app_id` | The supplied `app_id` is invalid. |
| `invalid_manager_app` | The caller is not a valid manager app. |
| `managed_app_limit_reached` | The calling manager app is already at the org's maximum number of managed apps. |
| `manager_app_not_found` | The calling token is not associated with any app. |
| `manager_app_outside_org` | The token is for a different org; a manager app can connect apps only in the org where it was developed. |
| `no_permission` | The caller may not connect this app; guests cannot connect apps to a manager app. |

## Notes

- User tokens only, from an owner collaborator; admin roles do not substitute and guests are barred. Unreachable or unowned apps all give `app_not_found`; a token from another org gives `manager_app_outside_org`.
- Grants full control: rewrite the manifest (scopes, events) or delete the app, set its icon, manage collaborators, install, revoke workspace access and hide credentials from its developers. Get owner consent covering this. Marketplace distribution is blocked until disconnect. Rate limit buckets become shared, and stay shared after disconnecting in the org where the app was connected.
- `app_not_eligible`: Slack-hosted (CLI, Workflow Builder, Salesforce agent), Salesforce-defined, legacy, beta, publicly distributed or Marketplace, Slack-internal, Slack-managed agents, manager apps (incl. yours), or apps with `app_configurations:read`, `app_configurations:write` or `managed_apps:install`.
- AI assistant apps and privately distributed org-ready apps can be eligible. The manager is recorded once and never reassigned (`app_managed_by_other_manager_app`), but you may re-adopt an app you disconnected while eligible. `app_already_managed` can be treated as success, so retries are safe.
- Connected apps count toward the limit of 10,000 active managed apps per manager app per org. Tier 1 allows about one request per minute and there is no batch form; for bulk adoption ask Slack (or your Slack Partnerships contact) for a higher limit first.
- Connections are audit-logged under the consenting user (re-adoption also records the previous manager app ID). Neither app gets an event, so rely on the response.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [apps methods](./README.md)
- [Scopes](../../scopes/README.md)
