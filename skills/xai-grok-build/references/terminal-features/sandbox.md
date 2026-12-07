---
source: https://docs.grok.com/build/features/sandbox
---

# Sandbox

The sandbox limits what the agent process and its children can read, write, and reach on the network (Landlock on Linux, Seatbelt on macOS). Off by default. Permissions gate whether a tool call runs; the sandbox limits what an approved call can do. This page covers the Terminal UI; the Agents Window has its own sandbox page.

## Signature / Usage

Define named profiles in `~/.grok/sandbox.toml` or project `.grok/sandbox.toml`:

```text
[profiles.my-profile]
extends = "workspace"
restrict_network = true
deny = ["/secrets", "**/.env", "**/*.pem"]
```

Select with `--sandbox my-profile` or `[sandbox] profile`. Built-in names cannot be redefined for selection.

## Options / Props

### Profiles

| Profile | Filesystem read | Filesystem write | Child network | Use case |
| --- | --- | --- | --- | --- |
| `off` | Unrestricted | Unrestricted | Allowed | No sandbox (default) |
| `workspace` | Everywhere | CWD, `~/.grok/`, temp | Allowed | Normal development |
| `devbox` | Everywhere | Top-level dirs except `/data` | Allowed | Cloud devbox environments |
| `read-only` | Everywhere | `~/.grok/` and temp only | Blocked | Code review, auditing |
| `strict` | CWD and system paths | CWD, `~/.grok/`, temp | Blocked | Untrusted repositories |

### Enable a profile

| Mechanism | Example |
| --- | --- |
| CLI | `grok --sandbox workspace` |
| Config | `[sandbox] profile = "workspace"` in `~/.grok/config.toml` |
| Env | `GROK_SANDBOX=workspace` |
| Managed pin | `requirements.toml` (can override CLI); see Enterprise docs |

### Limitations

| Limitation | Detail |
| --- | --- |
| Child network | Enforced on Linux only; no-op on macOS for `read-only` / `strict` |
| Credentials | Built-ins do not permanently protect paths such as `~/.ssh`; use a custom `deny` list |
| `~/.grok/` | Stays writable under sandboxed profiles so sessions can persist |
| In-process network | Model API and web tools are not blocked by child-network settings |

## Notes

- Field details for custom profiles are in the Settings Reference (https://docs.grok.com/build/settings/reference).
- For untrusted trees, pair a strict profile with narrow permission allows (or headless `dontAsk`).
- Grok Build's sandbox is a separate product feature from Claude Code sandboxing (anthropic-claude-code-admin skill), OpenAI Codex sandbox (openai-codex skill), and OpenCode (opencode-usage skill); profiles and config files differ.
- Source: https://docs.grok.com/build/features/sandbox (retrieved 2026-12-07)

## Related

- [Permissions](./permissions.md)
- [Remote control](./remote-control.md)
