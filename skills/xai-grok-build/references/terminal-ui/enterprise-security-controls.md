---
source: https://docs.grok.com/build/enterprise
---

# Enterprise: security controls

Enterprise-only policy: pinning, headless permission modes, and locking always-approve off. Day-to-day permissions (modes, allow/deny rules) and sandbox profiles apply to individual machines as well as managed deployments.

## Signature / Usage

Pin a sandbox profile in `requirements.toml`:

```text
[sandbox]
profile = "workspace"
```

Example headless run:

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

Locking bypass-permissions mode:

```text
[ui]
disable_bypass_permissions_mode = true
```

## Options / Props

For CI and headless runs, two additional permission modes matter:

| Mode | Behavior | Typical use |
| --- | --- | --- |
| `dontAsk` | Silently deny anything without an explicit allow rule | Headless, CI |
| `acceptEdits` | Auto-approve file edits; prompt for shell commands | Semi-automated workflows |

## Notes

- Set `disable_bypass_permissions_mode = true` under `[ui]` to turn always-approve (bypass-permissions) off across the deployment. This blocks every way to switch it back on: the `--yolo` and `--permission-mode bypassPermissions` flags, the in-session toggles (Ctrl+O, `/always-approve`, and the Shift+Tab mode cycle), client-supplied yolo settings, and catch-all `allow` rules such as `*` or `**`. Deny rules still apply, and behavior is unchanged when no lock is set.
- To resist tampering, the lock is honored only from root-owned sources (`/etc/grok/requirements.toml` or the system layer), not from the user-writable `~/.grok/requirements.toml`. Claude Code's `managed-settings.json` `disableBypassPermissionsMode: "disable"` is **not** applied to grok's always-approve—grok honors that file's permission rules, MCP allowlists, and marketplace restrictions, but a developer's `--yolo` / `[ui] permission_mode` / runtime toggle still take effect. This keeps grok from inheriting a host's Claude Code lockdown (e.g. shared clusters hardened by AppSec); to disable always-approve in grok, set `disable_bypass_permissions_mode = true` in grok's own `requirements.toml`.
- Sandbox profiles, custom `sandbox.toml`, and how the sandbox relates to permissions are under the official Sandbox page (`/build/features/sandbox`); permissions (ask, auto, always-approve, CLI `--allow` / `--deny`, config rules) under Permissions (`/build/features/permissions`).
- Grok Build's permissions and sandbox are its own; they differ from Claude Code permissions/sandboxing, OpenAI Codex approvals/sandbox and OpenCode permissions (see anthropic-claude-code-admin, openai-codex, opencode-usage).
- Source: https://docs.grok.com/build/enterprise (retrieved 2026-12-07)

## Related

- [Session modes](https://docs.grok.com/build/modes-and-commands)
- [config.toml: permissions and features](https://docs.grok.com/build/settings/reference#toml-values)
- [config.toml: tools and sandbox](https://docs.grok.com/build/settings/reference#toml-values)
- [Enterprise configuration](./enterprise-configuration.md)
