---
source: https://docs.grok.com/build/cli/headless-scripting
---

# Headless and scripting

Run `grok` non-interactively for scripts, CI, and ACP integrations, and inspect the configuration it discovers.

## Signature / Usage

### Run one prompt

```bash
grok -p "Your prompt here"
```

### Choose an output format

`plain` is human-readable text, `json` is one JSON object at the end, and `streaming-json` is newline-delimited JSON events:

```bash
grok -p "List TODO comments" --output-format json
grok -p "Explain the architecture" --output-format streaming-json
```

### Skip background update checks in automation

```text
grok --no-auto-update -p "..."
```

### Run as an ACP agent

Runs Grok as an ACP agent over JSON-RPC on stdin/stdout, for IDE or tool integration:

```bash
grok agent stdio
```

### Run in CI with an API key

> **Warning**: `--always-approve` auto-approves every tool execution. Use it only in a disposable CI environment, with a scoped key.

```bash
export XAI_API_KEY="xai-..."
grok -p "Review this diff" --output-format json --always-approve
```

### Run headless with explicit permissions

`dontAsk` silently denies anything without an explicit allow rule:

```bash
grok -p "Review the API changes" \
  --permission-mode dontAsk \
  --allow 'Bash(git *)' \
  --allow 'Bash(gh *)' \
  --allow 'Read' \
  --allow 'Grep' \
  --deny 'Bash(rm -rf *)' \
  --sandbox strict
```

### Pass extra rules for one run

```bash
grok --rules "Always use TypeScript. Prefer functional components."
```

### See what Grok discovers

Shows the rules, skills, plugins, hooks, and MCP servers Grok discovers for this directory:

```bash
grok inspect
```

```text
grok inspect [--json]
```

### List models and shell completions

```text
grok models
grok completions <shell>
```

### Fetch managed configuration

```text
grok setup
```

### Resume from a script

Read the session ID back from JSON output, then pass it to `-r` to build multi-step automations:

```bash
grok -p "Start the refactor" --output-format json | jq -r '.sessionId'
```

## Options / Props

| Flag | What it does |
| ---- | ------------ |
| `-p, --single <PROMPT>` | Send one prompt |
| `-m, --model <MODEL>` | Choose a model |
| `-s, --session-id <ID>` | Start a new session with this UUID |
| `-r, --resume <ID>` | Resume an existing session |
| `-c, --continue` | Continue the most recent session in the current directory |
| `--cwd <PATH>` | Set the working directory |
| `--output-format <FMT>` | Choose `plain`, `json`, or `streaming-json` |
| `--always-approve` | Auto-approve tool executions |
| `--no-alt-screen` | Run inline (no alternate screen / fullscreen TUI takeover) |

## Notes

- Source: https://docs.grok.com/build/cli/headless-scripting (retrieved 2026-12-07)
- Source: https://docs.grok.com/build/cli/reference (retrieved 2026-12-07)
- Source: https://docs.grok.com/build/enterprise (retrieved 2026-12-07)
- Source: https://docs.grok.com/build/features/project-rules (retrieved 2026-12-07)
- You can also disable update checks persistently with `auto_update = false` under the `[cli]` section in `~/.grok/config.toml`.
- `--always-approve` is aliased `--yolo`; an enterprise `requirements.toml` can lock bypass-permissions mode off with `disable_bypass_permissions_mode = true`.
- Headless runs are saved as sessions. `grok agent stdio` is the Agent Client Protocol entry point of Grok Build, separate from Claude Code, OpenAI Codex and OpenCode integrations (see the anthropic-claude-code-*, openai-codex and opencode-usage skills).

## Related

- [Headless and scripting](../references/terminal-ui/headless-scripting.md)
- [CLI reference](../references/terminal-ui/cli-reference.md)
- [ACP](../references/terminal-ui/acp.md)
- [Permissions](../references/terminal-features/permissions.md)
- [Enterprise security controls](../references/terminal-ui/enterprise-security-controls.md)
