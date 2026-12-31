---
source: https://docs.slack.dev/reference/app-manifest
---

# Manifest reference: metadata, listing, display, settings, compliance

Fields for `_metadata`, `app_directory`, `display_information`, `settings` and `compliance`. All fields apply to manifest v1 and v2.

## Signature / Usage

```json
{
  "_metadata": {
    "major_version": 2,
    "minor_version": 1
  },
  "display_information": {
    "name": "The Very Fantastic Name of Your App",
    "description": "A shorter description.",
    "background_color": "#0000AA"
  },
  "settings": {
    "org_deploy_enabled": false,
    "socket_mode_enabled": false,
    "token_rotation_enabled": false,
    "interactivity": {
      "is_enabled": true,
      "request_url": "https://example.com/slack/message_action"
    }
  }
}
```

## Options / Props

"Req" means required when the parent group is present (`display_information` and its `name` are always required). Everything else is optional.

### Metadata and display

| Field | Type / limit | Req |
| --- | --- | --- |
| `_metadata` | object describing the manifest | |
| `_metadata.major_version` | integer, schema major version | |
| `_metadata.minor_version` | integer, schema minor version | |
| `display_information` | object | yes |
| `display_information.name` | string, max 35 | yes |
| `display_information.description` | string, max 140 | |
| `display_information.long_description` | string, 175 to 4000 | |
| `display_information.background_color` | hex with `#`, 3 or 6 digits; can be changed but not removed once set | |

### Slack Marketplace listing

| Field | Type / limit | Req |
| --- | --- | --- |
| `app_directory` | object | |
| `app_directory.app_directory_categories` | string array, max 3, each max 255 | |
| `app_directory.use_direct_install` | boolean | |
| `app_directory.direct_install_url` | URL matching `^https?:\/\/`, max 255 | |
| `app_directory.installation_landing_page` | URL matching `^https?:\/\/`, max 255 | yes |
| `app_directory.privacy_policy_url` | max 500 | yes |
| `app_directory.support_url` | max 350 | yes |
| `app_directory.support_email` | max 100 | yes |
| `app_directory.supported_languages` | 1 to 50 strings, each max 50 | yes |
| `app_directory.pricing` | string, max 30 | yes |

### Settings

| Field | Type / limit | Req |
| --- | --- | --- |
| `settings` | object | |
| `settings.allowed_ip_address_ranges` | IP address strings, max 50 | |
| `settings.app_level_token_rotation_enabled` | boolean | |
| `settings.event_subscriptions` | Events API object | |
| `settings.event_subscriptions.request_url` | `https` URL, max 3500; verify it manually in **App Manifest** settings | |
| `settings.event_subscriptions.bot_events` | event types, max 100 | |
| `settings.event_subscriptions.user_events` | event types on behalf of users, max 100 | |
| `settings.event_subscriptions.metadata_subscriptions` | objects with required `app_id` and `event_type` (max 50 chars); max 20 | |
| `settings.incoming_webhooks` | object `incoming_webhooks_enabled`; accepted but has no effect and is not exported (enable webhooks in app settings) | |
| `settings.interactivity` | object | |
| `settings.interactivity.is_enabled` | boolean | yes |
| `settings.interactivity.request_url` | `https` URL, max 3500 | |
| `settings.interactivity.message_menu_options_url` | `https` options load URL, max 3500 | |
| `settings.managed_app_settings` | install behavior of a [managed app](./add-to-slack.md); only the manager app may set it | |
| `settings.managed_app_settings.external_app_management_url` | `https` URL of the app's page on the managing platform | |
| `settings.managed_app_settings.is_install_from_slack_disabled` | boolean; hides install buttons, tokens and credentials, locks redirect URLs | |
| `settings.org_deploy_enabled` | boolean; see Notes | |
| `settings.socket_mode_enabled` | boolean | |
| `settings.token_rotation_enabled` | boolean | |
| `settings.is_hosted` | boolean, hosted by Slack | |
| `settings.is_mcp_enabled` | boolean, enables MCP | |
| `settings.siws_links` | object, Sign in with Slack links | |
| `settings.siws_links.initiate_uri` | pattern `^https:\/\/`, max 3500 | |
| `settings.function_runtime` | `remote` (self-hosted) or `slack` (Deno Slack SDK) | yes, if `functions` used |

### Compliance (GovSlack)

| Field | Values |
| --- | --- |
| `compliance` | object |
| `compliance.fedramp_authorization` | `None`, `Customer Responsibility`, `Low`, `Moderate`, `High` |
| `compliance.dod_srg_ilx` | `None`, `Customer Responsibility`, `IL2`, `IL4`, `IL5`, `IL6` |
| `compliance.itar_compliant` | `Yes`, `No`, `Customer Responsibility` |

## Notes

- `org_deploy_enabled` must be `true` if the manifest has `functions`, `workflows`, `datastores`, `types`, `outgoing_domains` or `events`, or if `function_runtime` is `slack`, `is_hosted` is set, `token_management_enabled` is `false`, or `is_enterprise_managed_auth_supported` is `true`.
- The source's full sample sets `org_deploy_enabled` to `false` while declaring functions, workflows, types and outgoing domains, which conflicts with that rule.
- The full YAML sample in the source has a stray `)` after `function_runtime: remote`, and one `app_id` differs from the JSON sample.
- Manifests from JSON or YAML have no icon field; upload an icon under **Basic Information** > **Display Information**. A default icon does not count for a Marketplace submission.
- GovSlack lists only `No` and `Customer Responsibility` for ITAR, unlike this reference ([GovSlack](./govslack.md)).

## Related

- [Features and OAuth fields](./manifest-features-oauth.md)
- [Functions, workflows and providers](./manifest-workflow-objects.md)
- [App manifests](./app-manifests.md)
