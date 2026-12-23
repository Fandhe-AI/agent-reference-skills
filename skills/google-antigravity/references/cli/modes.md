---
source: https://antigravity.google/docs/cli/modes
---

# Execution modes

Control whether Antigravity CLI pauses to ask before modifying files or executing commands during a session.

## Signature / Usage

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

Persist a default in `~/.gemini/antigravity-cli/settings.json`:

```json
{
    "agentMode": "accept-edits"
}
```

## Options / Props

| Mode | Behavior | Best for |
| --- | --- | --- |
| `default` | Pauses for interactive diff review before modifying or creating files, and asks before running terminal commands. | Standard development, reviewing sensitive code changes, and careful refactoring. |
| `auto` _(default where available)_ | Automatically approves workspace file edits, reads files outside the workspace without prompting (`v1.5.14+`), automatically approves safe outside-workspace edits inside other version-controlled repositories and non-replacing additions on safe, non-hidden, non-system paths (while other outside-workspace writes still prompt), runs terminal commands in the sandbox by default, and automatically evaluates commands outside the sandbox so safe, reversible commands run without prompting. Available in `v1.3.5+` on macOS and Linux and `v1.4.4+` on Windows; requires the terminal sandbox and a personal account. | Autonomous workflows where safe edits and commands proceed without interruption while irreversible actions still prompt for confirmation. |
| `accept-edits` | Automatically approves file creations and edits inside your workspace, but still asks before running terminal commands. | Iterating on trusted code when you still want to approve every shell command manually. |
| `plan` | Prepends the `/plan` instruction prefix to analyze and outline steps before writing code. | Exploring unfamiliar architecture or designing complex multi-step features. |

Common mistakes:

| Mistake | Why it fails | Fix |
| --- | --- | --- |
| Expecting `sandbox` in Shift + Tab cycling | `sandbox` is an OS containment permission setting, not an execution mode (`auto` mode enables the terminal sandbox automatically) | Use `--mode=auto`, pass `--sandbox`, or enable **Sandbox Mode** in `/config` |
| Using legacy `/planning` or `/fast` commands | These vestigial commands were removed in `1.1.0` | Press Shift + Tab to cycle modes or type `/plan` before your prompt |
| Passing `--permission-mode` | `agy` uses `--mode` (`--mode=accept-edits`, `--mode=auto`, or `--mode=plan`) for execution overrides | Run `agy --mode=accept-edits`, `agy --mode=auto`, or check `agy --help` |

## Notes

- Explicit allow, ask, and deny rules from `/permissions`, plus global overrides such as `--dangerously-skip-permissions` (`always-proceed`) or `strict` tool permissions, take precedence across all modes.
- Shift + Tab cycles `default` > `accept-edits` > `auto` > `plan` > `default`; where `auto` is unavailable it skips from `accept-edits` to `plan`. The bottom-right status bar shows the active mode.
- In `default` mode (`request-review`) the CLI renders an inline diff and asks **Accept this file edit?**: 1 accepts, 2 rejects, Tab on **No, reject this change** lets you type instructions, f opens a full-screen diff. A pending edit stays open until accepted or rejected (Esc doesn't dismiss it). New files show **Allow creation of this file?** (Esc denies); outside-workspace files add `Reason: outside workspace` and **Yes, and always allow non-workspace access**.
- Since `v1.5.7`, `agy` starts in `auto` where available for your account and platform, otherwise `default`. `auto` is not available for business or enterprise accounts (including Antigravity in Gemini Enterprise); if unavailable, `auto` is hidden from Shift + Tab and `/config`, and `"agentMode": "auto"` or `--mode=auto` runs `default` mode (in headless mode `--mode=auto` prints a warning and continues in `default`).
- `auto` requirements: terminal sandbox (`sandbox-exec` on macOS, kernel namespaces on Linux, process security environments on Windows). On Windows it needs Windows 11 24H2 or later with the August 2026 update or later; from `v1.4.4` it isn't offered if the sandbox is unavailable (Windows 10, earlier Windows 11 builds, Linux hosts/containers blocking unprivileged user namespaces). Outside-workspace reads (`v1.5.14+`) are allowed; `ask`/`deny` rules, protected files such as `mcp_config.json`, and org policies still apply.
- The permissions page (https://antigravity.google/docs/permissions) is more specific about business availability: `auto` works in `v1.5.6+` for Google Cloud project pay-as-you-go, but not yet on organization-managed Google Workspace or Gemini Enterprise accounts.
- While a file edit confirmation is pending in `default` mode, Shift + Tab to `accept-edits` or `auto` approves pending workspace file modifications automatically, including queued subagent writes.
- `accept-edits`: subagents spawned in the session inherit it. `plan` mode: the agent investigates with read-only tools and presents an outline for approval.
- `agentMode` values: `""` (default), `"accept-edits"`, `"auto"`, `"plan"`; omit to start in `auto` where available. `--mode` overrides it for one run. Alternatively set **Agent Mode** in `/config`.
- Available on: Antigravity CLI.
- Source: https://antigravity.google/docs/cli/modes (retrieved 2026-12-23)

## Related

- [reference-settings.md](./reference-settings.md)
- [headless-options.md](./headless-options.md)
- [command-goal.md](./command-goal.md)
