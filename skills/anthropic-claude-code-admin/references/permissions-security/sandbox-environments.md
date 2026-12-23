<!-- source: https://code.claude.com/docs/en/sandbox-environments.md / last verified: 2026-12-23 -->

# Choose a sandbox environment

Compares Claude Code isolation options — from the built-in per-command Bash sandbox to a fully separate virtual machine — and how to pick one for a threat model.

## Signature / Usage

Sandbox runtime on Linux, WSL2 and macOS. In a fresh environment, create Claude Code's configuration paths, install the runtime under a prefix outside every path you allow writes to, then launch from the project directory:

```bash
mkdir -p ~/.claude && { [ -f ~/.claude.json ] || echo '{}' > ~/.claude.json; }
```

```bash
npm install -g @anthropic-ai/sandbox-runtime
```

```bash
srt claude
```

## Options / Props

| Approach | What is isolated | Requires Docker | Setup effort |
|---|---|---|---|
| Sandboxed Bash tool | Bash, PowerShell, and Monitor tool commands and their child processes | No | Minimal (macOS) / low (Linux, WSL2) |
| Sandbox runtime (`@anthropic-ai/sandbox-runtime`) | Whole Claude Code process: file tools, MCP servers, hooks | No | Low |
| Dev container | Full development environment | Yes | Medium |
| Custom container | Full development environment | Yes | Medium–high |
| Virtual machine | Full operating system | No | High |
| Cloud sessions | By default, shell commands and file edits in a VM hosted by Anthropic | No | None (needs a Claude subscription; a connected GitHub account to clone a GitHub repository, unless `claude --cloud` bundles and uploads your local repository) |

| Goal | Start with |
|---|---|
| Reduce permission prompts outside auto mode on your own machine | Sandboxed Bash tool in auto-allow mode, configured with `/sandbox` (the default mode, with regular permissions, still asks) |
| Unattended work with `--dangerously-skip-permissions` / auto mode | Dev container, any container/VM, or the sandbox runtime |
| Isolate MCP servers and hooks too, without Docker | Sandbox runtime |
| Standardize across a team | Dev container committed to the repo |
| No local setup device | Cloud session (needs a Claude subscription, and a connected GitHub account to clone a GitHub repository) |
| Require isolation for every developer in your organization | Enforce isolation across an organization (built-in Bash sandbox via managed settings; dev containers / custom containers / VMs need device management or software allowlisting) |
| Native Windows host | A container or VM, or run the Bash sandbox inside WSL2 |

## Notes

- The sandboxed Bash tool alone does **not** cover file tools (Read/Edit/WebFetch — gated by permission rules instead), MCP servers, or hooks, which run unconstrained on the host; use the sandbox runtime or a container/VM to put the whole process behind one OS boundary.
- With `--dangerously-skip-permissions`, Claude acts without asking first, though the actions no mode auto-approves still apply; always run it inside a container, a VM, or the sandbox runtime, as a non-root user on Linux and macOS.
- Auto mode's classifier is a per-action control, not an isolation boundary; it adds defense in depth but doesn't require an isolation boundary the way `--dangerously-skip-permissions` does.
- Sandbox runtime: denies network by default and confines writes to built-in runtime paths. Configure `~/.srt-settings.json` (or a file passed with `--settings`) to allow writes to the project directory, `~/.claude`, `~/.claude.json` and the runtime-file directory (`/tmp` on Linux and WSL2, `/private/tmp` on macOS, unless `CLAUDE_CODE_TMPDIR` is set), and to allow `api.anthropic.com` (or your provider; keep it on third-party providers for the WebFetch safety check), `claude.ai` and `platform.claude.com`. Linux and WSL2 need `bubblewrap`, `socat` and `ripgrep`.
- Sandbox runtime protections: `denyWrite` takes precedence over `allowWrite`; at the project root `.git/hooks`, `.git/config` (unless `filesystem.allowGitConfig: true`), `.mcp.json`, `.claude/commands`, `.claude/agents` and shell startup files are denied. Deny other configuration paths you granted writes to with `denyWrite`, or a sandboxed session can persist hooks, permission rules or MCP servers that later run unsandboxed.
- Sandbox runtime start-up behavior: if `~/.srt-settings.json` doesn't exist and no `--settings` is passed, the runtime still starts with defaults (network blocked; writes confined to built-in runtime paths such as `/tmp/claude`, `~/.npm/_logs`, `~/.claude/debug`), so a clean start doesn't prove settings loaded. If the settings file exists but is empty, unreadable, or invalid, or a `--settings` file doesn't exist, the runtime refuses to start. On Linux/WSL2 write grants apply only to paths that already exist (create `~/.claude` and `~/.claude.json` first) and the deny list is built once at launch. The runtime is a beta research preview whose config format may change. After unattended runs, review the paths you kept writable (and on Linux/WSL2 anything the session created).
- Cloud sessions: Anthropic-managed VM; a proxy holds your GitHub token outside the sandbox and issues scoped credentials inside it. Sessions routed to a self-hosted environment run on your infrastructure, where isolation, egress control, and git credentials are your responsibility.
- Organizational enforcement: only the built-in Bash sandbox is enforceable by Claude Code itself (via managed settings); dev containers/custom containers/VMs require external device-management or software-allowlisting tools.
- Native Windows hosts: use a container/VM, or run the Bash sandbox inside WSL2.
- Anyone who can choose the commands Claude runs can get around the sandboxed Bash tool. With any approach, a session that can reach the network can leak data Claude can read.
- Source: https://code.claude.com/docs/en/sandbox-environments.md (fetched 2026-12-23)

## Related

- [sandboxing](./sandboxing.md)
- [permission-modes](./permission-modes.md)
- [security](./security.md)
