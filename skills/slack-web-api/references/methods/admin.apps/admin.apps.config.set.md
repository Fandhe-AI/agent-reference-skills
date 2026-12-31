---
source: https://docs.slack.dev/reference/methods/admin.apps.config.set
---

# admin.apps.config.set

Sets the app configuration for a connector.

## Signature / Usage

```http
POST https://slack.com/api/admin.apps.config.set
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.apps.config.set` |
| JavaScript (Bolt) | `app.client.admin.apps.config.set` |
| Python (Bolt) | `app.client.admin_apps_config_set` |
| Java (Bolt) | `app.client().adminAppsConfigSet` |

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | — |
| User token scopes | `admin.apps:write` |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 3: 50+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `app_id` | — | yes | — | Encoded ID of the app to configure. Example: `A12345`. |
| `workflow_auth_strategy` | string | no | — | Workflow auth permission: `builder_choice` or `end_user_only`. Values: `builder_choice`, `end_user_only`. |
| `rich_link_preview_type` | string | no | — | App-level override for rich link preview; unsupported on free teams. Values: `all_details`, `limited_details`, `no_preview`, `default_to_global_setting`. |
| `domain_restrictions` | object | no | — | Object with `urls` and `emails` string arrays giving the URLs and emails allowed for connector authorization. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `access_denied` | This actor can't access permissions on this resource. |
| `invalid_app` | The app is invalid. |
| `invalid_domains` | One or more of the URLs or emails are invalid. |
| `invalid_workflow_auth_strategy` | The workflow auth strategy is not valid. |
| `no_domains_provided` | If the argument is populated, it needs at least one allowed domain. |
| `restricted_plan_level` | This team does not support the supplied parameter. |
| `too_many_domains_provided` | Each type of domain is limited to 50 entries. |
| `unknown_method` | No such API method. |
| `url_restriction_not_supported` | This app does not support URL restriction. |

## Notes

- Configures domain restrictions (email, instance URL), auth permissions and the rich link preview override for a single app ID.
- `rich_link_preview_type` accepts `all_details`, `limited_details`, `no_preview` or `default_to_global_setting`; not supported for free teams.
- An admin app that approves or restricts installs org-wide disables the UI-based process and solely manages apps.
- A `—` in the Type column means the official page lists no type.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.apps methods](./README.md)
- [Scopes](../../scopes/README.md)
