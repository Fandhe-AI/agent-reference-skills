---
source: https://antigravity.google/docs/cli/reference#command-line-flags
---

# CLI flags and subcommands

Startup flags for `agy` and standalone `agy <subcommand>` commands that run without the interactive TUI.

## Signature / Usage

Snippet taken from https://antigravity.google/docs/cli/best-practices (a one-shot prompt):

```bash
agy -p "Review this git diff and draft a conventional commit message"
```

## Options / Props

### Command-line flags

Pass startup flags when launching `agy` to configure the session or run non-interactively:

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

### Command-line subcommands

Run `agy <subcommand>` commands directly from your shell:

| Subcommand | Description |
| --- | --- |
| **`agy acp`** | Start the Agent Client Protocol (ACP) stdio server. |
| **`agy agents`** (`agent`) | List available custom agents. |
| **`agy agentview`** | Open the interactive CLI in Agent View (`v1.6.0+`). Supports `--needs-you`, `--remote-agent`, and an optional `[search]` query. |
| **`agy changelog`** | Show changelog and release notes. |
| **`agy conversations`** | List, clean, and compact saved conversations (`list`, `clean`, `compact`). |
| **`agy help`** | Show help for subcommands. |
| **`agy install`** | Configure environment paths and shell settings (Installation). |
| **`agy login`** | Sign in to your account without starting the TUI. Supports `--no-browser` (print the sign-in URL and paste the authorization code) and `--status` (check authentication status and exit `0` if signed in or `1` otherwise). |
| **`agy logout`** | Sign out and clear saved credentials from the keyring. |
| **`agy mcp`** | Manage MCP servers (`add`, `remove`, `list`, `enable`, `disable`). |
| **`agy mic-serve`** | Serve this machine’s microphone to an Antigravity CLI session on another host. |
| **`agy models`** | List available models. |
| **`agy plugin`** (`plugins`) | Manage plugins (`install`, `uninstall`, `list`, `enable`, `disable`). |
| **`agy remote-control`** | Manage the Remote Control background daemon (`start`, `status`, `stop`). |
| **`agy server`** | Manage the shared local CLI server (`start`, `status`, `stop`, `restart`, `run`) (`v1.6.0+`). |
| **`agy update`** | Update Antigravity CLI to the latest version. |
| **`agy usage`** | Show your model quota without starting the TUI (`v1.5.22+`). Add `--json` or `--output-format` (`text`, `json`, `stream-json`) for scripts. |

## Notes

- Caution: `--dangerously-skip-permissions` approves every tool call, including file writes and command execution; use it only in a sandboxed or disposable environment (see headless-options.md).
- `agy mcp` and `agy plugin` manage Antigravity's MCP servers and plugins only; they are separate from `claude mcp` / Claude Code plugins (anthropic-claude-code-extend), OpenAI Codex (openai-codex), and OpenCode (opencode-usage).
- Available on: Antigravity CLI.
- Source: https://antigravity.google/docs/cli/reference (retrieved 2026-12-23). Images and on-page navigation links are not reproduced.
- Tables with added or changed rows re-synced with https://antigravity.google/docs/cli/reference (retrieved 2026-12-26).
- The official startup flag table no longer carries some version annotations that earlier revisions of this page showed: `--mode=auto` needs `v1.3.5+` on macOS and Linux and `v1.4.4+` on Windows, and the `--sandbox` behavior described applies from `v1.4.4+`.

## Related

- [reference-slash-commands.md](./reference-slash-commands.md)
- [headless.md](./headless.md)
- [conversations-subcommand.md](./conversations-subcommand.md)
- [acp.md](./acp.md)
