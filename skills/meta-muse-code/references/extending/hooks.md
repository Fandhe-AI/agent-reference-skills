---
source: https://dev.meta.ai/docs/muse-code/extending
---

# Hooks

Wire your own shell commands into Muse Code's lifecycle. A hook binds a shell command to a lifecycle event. When the event fires, Muse Code runs the command and acts on its result: enforce a check, format code, or block an action before it happens, without a change to the agent itself.

## Signature / Usage

The source gives no hook configuration example. The only file locations it names:

```text
<project-root>/.muse/hooks.json
```

## Options / Props

Hooks come from three sources:

| Source | Location |
| --- | --- |
| Project | Committed to the repo at `<project-root>/.muse/hooks.json`. |
| User | Machine-wide hooks, defined in your [settings](https://dev.meta.ai/docs/muse-code/configuration#settings-file). |
| Managed | A file that the `managed_hooks_path` setting points to, for centrally administered hooks. |

Lifecycle events (a hook binds to exactly one): `SessionStart`, `UserPromptSubmit`, `PreToolUse`, `PermissionRequest`, `PostToolUse`, `PostToolUseFailure`, `PostToolBatch`, `PreLLMCall`, `PostLLMCall`, `PreCompact`, `PostCompact`, `SubagentStart`, `SubagentStop`, `Notification`, `Stop`, `StopFailure`, and `SessionEnd`.

| Event | Behavior stated in the source |
| --- | --- |
| `PostToolUseFailure` | Runs when a tool call fails or crashes. |
| `PostToolBatch` | Runs once after each committed batch of tool calls and receives them in order; it can block the batch with a reason, stop the turn, or add context. |
| `StopFailure` | Runs once when a turn ends in a final model failure, and receives the failure category and safe details. |
| `Notification` | Fires when the agent needs your approval, so a hook can alert you. |
| `SessionEnd` | Runs during orderly session termination. It is observational: its output cannot block termination, inject context for a later request, or stop the session. |

## Notes

- Project hooks run only after you trust the project folder. User hooks run from your own settings without a separate hook-level trust step. Managed hooks also run without a project-trust step, so whoever controls the managed hooks file controls what executes.
- Warning: hooks run outside the sandbox. Only add hooks whose commands you've read. A hook's command runs directly through your shell, outside the [sandbox and approval](https://dev.meta.ai/docs/muse-code/permissions) that govern the agent's own tools. The only hardening is a cleared environment with a small allowlist.
- Muse Code discovers and validates hooks at session startup. A malformed project or managed hook file contributes no handlers from that source and produces a startup warning. A malformed user settings file fails settings validation. Unsupported events, matchers, or handlers skip the affected entry and produce a source-specific warning.
- There is no active `muse hooks` command family or per-hook trust command. Fix the reported configuration and start a new session to reload it.
- Changelog 1.5.5 adds that `/compact` runs `PreCompact` hooks, and that compaction hooks can use the `auto` matcher.
- The source page does not document the hook file schema (matchers, handler fields); none is stated here.
- Muse Code hooks are distinct from Claude Code hooks (anthropic-claude-code-extend), OpenAI Codex hooks (openai-codex) and OpenCode plugins (opencode-usage).
- Source: https://dev.meta.ai/docs/muse-code/extending (retrieved 2026-12-24)
- Source: https://dev.meta.ai/docs/muse-code/changelog (retrieved 2026-12-24)

## Related

- [skills.md](./skills.md)
- [mcp-servers.md](./mcp-servers.md)
- [headless-and-ci.md](./headless-and-ci.md)
