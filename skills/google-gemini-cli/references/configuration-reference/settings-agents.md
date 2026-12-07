---
source: https://geminicli.com/docs/reference/configuration
---

# agents

Settings under the top-level `agents` category of `settings.json`: per-agent overrides and the browser agent.

## Signature / Usage

Enable the browser agent through `agents.overrides` and set its session mode under `agents.browser`. Snippet taken from https://geminicli.com/docs/core/subagents (browser agent):

```json
{
  "agents": {
    "overrides": {
      "browser_agent": {
        "enabled": true
      }
    },
    "browser": {
      "sessionMode": "persistent"
    }
  }
}
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| `agents.overrides` | object | `{}` | Override settings for specific agents, e.g. to disable the agent, set a custom model config, or run config. Requires restart: Yes |
| `agents.browser.sessionMode` | enum | `"persistent"` | Session mode: 'persistent', 'isolated', or 'existing'. Values: `"persistent"`, `"isolated"`, `"existing"`. Requires restart: Yes |
| `agents.browser.headless` | boolean | `false` | Run browser in headless mode. Requires restart: Yes |
| `agents.browser.profilePath` | string | `undefined` | Path to browser profile directory for session persistence. Requires restart: Yes |
| `agents.browser.visualModel` | string | `undefined` | Model for the visual agent's analyze_screenshot tool. When set, enables the tool. Requires restart: Yes |
| `agents.browser.allowedDomains` | array | `["github.com", "*.google.com", "localhost"]` | A list of allowed domains for the browser agent (e.g., ["github.com", "*.google.com"]). Requires restart: Yes |
| `agents.browser.disableUserInput` | boolean | `true` | Disable user input on browser window during automation. |
| `agents.browser.maxActionsPerTask` | number | `100` | The maximum number of tool calls allowed per browser task. Enforcement is hard: the agent will be terminated when the limit is reached. |
| `agents.browser.confirmSensitiveActions` | boolean | `false` | Require manual confirmation for sensitive browser actions (e.g., fill_form, evaluate_script). Requires restart: Yes |
| `agents.browser.blockFileUploads` | boolean | `false` | Hard-block file upload requests from the browser agent. Requires restart: Yes |

## Notes

- The agents here are Gemini CLI's own agents; they are distinct from Claude Code subagents (anthropic-claude-code-extend skill), OpenAI Codex subagents (openai-codex skill) and OpenCode agents (opencode-usage skill).
- Source: https://geminicli.com/docs/reference/configuration (v0.72.1, retrieved 2026-12-07)

## Related

- [model](./settings-model.md)
- [security](./settings-security.md)
