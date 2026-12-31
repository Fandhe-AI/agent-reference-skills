---
source: https://docs.slack.dev/reference/app-manifest
---

# Manifest reference: features and OAuth

Fields under `features` and `oauth_config`. All apply to manifest v1 and v2.

## Signature / Usage

```yaml
features:
 bot_user:
   display_name: Your Amazingly Helpful Bot
   always_online: false
 slash_commands:
   - command: /z
     description: You see a mailbox in the field.
     should_escape: false
     url: https://example.com/slack/slash/please
oauth_config:
 scopes:
   bot:
     - commands
     - chat:write
 redirect_urls:
   - https://example.com/slack/auth
```

## Options / Props

"Req" means required when the parent group or item is present.

### Features

| Field | Type / limit | Req |
| --- | --- | --- |
| `features` | object | |
| `features.app_home` | App Home object | |
| `features.app_home.home_tab_enabled` | boolean | |
| `features.app_home.messages_tab_enabled` | boolean | |
| `features.app_home.messages_tab_read_only_enabled` | boolean controlling whether users can send messages in the Messages tab | |
| `features.app_home.agent_tasks_enabled` | boolean; Tasks tab, on unless `false`; needs Agent messaging | |
| `features.agent_view` | agent view object | |
| `features.agent_view.actions` | objects with `name`, `description` | |
| `features.agent_view.agent_description` | string, max 300 | yes |
| `features.agent_view.suggested_prompts` | `title` + `message` objects, max 4 | |
| `features.assistant_view` | older assistant view object | |
| `features.assistant_view.actions` | objects with `name`, `description` | |
| `features.assistant_view.assistant_description` | string, max 300 | yes |
| `features.assistant_view.suggested_prompts` | `title` + `message` objects, max 4 | |
| `features.bot_user` | object | |
| `features.bot_user.display_name` | string, max 80 | yes |
| `features.bot_user.always_online` | boolean | |
| `features.code_channels` | [code channels](https://docs.slack.dev/ai/slack-code) object | |
| `features.code_channels.enabled` | boolean; enables `app_mention` delivery and `agents.conversations.*` | |
| `features.code_channels.slash_command_url` | `https` URL for runtime-registered commands, max 3000; unneeded for Socket Mode or hosted apps | |
| `features.code_channels.suppress_mention_ephemeral` | boolean, default `true`; app receives mentions directly | |
| `features.rich_previews` | object | |
| `features.rich_previews.allow_same_origin` | boolean; Work Object embeds get the allow-same-origin sandbox token | |
| `features.rich_previews.domain_allowlist` | max 20 domains, each max 255 | |
| `features.rich_previews.entity_types` | string array | yes |
| `features.rich_previews.is_active` | boolean | |
| `features.rich_previews.slug.hide_display_id` | boolean; omit display ID from a task slug | |
| `features.search` | enterprise search object | |
| `features.search.search_filters_function_callback_id` | string | |
| `features.search.search_function_callback_id` | string | yes |
| `features.search.slackbot_metadata` | `description`, `examples` (max 5), `example_query` | |
| `features.shortcuts` | max 10 (5 `global`, 5 `message`) | |
| `features.shortcuts[].name` | max 24 | yes |
| `features.shortcuts[].callback_id` | max 255 | yes |
| `features.shortcuts[].description` | max 150 | yes |
| `features.shortcuts[].type` | `message` or `global` | yes |
| `features.slash_commands` | max 50 | |
| `features.slash_commands[].command` | max 32, include `/` | yes |
| `features.slash_commands[].description` | max 2000 | yes |
| `features.slash_commands[].should_escape` | boolean, default `false` | |
| `features.slash_commands[].url` | `https` request URL, max 3000 | |
| `features.slash_commands[].usage_hint` | max 1000 | |
| `features.user_connections.is_enabled` | boolean; [standardized auth](https://docs.slack.dev/authentication/standardized-auth) | yes |
| `features.user_connections.auth_hosts` | 1 to 25 hosts, each max 255 | yes |
| `features.unfurl_domains` | max 5 domains, each max 255 | |
| `features.workflow_steps` | legacy, deprecated; max 10 | |
| `features.workflow_steps[].name` | legacy; max 50 | yes |
| `features.workflow_steps[].callback_id` | legacy; max 50 | yes |

### OAuth

| Field | Type / limit |
| --- | --- |
| `oauth_config` | object |
| `oauth_config.is_enterprise_managed_auth_supported` | boolean |
| `oauth_config.pkce_enabled` | boolean |
| `oauth_config.redirect_urls` | max 1000 URLs, each max 2500 |
| `oauth_config.scopes` | object |
| `oauth_config.scopes.bot` | max 255 |
| `oauth_config.scopes.bot_optional` | optional scopes, also listed in the bot field; max 255 |
| `oauth_config.scopes.user` | max 255 |
| `oauth_config.scopes.user_optional` | optional scopes, also listed in the user field; max 255 |
| `oauth_config.token_management_enabled` | boolean |

## Notes

- `agent_view` powers Agent messaging (conversations in the Messages tab); `assistant_view` is the older Chat/History experience. New apps can only use `agent_view`; existing `assistant_view` use is deprecated in [February 2027](https://docs.slack.dev/changelog/2026/08/20/agent-updates). Switching to `agent_view` is irreversible.
- The bot username is derived from `display_name`: lowercased, characters outside `a-z 0-9 - _ .` replaced, cut to 21. A reserved result is rejected.
- With `user_connections`, subscribe `bot_events` to both `user_connection` and `user_connection_status_requested`; modal clicks arrive at the interactivity Request URL or over Socket Mode. Provider `auth_url` and `disconnect_url` must be on an `auth_hosts` host or subdomain; bare TLDs and public suffixes like `co.uk` are rejected.
- Unfurl domain requirements: [configuring domains](https://docs.slack.dev/messaging/unfurling-links-in-messages#configuring_domains).

## Related

- [Metadata, listing, display, settings](./manifest-basics.md)
- [Functions, workflows and providers](./manifest-workflow-objects.md)
- [Reinstall rules](./reinstall.md)
