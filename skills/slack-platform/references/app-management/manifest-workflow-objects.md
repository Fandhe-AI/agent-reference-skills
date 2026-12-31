---
source: https://docs.slack.dev/reference/app-manifest
---

# Manifest reference: functions, workflows, datastores, types, events, providers, MCP servers

Fields for `functions`, `workflows`, `datastores`, `outgoing_domains`, `types`, `events`, `external_auth_providers` and `mcp_servers`. All apply to manifest v1 and v2.

## Signature / Usage

Version 1 keys parameters directly, each with `is_required`; version 2 nests them under `properties` with a `required` list:

```yaml
functions:
  prep_ingredients:
    title: Prepare ingredients
    description: Runs sample function
    input_parameters:
      properties:
        user_id:
          type: slack#/types/user_id
          title: User
          description: Message recipient
          hint: Select a user in the workspace
          name: user_id
      required: [user_id]
    output_parameters:
      properties:
        user_id:
          type: slack#/types/user_id
          title: User
          description: User that completed the function
          name: user_id
      required: [user_id]
```

## Options / Props

"Req" means required when the parent group or item is present.

### Functions (max 250)

| Field | Type / limit | Req |
| --- | --- | --- |
| `functions.<callback_id>` | unique snake_case ID, max 100 | |
| `functions.<callback_id>.title` | max 255 | yes |
| `functions.<callback_id>.description` | short summary | yes |
| `functions.<callback_id>.input_parameters` | parameter object | yes |
| `functions.<callback_id>.output_parameters` | parameter object | yes |

Changing a `callback_id` removes the step and creates a new one, breaking references.

### Workflows (max 100)

| Field | Type / limit | Req |
| --- | --- | --- |
| `workflows` | object | |
| `workflows.title` | string | yes |
| `workflows.description` | string | yes |
| `workflows.input_parameters` | v1: map by name; v2: `properties` plus optional `required` | |
| `workflows.steps` | objects with `id`, `function_id`, `inputs`; v2 adds `type` (`function`, `switch`, `case`) | yes |
| `workflows.suggested_triggers` | objects: required `type`, `inputs`; optional `name`, `description` | |

### Datastores (max 10), outgoing domains, types (max 50)

| Field | Type / limit | Req |
| --- | --- | --- |
| `datastores` | object | |
| `datastores.primary_key` | unique string | yes |
| `datastores.attributes` | max 100 per datastore | yes |
| `datastores.attributes.type` | string | yes |
| `datastores.attributes.items` | required `type`, plus `properties` string array | |
| `datastores.attributes.properties` | object array | |
| `datastores.time_to_live_attribute` | string; [auto deletion](https://docs.slack.dev/tools/deno-slack-sdk/guides/deleting-items-from-a-datastore) | |
| `outgoing_domains` | egress domains for `function_runtime` = `slack`; max 100 items, each max 100, pattern `^(?![\.\-])([-a-zA-Z0-9\.])+([a-zA-Z0-9])$` | |
| `types` | map by type name (name max 100) | |
| `types.type` | string | yes |
| `types.title`, `types.description`, `types.hint` | strings | |
| `types.is_required`, `types.is_hidden` | booleans | |

### Events (message metadata, max 50; needs `org_deploy_enabled`)

`event_type` is max 100 chars. Declared payloads are validated when the app sends metadata.

| Field | Type / limit | Req |
| --- | --- | --- |
| `events` | map by `event_type` | |
| `events.<event_type>.type` | `object`, or a custom type ref such as `#/types/incident` (pattern `^(?!slack)(\w*#)\/(\w+)\/(\w+)$`) | yes |
| `events.<event_type>.title`, `.description`, `.hint` | strings | |
| `events.<event_type>.default` | object (max 50 properties); for refs: `string`, `number`, `integer`, `boolean`, `object`, `array` | |
| `events.<event_type>.examples` | max 10, same forms as `default` | |
| `events.<event_type>.nullable`, `.is_required`, `.is_hidden` | booleans | |
| `events.<event_type>.required` | required property names (`object` only) | |
| `events.<event_type>.additionalProperties` | boolean (`object` only) | |
| `events.<event_type>.properties` | max 50 (`object` only); types listed below | |
| `events.<event_type>.choices` | enum choices (`object` only) | |
| `events.<event_type>.choices.items.value` | `string`, `number`, `object` | yes |
| `events.<event_type>.choices.items.title` | string | yes |
| `events.<event_type>.choices.items.description`, `.hint` | strings | |
| `events.<event_type>.choices.items.is_hidden` | boolean | |
| `events.<event_type>.render_condition` | object (`object` only) | |
| `events.<event_type>.render_condition.operator` | logical operator string | yes |
| `events.<event_type>.render_condition.conditions` | array of conditions | yes |
| `events.<event_type>.render_condition.is_required` | whether required when conditions are true | |

Property types for `events.<event_type>.properties`:

| Group | Types |
| --- | --- |
| Primitive | `string`, `integer`, `number`, `boolean`, `array`, `date`, `timestamp`, `currency` |
| People | `user_id`, `user_email`, `user_permission`, `usergroup_id`, `user_context`, `team_id` |
| Messages | `channel_id`, `message_context`, `message_ts`, `blocks`, `rich_text`, `expanded_rich_text` |
| Canvases and lists | `list_id`, `canvas_id`, `canvas_template_id`, `channel_canvas_id` |
| Other | `reference`, `interactivity`, `oauth2`, `form_input_object`, `form_input` |

### External auth providers

| Field | Type / limit | Req |
| --- | --- | --- |
| `external_auth_providers` | holds one `oauth2` object | |
| `external_auth_providers.oauth2` | map of providers by your own key | yes |
| `external_auth_providers.oauth2.<provider_key>.provider_type` | `CUSTOM` or `SLACK_PROVIDED` | yes |
| `external_auth_providers.oauth2.<provider_key>.options` | `SLACK_PROVIDED`: `client_id`, `scope` | yes |
| `external_auth_providers.oauth2.<provider_key>.options.client_id` | max 1024 | yes |
| `external_auth_providers.oauth2.<provider_key>.options.scope` | string array | yes |
| `external_auth_providers.oauth2.<provider_key>.options.provider_name` | 2 to 255 | `CUSTOM` |
| `external_auth_providers.oauth2.<provider_key>.options.authorization_url` | 5 to 255, `^https:\/\/` | `CUSTOM` |
| `external_auth_providers.oauth2.<provider_key>.options.token_url` | 5 to 255, `^https:\/\/` | `CUSTOM` |
| `external_auth_providers.oauth2.<provider_key>.options.identity_config` | object or `null` | `CUSTOM` |
| `external_auth_providers.oauth2.<provider_key>.options.scope_groups` | named groups, each with unique `scope` array | |
| `external_auth_providers.oauth2.<provider_key>.options.authorization_url_extras` | object | |
| `external_auth_providers.oauth2.<provider_key>.options.use_pkce` | boolean | |
| `external_auth_providers.oauth2.<provider_key>.options.use_app_aware_redirect_callback` | redirect URI built from app ID and provider | |
| `external_auth_providers.oauth2.<provider_key>.options.token_url_config` | `use_basic_auth_scheme` boolean | |

`identity_config` object:

| Field | Type / limit | Req |
| --- | --- | --- |
| `url` | 5 to 255, `^https:\/\/` | yes |
| `account_identifier` | JSONPath, 1 to 255, `^\$\.(.)+`, e.g. `$.user.id` | yes |
| `headers`, `body` | objects | |
| `http_method_type` | `GET` or `POST` | |

### MCP servers (max 30)

| Field | Type / limit | Req |
| --- | --- | --- |
| `mcp_servers` | map by server key, 1 to 25 chars: letters, digits, spaces, `_`, `-` | |
| `mcp_servers.<server_key>.auth_provider_key` | external auth provider key, max 255 | |
| `mcp_servers.<server_key>.auth_type` | `dynamic_client_registration`, `no_auth`, `manual_auth`, `slack_identity_auth` | yes |
| `mcp_servers.<server_key>.description` | max 80 | |
| `mcp_servers.<server_key>.icon_emoji` | e.g. `:robot_face:`, max 100 | |
| `mcp_servers.<server_key>.url` | max 500 | yes |

## Related

- [Metadata, listing, display, settings](./manifest-basics.md)
- [Features and OAuth fields](./manifest-features-oauth.md)
