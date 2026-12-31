---
source:
  - https://docs.slack.dev/reference/app-manifest
  - https://docs.slack.dev/app-manifests
---

# Minimal app manifest

A JSON manifest for a bot with one slash command, event subscriptions and interactivity.

(excerpt) Taken from the JSON example of the [manifest reference](../references/app-management/manifest-basics.md). Omitted: `_metadata`, the optional display fields, `app_home`, `assistant_view`, `shortcuts`, `unfurl_domains`, `functions`, `workflows`, `outgoing_domains`, `types`, `user_events`, `metadata_subscriptions`, `message_menu_options_url`, user scopes, redirect URLs, `token_management_enabled`, the other settings, and all but one bot event and two bot scopes.

```json
{
  "display_information": {
    "name": "The Very Fantastic Name of Your App"
  },
  "settings": {
    "socket_mode_enabled": false,
    "event_subscriptions": {
      "request_url": "https://example.com/slack/the_Events_API_request_URL",
      "bot_events": [
        "app_home_opened"
      ]
    },
    "interactivity": {
      "is_enabled": true,
      "request_url": "https://example.com/slack/message_action"
    }
  },
  "features": {
    "bot_user": {
      "display_name": "Your Amazingly Helpful Bot",
      "always_online": false
    },
    "slash_commands": [
      {
        "command": "/z",
        "description": "You see a mailbox in the field.",
        "should_escape": false,
        "usage_hint": "/zork open mailbox",
        "url": "https://example.com/slack/slash/please"
      }
    ]
  },
  "oauth_config": {
    "scopes": {
      "bot": [
        "commands",
        "chat:write"
      ]
    }
  }
}
```

## Notes

- Replace the `example.com` URLs with your own endpoints.
- [`apps.manifest.validate`](https://docs.slack.dev/reference/methods/apps.manifest.validate) checks a JSON manifest against the schema.
- Changes such as added scopes reach existing installs only after a reinstall.
