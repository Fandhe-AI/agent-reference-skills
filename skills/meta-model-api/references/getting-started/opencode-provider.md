---
source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/03_use_cases/11_github_repo_agent/opencode.json
---

# OpenCode provider

`opencode.json` that registers the Meta Model API as an OpenAI-compatible provider in OpenCode.

## Signature / Usage

```json
{
  "$schema": "https://opencode.ai/config.json",
  "provider": {
    "model_api": {
      "npm": "@ai-sdk/openai-compatible",
      "name": "Meta Model API",
      "options": {
        "baseURL": "https://api.meta.ai/v1",
        "apiKey": "{env:MODEL_API_KEY}"
      },
      "models": {
        "muse-spark-1.3": {
          "name": "Muse Spark",
          "limit": { "context": 1048576, "output": 131072 }
        }
      }
    }
  },
  "model": "model_api/muse-spark-1.3"
}
```

## Options / Props

Parameters shown in the cookbook at a734562; not an exhaustive list.

| Key | Value | Description |
| --- | --- | --- |
| `npm` | `@ai-sdk/openai-compatible` | Selects the Chat Completions transport |
| `options.baseURL` | `https://api.meta.ai/v1` | Model API base URL |
| `options.apiKey` | `{env:MODEL_API_KEY}` | Read from the environment at run time, never written to the config |
| `limit.context` / `limit.output` | `1048576` / `131072` | Limits declared for the model |
| `model` | `model_api/muse-spark-1.3` | `provider/model` id used by agents and as the default |

## Notes

- The recipe README also describes an interactive `/connect` flow with the built-in Meta provider and says to select "Muse Spark 1.1" there, while its config example uses `muse-spark-1.3`. This page follows the config example.
- For OpenCode itself, use the `opencode-usage` skill.
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/03_use_cases/11_github_repo_agent/opencode.json (commit a734562; retrieved 2026-12-23)
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/03_use_cases/11_github_repo_agent/README.md (commit a734562; retrieved 2026-12-23)

## Related

- [Client setup](./client-setup.md)
