---
source: https://geminicli.com/docs/reference/configuration
---

# model

Settings under the top-level `model` category of `settings.json`: model name, session turn limit, timeouts, context compression and loop detection.

## Signature / Usage

Snippet taken from https://geminicli.com/docs/reference/configuration (Example `settings.json`).

```json
  "model": {
    "name": "gemini-1.5-pro-latest",
    "maxSessionTurns": 10,
    "summarizeToolOutput": {
      "run_shell_command": {
        "tokenBudget": 100
      }
    }
  },
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| `model.name` | string | `undefined` | The Gemini model to use for conversations. |
| `model.maxSessionTurns` | number | `-1` | Maximum number of user/model/tool turns to keep in a session. -1 means unlimited. |
| `model.requestTimeoutMs` | number | `undefined` | How long to wait, in milliseconds, for the API to start responding before a request is aborted and retried. Defaults to 60000. Raise this if long-thinking requests are timing out. Requires restart: Yes |
| `model.summarizeToolOutput` | object | `undefined` | Enables or disables summarization of tool output. Configure per-tool token budgets (for example {"run_shell_command": {"tokenBudget": 2000}}). Currently only the run_shell_command tool supports summarization. |
| `model.compressionThreshold` | number | `0.5` | The fraction of context usage at which to trigger context compression (e.g. 0.2, 0.3). Requires restart: Yes |
| `model.disableLoopDetection` | boolean | `false` | Disable automatic detection and prevention of infinite loops. Requires restart: Yes |
| `model.skipNextSpeakerCheck` | boolean | `true` | Skip the next speaker check. |

## Notes

- Source: https://geminicli.com/docs/reference/configuration (v0.72.1, retrieved 2026-12-07)

## Related

- [modelConfigs aliases and overrides](./settings-model-configs-aliases.md)
- [GEMINI_MODEL and other environment variables](./environment-variables.md)
