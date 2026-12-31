---
source:
  - https://docs.slack.dev/ai/slack-code/agent-slash-commands
  - https://docs.slack.dev/ai/slack-code/slack-code-out-of-the-box
---

# Code channel slash commands

Agents register commands at runtime, scoped to one code channel.

## Signature / Usage

```yaml
features:
  code_channels:
    enabled: true
    slash_command_url: https://example.com/slack/code-channel-commands
```

```http
POST /api/agents.conversations.setCommands
{
  "channel_id": "C9876543210",
  "commands": [
    {
      "name": "run-tests",
      "description": "Run the test suite and report back"
    }
  ]
}
```

Invocation body (`application/x-www-form-urlencoded`, excerpt, shown decoded with one field per line):

```
channel_id=C9876543210
user_id=U2345678901
command=/create-pr
text=Fix the flaky login test
api_app_id=A123ABC456
```

## Options / Props

### Command definition

| Field | Rule |
| --- | --- |
| `name` | No leading slash; 1–31 characters; unique in your set; not a Slack built-in |
| `description` | Shown in typeahead |
| `argument_hint` | e.g. `[title]` |
| `should_escape` | `true` escapes/parses channel, user and link references in `text` |

### Request fields

| Field | Description |
| --- | --- |
| `command` | With leading slash |
| `text` | Text after the command, or empty |
| `channel_id` / `user_id` | Where and who |
| `response_url` | Multiple responses within 30 minutes |
| `trigger_id` | Open a modal with `views.open` within 3 seconds |
| `api_app_id` | Routed app |

## Notes

- Requires being the channel's agent bot, `code_channels:manage`, and code channels enabled. HTTP apps need `slash_command_url` (`https://` or `http://`, max 3000 characters); Socket Mode and hosted apps do not. Without either, `setCommands` returns `no_actions_url`.
- Each call replaces your whole set for the channel; send `[]` to clear. A channel holds at most 10 commands across all agents.
- Agents can share a command name; the typeahead attributes each to its app and routes to the selected one.
- Built-in collisions return `colliding_with_builtin`.
- Over Socket Mode, commands reach Bolt's `app.command("/run-tests")` handlers.

## Related

- [Slack Code overview](./slack-code-overview.md)
