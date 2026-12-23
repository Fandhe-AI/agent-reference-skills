---
source: https://antigravity.google/docs/sidecars
---

# Sidecars

Sidecars are background processes that run alongside Antigravity. Antigravity manages the lifecycle of sidecars, automatically launching them and restarting them if they crash or error. They are useful for persistent background scripts, scheduled recurring tasks, and reacting to events.

## Signature / Usage

Antigravity discovers sidecars by searching for `sidecar.json` configuration files. Directory structure:

```text
~/.gemini/config/sidecars/
├── sidecar1/
│   ├── sidecar.json
│   └── script.py
└── sidecar2/
    └── sidecar.json

~/.gemini/config/plugins/
└── my-plugin/
      └── sidecars/
            └── plugin-sidecar/
                  └── sidecar.json
```

Example `sidecar.json` configurations:

```json
{
  "description": "Background worker",
  "command": "python3",
  "args": ["worker.py"],
  "restart_policy": "on-failure"
}
```

```json
{
  "description": "Hourly agent to triage review requests.",
  "builtin": "schedule",
  "args": [
    "0 * * * *",
    "agentapi",
    "new-conversation",
    "Give me a summary of incoming review requests."
  ]
}
```

Global sidecars are disabled until you turn them on, either on the **Automations** page in the App or in `~/.gemini/config/config.json`:

```json
{
  "sidecars": {
    "sidecar1": {
      "enabled": true
    }
  }
}
```

## Options / Props

`sidecar.json` fields (one of `command` or `builtin` must be set):

| Name | Type | Description |
| --- | --- | --- |
| `command` | string | Command or executable (for example, `python3` or `/bin/bash`). Mutually exclusive with `builtin`. |
| `builtin` | string | Built-in command to execute. Currently supports `schedule`. Mutually exclusive with `command`. |
| `args` | array of strings | Optional. Arguments passed to the command or built-in function. |
| `restart_policy` | string | Optional. Restart behavior. One of `always`, `on-failure`, or `never`. Defaults to `always`. |
| `description` | string | Optional. Human-readable description of what the sidecar does. |
| `env` | object | Optional. Map of environment variables to set for the sidecar process. |
| `display_name` | string | Optional. Display name used in the UI. |

User configuration (`~/.gemini/config/config.json`, per sidecar ID under `sidecars`):

| Name | Type | Description |
| --- | --- | --- |
| `enabled` | boolean | Whether the global sidecar is enabled. Ignored for sidecars bundled in a plugin, which follow the plugin's enabled state. |
| `projectId` | string | The ID of the sidecar's dedicated project where `agentapi` creates conversations. Antigravity creates the project and writes this value when the sidecar is enabled. |

## Notes

- Available on: Antigravity App.
- Global sidecars live under `~/.gemini/config/sidecars/`; plugin sidecars under `~/.gemini/config/plugins/<plugin-folder>/sidecars/`. Each sidecar has its own directory, and the directory name is the sidecar's ID. Sidecars loaded from plugins have the ID `<plugin-name>/<sidecar-folder>`. Sidecars in workspace plugins (`.agents/plugins/`) never run. The directory must contain a `sidecar.json` file and may contain helper files such as scripts; it also acts as the current working directory for the sidecar's command.
- Runtime data is stored in `~/.gemini/antigravity/sidecar_data/<sidecarId>/` with subdirectories `data/` (persistent data; path available through the `ANTIGRAVITY_EXECUTABLE_DATA_DIR` environment variable), `logs/` (auto-generated timestamped logs from stdout and stderr), and `events/` (JSON files recorded for `agentapi` calls).
- Sidecars here are Antigravity background processes, not Claude Code hooks or subagents (anthropic-claude-code-extend), nor OpenAI Codex or OpenCode features.
- Source: https://antigravity.google/docs/sidecars (retrieved 2026-12-23)

## Related

- [sidecars-automations-agentapi.md](./sidecars-automations-agentapi.md)
- [ssh.md](./ssh.md)
- Antigravity docs (plain text, other scopes): Plugins (https://antigravity.google/docs/plugins), /automation command (https://antigravity.google/docs/commands/automation)
