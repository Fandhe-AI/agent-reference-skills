---
source: https://docs.grok.com/build/agents-window/cloud-agent/self-hosted/pool
---

# Pool worker hooks, labels, MCP servers, and home folder config

How Self-Hosted Machines workers load hooks, routing labels, MCP servers, and Grok Build config from the worker's home folder.

## Signature / Usage

Labels via CLI flags:

```bash
cursor-agent worker \
  --pool \
  --label team=backend \
  --label env=production \
  start
```

Labels via JSON file:

```json
{
  "team": "backend",
  "env": "production",
  "capabilities": ["docker", "gpu"]
}
```

```bash
cursor-agent worker --pool --labels-file labels.json start
```

Labels via TOML file:

```toml
team = "backend"
env = "production"
capabilities = ["docker", "gpu"]
```

```bash
cursor-agent worker --pool --labels-file labels.toml start
```

Labels via environment variable:

```bash
export CURSOR_WORKER_LABELS_FILE=/path/to/labels.json
cursor-agent worker --pool start
```

## Options / Props

MCP transport routing:

| Transport | Runs on | Use case |
|---|---|---|
| Command (stdio) | Worker | The MCP process starts on the worker and can reach private networks, internal APIs, and services behind your firewall. |
| HTTP / SSE (url) | Grok Build backend | Grok Build handles OAuth, session caching, and auth for HTTP-based MCP servers. |

## Notes

- Source: https://docs.grok.com/build/agents-window/cloud-agent/self-hosted/pool (retrieved 2026-12-07)
- Hooks, rules, skills, subagents, plugins, and MCP here are Grok Build features of self-hosted workers; they are not Claude Code (skills `anthropic-claude-code-extend`), Codex (`openai-codex`), or OpenCode (`opencode-usage`) equivalents even where file names such as `~/.agents/skills/` coincide.

### Hooks

Workers run command-based hooks during sessions, loaded from:

- **Project hooks**: `.cursor/hooks.json` and referenced scripts in the repository or workspace directory the worker uses (git checkout, a `--worker-dir` root, or an any-repo directory).
- **User hooks**: `~/.cursor/hooks.json` in the home folder of the account the worker runs as.
- **Machine-wide hooks**: `/etc/cursor/hooks.json` on Linux, `/Library/Application Support/Cursor/hooks.json` on macOS, or `C:\ProgramData\Cursor\hooks.json` on Windows.
- **Team and enterprise-managed hooks**: on Enterprise, hooks configured in the web dashboard (https://grok.com/dashboard/rules/hooks).
- **Worker flags**: `--on-session-start <command>` and `--on-session-end <command>` each add one `sessionStart` or `sessionEnd` command without editing `.cursor/hooks.json`.

Cloud Agent limits also apply: command-based hooks only (prompt-based hooks do not run); no IDE-only hooks (Tab hooks `beforeTabFileRead`, `afterTabFileEdit`, and `workspaceOpen`). `sessionStart` and `sessionEnd` run on Self-Hosted Machines workers when a session claims the worker and when that claim is released; managed Cloud Agents skip them. On a claim, the `sessionStart` input lists the run's repositories: `repo_urls` is an array of URLs; `repos` has one entry per repository with `repo_url`, `primary` (`true` for the repository the run routed on), and `ref` when the request pinned a branch or commit. With agent CLI `2026.11.19` or later, tool, shell, and MCP hooks receive `conversation_id`, `session_id`, `generation_id`, `model`, and `user_email`, and `stop` receives the turn's token counts.

### Labels

Labels are key-value pairs that describe a worker and control how sessions route to the right pool. The `repo` and `pool` labels are reserved: `repo` comes from the worker directory's git remote when present; `pool` is set by `--pool`. Don't set either manually. Use CLI flags for quick testing, a JSON or TOML file for production.

### MCP servers

For private-network endpoints use the command (stdio) transport. Configure MCP servers for workers at cursor.com/agents, as for hosted Cloud Agents. Command (stdio) servers bundled in local plugins on the worker also run on the worker; URL servers in local plugins don't load. A worker also starts the servers in its own `~/.cursor/mcp.json`: command servers, and URL servers on `localhost`, a `127.x.x.x` address, or `[::1]`. It reads the file at worker start, so restart after editing; other URL servers must be configured at cursor.com/agents.

Hooks fired for an MCP call depend on where the server runs: for servers the worker runs, `preToolUse`, `beforeMCPExecution`, `afterMCPExecution`, and `postToolUse` fire; for URL servers on Grok Build's backend only `preToolUse` and `postToolUse` fire, and `postToolUse` gets a redacted result. Grok Build doesn't connect to an HTTP server whose URL still contains an unfilled variable. Adding a server to the MCP Allowlist approves it but doesn't distribute it to agents.

### Home folder config

A worker reads config from the home folder of the account it runs as:

- **Skills** in `~/.cursor/skills/` reach the agent and appear in the `/` menu; skills in `~/.agents/skills/` reach the agent but aren't listed in the menu.
- **Commands** in `~/.cursor/commands/` appear in the `/` menu.
- **Subagents** in `~/.cursor/agents/`. When two subagents share a name, the repository's wins, then the home folder's, then a plugin's.
- **Rules** in `~/.cursor/rules/` (`.mdc` files) with the same `alwaysApply`, `globs`, and `description` behavior as project rules. Relative globs match from the home folder (`**/*.ts`); for a worker directory outside home use an absolute glob such as `/srv/repos/**/*.ts`.
- **Hooks** in `~/.cursor/hooks.json`.
- **Local plugins** in `~/.cursor/plugins/local/` with their skills, rules, subagents, and command (stdio) MCP servers; URL MCP servers and hooks in local plugins don't load. Workers load local plugins only if your team allows local plugin imports (off by default on Enterprise). A local plugin with the same name as an installed plugin wins.

Home rules, subagents, local plugins, and the `/` menu entries for home skills and commands need agent CLI `2026.11.19` or later on the worker; run `agent update` and restart the worker. The worker decides once, when a claim starts, whether to load home rules, subagents, and local plugins; a change applies from the next claim. It loads none of the three when it can't write its config folder (`CURSOR_CONFIG_DIR`, else `$XDG_CONFIG_HOME/cursor`, else `~/.cursor`) or hasn't saved fresh settings from Grok Build recently. A worker's home folder persists across claims and is trusted like the rest of your team's worker setup: anything an agent writes to `~/.cursor` applies to later claims on the same machine, and local plugins can bundle command (stdio) MCP servers, so a plugin written in one claim can run commands in later ones. To keep claims apart, start a fresh worker for each claim with the worker controller.

## Related

- [self-hosted-pool.md](./self-hosted-pool.md)
- [self-hosted-worker-controller.md](./self-hosted-worker-controller.md)
- [self-hosted-my-machines.md](./self-hosted-my-machines.md)
