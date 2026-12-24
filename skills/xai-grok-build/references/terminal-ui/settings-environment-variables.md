---
source: https://docs.grok.com/build/settings/reference#environment-variables
---

# Environment variables

Environment variables of the Grok Build Terminal UI. For the Agents Window, see its own config-file reference.

## Signature / Usage

Snippet taken from https://docs.grok.com/build/enterprise

```bash
export XAI_API_KEY="xai-..."
```

## Options / Props

### Paths and auth

| Variable | Default | Description |
| --- | --- | --- |
| `GROK_HOME` | `~/.grok` | Home for config, auth, sessions, skills, plugins, and logs. |
| `XAI_API_KEY` | — | API key when not using browser/session login (CI and headless). |

### Models and updates

| Variable | Default | Description |
| --- | --- | --- |
| `GROK_DEFAULT_MODEL` | catalog / config | Session default model (same idea as `-m` / `--model`). |
| `GROK_WEB_SEARCH_MODEL` | built-in | Model used by the `web_search` tool. |
| `GROK_MODELS_BASE_URL` | — | Custom inference base URL; model list from `{base}/models`. |
| `GROK_MODELS_LIST_URL` | `{GROK_MODELS_BASE_URL}/models` | Override model-list URL when it differs from the default. |
| `GROK_XAI_API_BASE_URL` | `https://api.x.ai/v1` | Grok API base for API-key auth. |
| `GROK_DISABLE_AUTOUPDATER` | unset (updates allowed) | If set, suppress auto-updater for this process (CI/containers). |

### Tools, sandbox, and features

| Variable | Default | Description |
| --- | --- | --- |
| `GROK_SANDBOX` | `off` | Sandbox profile: `off`, `workspace`, `read-only`, `strict` (or a custom profile name). Same as `--sandbox`. |
| `GROK_SANDBOX_AUTO_ALLOW_BASH` | `0` | Auto-allow bash inside an active sandbox (`1`/`0`). |
| `GROK_RESPECT_GITIGNORE` | use config if unset | Force gitignore filtering for search/read tools (`1`/`0`); overrides `[tools] respect_gitignore`. |
| `GROK_WEB_FETCH` | `0` | Enable the `web_fetch` tool (`1`/`0`). Off by default for security. |
| `GROK_WEB_FETCH_PROXY` | — | Egress proxy URL for `web_fetch`. |
| `GROK_MEMORY` | use config if unset | Force cross-session memory on or off for this process (`1`/`0`); overrides `[memory] enabled`. |
| `GROK_SUBAGENTS` | `1` | Enable subagents / the task tool (`1`/`0`). |
| `GROK_GOAL` | `1` | Enable `/goal` (`1`/`0`). Set `0` to remove `/goal`, for example to block long, open-ended runs on shared machines. Same as `[goal] enabled`. |
| `GROK_AGENT` | `grok-build` | Built-in agent name, profile, or absolute path to an agent definition. |
| `GROK_WRITE_FILE` | `1` | Disable the `write` tool with `0` (read-only sessions). |
| `GROK_LSP_TOOLS` | `0` | Enable the LSP code-intel tool (`1`/`0`). |
| `GROK_KEYBINDINGS` | use config if unset | Force custom keys from `keybindings.toml` on or off for this process (`1`/`0`); overrides `[features] keybindings`. |

### UI and appearance

| Variable | Default | Description |
| --- | --- | --- |
| `GROK_THEME` | built-in | Color theme. |
| `GROK_SHOW_THINKING_BLOCKS` | `1` | Show thinking/reasoning blocks in the TUI (`1`/`0`). |
| `GROK_TOOL_CALL_DENSITY` | `compact-all-grouped` | Tool-call density: `detailed`, `compact-shells`, `compact-ungrouped`, `compact-grouped` or `compact-all-grouped`. |
| `GROK_PROMPT_SUGGESTIONS` | `1` | Next-prompt ghost text after each turn (`1`/`0`). |
| `GROK_SCROLL_SPEED` | `50` | Mouse/trackpad scroll speed (`1`–`100`). |
| `GROK_SCROLL_MODE` | `auto` | Scroll input: `auto`, `wheel`, or `trackpad`. |
| `GROK_SCROLL_LINES` | use config if unset | Lines per scroll tick (`1`–`10`). |
| `GROK_INVERT_SCROLL` | `0` | Reverse vertical scroll direction (`1`/`0`). |
| `GROK_DEFAULT_SELECTED_PERMISSION` | `allow_once` | Preselected row on the first permission prompt. |
| `GROK_REMEMBER_TOOL_APPROVALS` | `1` | Show per-tool "Always allow …" options (`1`/`0`). |
| `GROK_MOUSE_REPORTING_TOGGLE` | `0` | `Ctrl+R` in scrollback toggles terminal mouse capture (`1`/`0`). |
| `GROK_DISPLAY_REFRESH_AUTO_CADENCE` | `0` | Match stream/scroll cadence to display refresh rate (`1`/`0`). |

### MCP, logging, and proxy

| Variable | Default | Description |
| --- | --- | --- |
| `GROK_MCP_STARTUP_TIMEOUT_SECS` | `30` | Global MCP startup handshake timeout in **seconds**. Per-server `startup_timeout_sec` still wins. |
| `MCP_TIMEOUT` | same stack | Claude-compatible MCP startup timeout in **milliseconds** (checked before `GROK_MCP_STARTUP_TIMEOUT_SECS`). |
| `GROK_LOG_FILE` | — | Write logs to this path (useful when the TUI captures stderr). |
| `RUST_LOG` | — | Log filter for `GROK_LOG_FILE` and headless stderr (for example `debug`). |
| `GROK_CRASH_HANDLER` | `0` | On panic, write a report under `$GROK_HOME/crash/` (`1`/`0`). |
| `HTTPS_PROXY` / `HTTP_PROXY` / `NO_PROXY` | system | Standard HTTP(S) proxy variables for outbound traffic. |

### `.cursor/` and Claude compatibility scanners

All default **on** (`true` / `1` or `false` / `0`):

| Variable | Description |
| --- | --- |
| `GROK_CURSOR_SKILLS_ENABLED` | Scan `.cursor/` skills directories. |
| `GROK_CURSOR_RULES_ENABLED` | Scan `.cursor/rules/`. |
| `GROK_CURSOR_AGENTS_ENABLED` | Scan `.cursor/` agent definitions. |
| `GROK_CURSOR_MCPS_ENABLED` | Scan `.cursor/mcp.json`. |
| `GROK_CURSOR_HOOKS_ENABLED` | Scan `.cursor/` hooks. |
| `GROK_CLAUDE_SKILLS_ENABLED` | Scan Claude skills. |
| `GROK_CLAUDE_RULES_ENABLED` | Scan Claude rules. |
| `GROK_CLAUDE_AGENTS_ENABLED` | Scan `CLAUDE.md` / `CLAUDE.local.md`. |
| `GROK_CLAUDE_MCPS_ENABLED` | Scan Claude MCP config. |
| `GROK_CLAUDE_HOOKS_ENABLED` | Scan Claude hooks. |

## Notes

- The `GROK_CLAUDE_*` variables make Grok Build scan Claude Code's files; Grok Build remains a separate product from Claude Code (see anthropic-claude-code-*).
- Source: https://docs.grok.com/build/settings/reference (retrieved 2026-12-24)

## Related

- [Settings and config scopes](./settings.md)
- [UI TOML](./settings-toml-ui.md)
- [Tools and sandbox TOML](./settings-toml-tools-sandbox.md)
