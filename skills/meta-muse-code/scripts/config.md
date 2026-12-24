---
source: https://dev.meta.ai/docs/muse-code/configuration
---

# Config

Settings file, project instructions with `AGENTS.md`, managed configuration, and environment variables.

## Signature / Usage

### Seed project instructions

```bash
muse init            # write AGENTS.md in the current directory
muse init --dry-run  # show what it would write, change nothing
```

> **Warning**: With `--force`, `muse init` overwrites an existing `AGENTS.md` completely. Save any existing content first. Without `--force` it stops if the file exists.

### Turn off data sent to Meta

Save this as `~/.config/muse/settings.json`, or as `$XDG_CONFIG_HOME/muse/settings.json` when `XDG_CONFIG_HOME` is set. It turns off web search, web fetch, telemetry, feedback reports and Contributor mode.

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

### Validate managed configuration

`muse config validate --plane <defaults|policy> --file <path>`

`muse config status`

### Override per-run behavior with environment variables

`MUSE_WEB_SEARCH_MODE`

Set to `client`, `hosted` or `off` for one run.

`MUSE_ENABLE_WEB_TOOLS=0`

Removes both web search and web fetch for one run.

`MUSE_CONTRIBUTOR_MODE`

Set to `1` (on) or `0` (off) for a run; `--contributor-mode` wins if both are set.

### Start with a separate settings and data directory

```bash
XDG_CONFIG_HOME="$HOME/.config/muse-gcp" XDG_DATA_HOME="$HOME/.local/share/muse-gcp" muse
```

Use this to send model requests to Muse models in your own cloud account. The settings file for it is in [cloud-providers-gcp.md](../references/getting-started/cloud-providers-gcp.md) (Google Cloud) or [cloud-providers-azure.md](../references/getting-started/cloud-providers-azure.md) (Azure).

### Local memory layout

```
.agents/memory/
├── MEMORY.md        # index: one line per topic file
└── deploy.md        # a durable note the agent should know
```

## Notes

- `settings.json` must set `"schema_version": 1`; a file without it fails every command with `malformed settings file`. A missing file is fine.
- Instruction files are discovered per directory in the order `AGENTS.md`, `CLAUDE.md`, `.agents/AGENTS.md`, `.claude/CLAUDE.md`; project rules load only after the workspace is trusted.
- `session_retention_days` deletes old saved sessions (macOS and Linux only); `-c session_retention_days=N` sets it for one run.
- Muse Code settings and memory are separate from Claude Code, OpenAI Codex and OpenCode configuration even though `CLAUDE.md` is read as a fallback.
- Source: https://dev.meta.ai/docs/muse-code/configuration (retrieved 2026-12-24)
- Source: https://dev.meta.ai/docs/muse-code/subscriptions (retrieved 2026-12-24)
- Source: https://dev.meta.ai/docs/muse-code/cloud-providers/gcp (retrieved 2026-12-24)

## Related

- [launch-flags.md](./launch-flags.md)
- [../references/configuration/settings-file.md](../references/configuration/settings-file.md)
