---
source: https://geminicli.com/docs/reference/configuration
---

# ide / privacy / billing

Three small top-level categories of `settings.json`: IDE integration, usage-statistics privacy and AI-credit / Vertex AI billing behavior.

## Signature / Usage

Snippet taken from https://geminicli.com/docs/reference/configuration (Example `settings.json`).

```json
  "privacy": {
    "usageStatisticsEnabled": true
  },
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| `ide.enabled` | boolean | `false` | Enable IDE integration mode. Requires restart: Yes |
| `ide.hasSeenNudge` | boolean | `false` | Whether the user has seen the IDE integration nudge. |
| `privacy.usageStatisticsEnabled` | boolean | `true` | Enable collection of usage statistics. Requires restart: Yes |
| `billing.overageStrategy` | enum | `"ask"` | How to handle quota exhaustion when AI credits are available. 'ask' prompts each time, 'always' automatically uses credits, 'never' disables credit usage. Values: `"ask"`, `"always"`, `"never"` |
| `billing.vertexAi.requestType` | enum | `undefined` | Sets the X-Vertex-AI-LLM-Request-Type header for Vertex AI requests. Values: `"dedicated"`, `"shared"`. Requires restart: Yes |
| `billing.vertexAi.sharedRequestType` | enum | `undefined` | Sets the X-Vertex-AI-LLM-Shared-Request-Type header for Vertex AI requests. Values: `"priority"`, `"flex"`. Requires restart: Yes |

## Notes

- Source: https://geminicli.com/docs/reference/configuration (v0.72.1, retrieved 2026-12-07)

## Related

- [usage-statistics](https://geminicli.com/docs/reference/configuration)
- [telemetry](https://geminicli.com/docs/reference/configuration)
