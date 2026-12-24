---
source: https://docs.grok.com/build/features/sandbox
---

# Terminal UI sandbox profile and permission rules

Limit what an approved tool call can do with a sandbox profile, and decide which tool calls may run with permission rules.

## Signature / Usage

Enable a profile from the CLI, config, or environment:

```text
grok --sandbox workspace
[sandbox] profile = "workspace"
GROK_SANDBOX=workspace
```

Define a custom profile in `~/.grok/sandbox.toml` or project `.grok/sandbox.toml`:

```toml
[profiles.my-profile]
extends = "workspace"
restrict_network = true
deny = ["/secrets", "**/.env", "**/*.pem"]
```

Set the default permission mode (user config only, not project `.grok/config.toml`):

```toml
[ui]
permission_mode = "auto" # or "ask" | "always-approve"
```

Allow and deny rules:

```toml
[permission]
rules = [
  { action = "allow", tool = "bash", pattern = "git *" },
  { action = "allow", tool = "read" },
  { action = "deny",  tool = "bash", pattern = "rm -rf *" },
]
```

## Options / Props

| Profile | Filesystem read | Filesystem write | Child network | Use case |
| --- | --- | --- | --- | --- |
| `off` | Unrestricted | Unrestricted | Allowed | No sandbox (default) |
| `workspace` | Everywhere | CWD, `~/.grok/`, temp | Allowed | Normal development |
| `devbox` | Everywhere | Top-level dirs except `/data` | Allowed | Cloud devbox environments |
| `read-only` | Everywhere | `~/.grok/` and temp only | Blocked | Code review, auditing |
| `strict` | CWD and system paths | CWD, `~/.grok/`, temp | Blocked | Untrusted repositories |

## Notes

- The sandbox is off by default (Landlock on Linux, Seatbelt on macOS). Child-network blocking is enforced on Linux only; it is a no-op on macOS for `read-only` / `strict`.
- Built-in profiles do not permanently protect paths such as `~/.ssh`; use a custom `deny` list. Built-in names cannot be redefined for selection.
- `permission_mode = "always-approve"` skips tool-call approval; use it only in a disposable environment, ideally together with a sandbox profile.
- A remembered "always allow" grant still prompts for dangerous patterns such as `rm` and `git push`, but an explicit config or CLI allow rule auto-approves them: the `git *` rule above also covers `git push` unless you add a deny. `deny` rules and PreToolUse hooks still apply under always-approve.
- `deny` always wins over `allow`. `--allow` / `--deny` take the same patterns per invocation.
- For untrusted trees, pair a strict profile with narrow permission allows (or headless `dontAsk`).
- These are Grok Build settings, separate from Claude Code permissions and sandboxing, OpenAI Codex approvals and sandbox, and OpenCode permissions.
- Source: https://docs.grok.com/build/features/sandbox (retrieved 2026-12-24)
- Source: https://docs.grok.com/build/features/permissions (retrieved 2026-12-24)

## Related

- [MCP servers config](./config-toml-mcp-servers.md)
- [sandbox reference](../references/terminal-features/sandbox.md)
- [permissions reference](../references/terminal-features/permissions.md)
- [settings-toml-tools-sandbox reference](../references/terminal-ui/settings-toml-tools-sandbox.md)
