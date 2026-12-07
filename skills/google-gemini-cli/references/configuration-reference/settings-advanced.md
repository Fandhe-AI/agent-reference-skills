---
source: https://geminicli.com/docs/reference/configuration
---

# advanced

Settings under the top-level `advanced` category of `settings.json`: Node.js memory, DNS resolution order, `.env` exclusions and the bug report command.

## Signature / Usage

Snippet taken from https://geminicli.com/docs/reference/configuration (Example `settings.json`).

```json
  "advanced": {
    "excludedEnvVars": ["DEBUG", "DEBUG_MODE", "NODE_ENV"]
  }
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| `advanced.autoConfigureMemory` | boolean | `true` | Automatically configure Node.js memory limits. Note: Because memory is allocated during the initial process boot, this setting is only read from the global user settings file and ignores workspace-level overrides. Requires restart: Yes |
| `advanced.dnsResolutionOrder` | string | `undefined` | The DNS resolution order. Requires restart: Yes |
| `advanced.excludedEnvVars` | array | `["DEBUG", "DEBUG_MODE"]` | Environment variables to exclude from project context. |
| `advanced.ignoreLocalEnv` | boolean | `false` | Whether to ignore generic .env files in the project directory. Requires restart: Yes |
| `advanced.bugCommand` | object | `undefined` | Configuration for the bug report command. |

## Notes

- Source: https://geminicli.com/docs/reference/configuration (v0.72.1, retrieved 2026-12-07)

## Related

- [environment-variables](./environment-variables.md)
- [settings-files](./settings-files.md)
