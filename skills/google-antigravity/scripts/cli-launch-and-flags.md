---
source: https://antigravity.google/docs/cli/reference
---

# CLI Launch, Modes, and Flags

Commands to start `agy` sessions, pick modes, models, projects, and sandboxing, and to run the read-only CLI subcommands.

## Signature / Usage

### Start an interactive session

Create or navigate to a project directory and launch the TUI:

```bash
mkdir agy-demo
cd agy-demo
agy
```

Launch an interactive session with an initial prompt:

```bash
agy -i "prompt"
```

### Run a single prompt non-interactively

```bash
agy -p "prompt"
```

See `cli-headless.md` for output formats, schemas, and CI usage.

### Launch in a specific execution mode

```bash
# Launch directly in accept-edits mode
agy --mode=accept-edits
```

```bash
# Launch directly in auto mode
agy --mode=auto
```

```bash
# Launch directly in planning mode
agy --mode=plan
```

Override the mode saved in `settings.json`:

```bash
# Override settings.json to run in auto mode or planning mode
agy --mode=auto
agy --mode=plan
```

### Run with the terminal sandbox

```bash
# Force the sandbox on for this session
agy --sandbox

# Launch in auto mode (enables the sandbox and automatically evaluates commands that need to run outside it)
agy --mode=auto
```

Combine a flag override with a model:

```bash
agy --sandbox --model="Gemini 4 Hydrogen"
```

### List models and select one

```bash
agy models
```

```bash
agy --model gemini-pro-orchestrator
agy -p "Add input validation to the signup form and run the tests." --model gemini-pro-orchestrator
```

### Open Agent View (v1.6.0+)

```bash
agy agentview
agy agentview --needs-you
```

### Set the reasoning effort for one run

```bash
agy -p "Summarize the changes in the last commit" --effort low
```

Read the current effort in headless mode (read-only; it takes no arguments):

```bash
agy -p "/effort"
agy -p "/effort" --output-format json
```

### List agents and start a session with one

```bash
# List built-in, workspace, and plugin agents
agy agents

# Start an interactive or headless session with a plugin agent
agy --agent <agent-name>
```

### Create a global custom agent

> **Warning**: The `cat` redirection overwrites `~/.gemini/config/agents/code-reviewer/agent.md` if it already exists.

```bash
mkdir -p ~/.gemini/config/agents/code-reviewer
cat << 'EOF' > ~/.gemini/config/agents/code-reviewer/agent.md
---
name: code-reviewer
description: Rigorous code review specialist focusing on edge cases and security.
---
You are an expert code reviewer. Analyze diffs carefully and verify edge cases.
EOF
```

### Open or resume a project or conversation

```bash
agy --project=<project_id>
```

```bash
agy --new-project
```

Continue the most recent conversation (alternative: `agy --continue`):

```bash
agy -c
```

Resume a specific conversation by ID:

```bash
agy --conversation <conversation-id>
```

### Show release notes and quota

```bash
agy changelog
```

```bash
agy -p "/changelog" --output-format json
```

```bash
agy usage
```

```bash
agy usage --json
```

`agy usage` requires `v1.5.22` or later and is not available when you sign in with a Gemini API key.

### Customize the status line

```bash
chmod +x ~/.gemini/antigravity-cli/statusline.sh
```

Inside the TUI:

```text
/statusline ~/.gemini/antigravity-cli/statusline.sh
```

```text
/statusline off
```

```text
/statusline delete
```

`/statusline reset` is also supported.

### Reset custom keybindings

> **Warning**: This deletes `~/.gemini/antigravity-cli/keybindings.json`, discarding your custom keyboard shortcuts.

```bash
rm ~/.gemini/antigravity-cli/keybindings.json
```

### Launch the browser web UI (`--hub`)

Requires `v1.6.0` or later. Source: https://antigravity.google/docs/cli/hub (retrieved 2026-12-26).

```bash
agy --hub
```

```bash
agy --hub --hub-port 8080
```

## Options / Props

Startup flags for `agy`:

| Flag | Default | Description |
| --- | --- | --- |
| **`--mode`** | `""` | Set the agent execution mode for this session: `accept-edits`, `auto` (requires the terminal sandbox; not available for business or enterprise accounts; if it isn’t available, the CLI runs in `default` mode and `auto` is hidden from Shift+Tab and `/config`), or `plan`. |
| **`--model`** | — | Select the model for the current CLI session (refer to `agy models`). |
| **`--effort`** | — | Set the reasoning effort for the current CLI session (`low` through `max`, depending on the model). |
| **`--agent`** | — | Select the agent for the current CLI session (refer to `agy agents`). |
| **`--add-dir`** | `[]` | Add a directory to the workspace (repeatable). |
| **`-c`**, **`--continue`** | `false` | Continue the most recent conversation. |
| **`--conversation`** | — | Resume a previous conversation by ID. |
| **`-i`**, **`--prompt-interactive`** | — | Run an initial prompt interactively and continue the session. |
| **`-p`**, **`--print`**, **`--prompt`** | — | Run a single prompt non-interactively in headless mode and print the response. |
| **`--output-format`** | `text` | Output format for print mode (`text`, `json`, `stream-json`). |
| **`--input-format`** | `text` | Input format for print mode (`text`, `stream-json`). |
| **`--json-schema`** | — | JSON schema string or path to a schema file to enforce structured output in print mode. |
| **`--print-timeout`** | `0s` | Optional time limit for print mode (`0` waits until the turn completes). |
| **`--disable-slash-commands`** | `false` | Disable slash command and skill expansion in print mode. |
| **`--sandbox`** | `false` | Run in a terminal sandbox with OS containment restrictions enabled (no effect if the sandbox isn’t available on your machine). |
| **`--settings`** | `""` | Override `settings.json` keys for this session only (never saved to disk). Pass an inline JSON object starting with `{` or a path to a JSON file. |
| **`--dangerously-skip-permissions`** | `false` | Auto-approve all tool permission requests without prompting. |
| **`--hub`** | `false` | Serve the Antigravity Web UI on a local HTTP port instead of launching the terminal UI (`v1.6.0+`). |
| **`--hub-port`** | `0` | Port for the local Web UI server in `--hub` mode; `0` uses `4400` (`v1.6.0+`). |
| **`--remote-control`** | `false` | Create a Remote Control connection for the CLI session on startup. |
| **`--server`** | `false` | Attach to a running shared local CLI server, and fail if none is running (`v1.6.0+`). Cannot be combined with `--no-server`. |
| **`--no-server`** | `false` | Run with an embedded local server instead of attaching to or starting a shared local CLI server (`v1.6.0+`). Pass before a subcommand, such as `agy --no-server agentview`. |
| **`--remote-agent`** | `false` | Run the session’s conversations on Remote Agents. With `--project`, they open in the remote project with that name or ID; otherwise, they open in this machine’s default remote project. |
| **`--project`** | — | Project ID or project name for the current CLI session. |
| **`--new-project`** | `false` | Create a new project for this session. |
| **`--log-file`** | — | Override the CLI log file path. |

Standalone subcommands: `agy acp`, `agy agents` (`agent`), `agy agentview`, `agy changelog`, `agy conversations`, `agy help`, `agy install`, `agy login`, `agy logout`, `agy mcp`, `agy mic-serve`, `agy models`, `agy plugin` (`plugins`), `agy remote-control`, `agy server`, `agy update`, `agy usage`.

## Notes

- `--dangerously-skip-permissions` approves all tool calls, including file writes and command execution; prefer scoped `permissions.allow` rules.
- The CLI commands page says that `auto` is not available for business or enterprise accounts; the Permissions page is more specific: it is available from `v1.5.6` with Google Cloud project pay-as-you-go, but not yet on org-managed Google Workspace or Gemini Enterprise accounts.
- Antigravity CLI (`agy`) is Google's product and is separate from Claude Code (anthropic-claude-code-* skills), OpenAI Codex (openai-codex), OpenCode (opencode-usage), and the Gemini CLI (`gemini`).
- Source: https://antigravity.google/docs/cli/reference, https://antigravity.google/docs/models, https://antigravity.google/docs/cli/agent-view, https://antigravity.google/docs/cli/commands/effort, https://antigravity.google/docs/cli/commands/usage, https://antigravity.google/docs/cli/commands/changelog, https://antigravity.google/docs/cli/commands/agents, https://antigravity.google/docs/cli/commands/statusline, https://antigravity.google/docs/cli/statusline, https://antigravity.google/docs/getting-started, https://antigravity.google/docs/sandbox, https://antigravity.google/docs/settings, https://antigravity.google/docs/cli/modes, https://antigravity.google/docs/projects, https://antigravity.google/docs/cli/commands/resume, https://antigravity.google/docs/plugins (retrieved 2026-12-23)
- The startup flag table was re-synced with https://antigravity.google/docs/cli/reference (retrieved 2026-12-26), including `--hub` / `--hub-port` (`v1.6.0+`).
- The official startup flag table no longer carries some version annotations that earlier revisions of this file showed: `--mode=auto` needs `v1.3.5+` on macOS and Linux and `v1.4.4+` on Windows, and the `--sandbox` behavior described applies from `v1.4.4+`. `--server` and `--no-server` need `v1.6.0+`.

## Related

- [CLI flags and subcommands](../references/cli/reference-flags-subcommands.md)
- [Execution modes](../references/cli/modes.md)
- [Settings and tips](../references/cli/settings-and-tips.md)
- [Headless scripting](./cli-headless.md)
