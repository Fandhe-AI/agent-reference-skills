---
source: https://docs.slack.dev/reference/methods/apps.manifest.export
---

# apps.manifest.export

Exports the manifest of an existing app.

## Signature / Usage

```http
POST https://slack.com/api/apps.manifest.export
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api apps.manifest.export` |
| JavaScript (Bolt) | `app.client.apps.manifest.export` |
| Python (Bolt) | `app.client.apps_manifest_export` |
| Java (Bolt) | `app.client().appsManifestExport` |

Example success response:

```json
{
  "ok": true,
  "manifest": {
    "_metadata": {
      "major_version": 1,
      "minor_version": 1
    },
    "display_information": {
      "name": "Zork",
      "description": "You are likely to be eaten by a grue.",
      "background_color": "#0000AA",
      "long_description": "Play the Infocom classic text adventure and find your way to the end of the maze. ZORK is a game of adventure, danger, and low cunning. In it you will explore some of the most amazing territory ever seen by mortals. No workspace should be without one!"
    },
    "features": {
      "app_home": {
        "home_tab_enabled": true,
        "messages_tab_enabled": false,
        "messages_tab_read_only_enabled": false
      },
      "bot_user": {
        "display_name": "zork",
        "always_online": true
      },
      "slash_commands": [
        {
          "command": "/zork",
          "description": "You are standing in an open field west of a white house, with a boarded front door. There is a small mailbox here.",
          "usage_hint": "/zork open mailbox",
          "should_escape": false
        }
      ],
      "workflow_steps": [
        {
          "name": "Example step",
          "callback_id": "tutorial_example_step"
        }
      ]
    },
    "oauth_config": {
      "redirect_urls": [
        "https://example.com/slack/auth"
      ],
      "scopes": {
        "bot": [
          "commands",
          "workflow.steps:execute"
        ]
      }
    },
    "settings": {
      "event_subscriptions": {
        "bot_events": [
          "workflow_step_execute"
        ]
      },
      "interactivity": {
        "is_enabled": true
      },
      "org_deploy_enabled": false,
      "socket_mode_enabled": true,
      "is_hosted": false,
      "token_rotation_enabled": false
    }
  }
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | `app_configurations:read` |
| User token scopes | `app_configurations:read` |
| Configuration token scopes | `app_configurations:read` |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 3: 50+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | App configuration access token. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `app_id` | — | yes | — | ID of the app whose configuration is exported. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `app_not_eligible` | This API doesn't accept the specified app. |
| `app_not_found` | The app is missing or has been deleted. |
| `app_not_owned_by_manager_app` | The caller can access only apps it manages (created via `apps.manifest.create` or adopted via `apps.connectManager`), and this isn't one. |
| `failed_export` | The manifest for the given app ID could not be exported. |
| `internal_error` | An internal error occurred. |
| `invalid_app_id` | The app ID sent is invalid. |
| `no_permission` | The user lacks the proper permissions. |
| `unknown_method` | No such API method. |

## Notes

- A manager app token can export only apps that the manager app manages.
- A `—` in the Type column means the official page lists no type.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [apps methods](./README.md)
- [Scopes](../../scopes/README.md)
