---
source: https://dev.meta.ai/docs/muse-code/configuration#settings-file
---

# Settings file

User settings live at `~/.config/muse/settings.json`, or at `$XDG_CONFIG_HOME/muse/settings.json` when `XDG_CONFIG_HOME` is set. `settings.json` must set `"schema_version": 1`.

## Signature / Usage

Snippet taken from https://dev.meta.ai/docs/muse-code/configuration (the file that turns off web search, web fetch, telemetry, feedback and Contributor mode):

```json
{
  "schema_version": 1,
  "tools": {
    "web_search": { "mode": "off" },
    "web_fetch": { "enabled": false }
  },
  "telemetry": { "enabled": false },
  "tui": { "feedback_enabled": false },
  "contributor_mode_enabled": false
}
```

Validate or inspect managed configuration (enterprise administrators):

```bash
muse config validate --plane <defaults|policy> --file <path>
muse config status
```

## Options / Props

The file holds:

| Area | Keys / notes |
|------|--------------|
| Model defaults | — |
| Terminal-UI preferences | voice, reasoning display, terminal theme (`tui.terminal_background`, set with `/theme`) |
| Default permission profile | `permissions.default_profile` |
| Tool configuration | workflow selection, session messaging |
| MCP servers | — |
| Hooks | first-class `hooks` block, plus a `managed_hooks_path` pointer |
| Runtime capabilities | `runtime_capabilities` map that toggles capabilities such as the observer agents |
| Telemetry options | `telemetry.enabled` |
| Session retention | `session_retention_days` (number of days; unset keeps sessions forever; macOS and Linux only for now; per run: `-c session_retention_days=N`) |

## Notes

- `settings.json` must set `"schema_version": 1`. A file that omits that key fails every command at startup with `malformed settings file`. An unrecognized value fails with `unsupported settings schema version`.
- A **missing** file is fine, because Muse Code applies defaults. Create the file only when you have something to set, and always include `"schema_version": 1`.
- To use Muse models from your cloud provider, keep a second settings file in a directory of its own; see [Cloud Providers](../getting-started/cloud-providers.md).
- `session_retention_days` deletes saved sessions you haven't opened for a while.
- Muse Code is a separate product from Claude Code (anthropic-claude-code* skills), OpenAI Codex (openai-codex) and OpenCode (opencode-usage); its settings file and keys are not interchangeable with theirs.
- Source: https://dev.meta.ai/docs/muse-code/configuration (retrieved 2026-12-24)

## Related

- [Data sent to Meta](./data-sent-to-meta.md)
- [Permission profiles](./permission-profiles.md)
- [Cloud Providers](../getting-started/cloud-providers.md)
