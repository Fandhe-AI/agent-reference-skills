---
source: https://docs.grok.com/build/modes-and-commands
---

# Session modes

In the TUI, `Shift+Tab` cycles session modes: Agent → Plan → Ask → Auto (when available) → Always-approve.

## Signature / Usage

Snippet taken from https://docs.grok.com/build/modes-and-commands

```text
/plan [description]
```

## Options / Props

| Mode | Behavior | Enter / toggle |
| --- | --- | --- |
| Plan | Planning first: only Markdown files can be edited until you approve. That file-edit gate is independent of the permission mode (ask, auto, or always-approve). | `/plan [description]` or `Shift+Tab`; reopen a plan with `/view-plan` |
| Ask | Answers questions about your code without changing it. Grok can read and search the project, call MCP tools, and start subagents. File edits, deletes, and shell commands are refused, for subagents too, and neither auto nor always-approve lifts that. | Enter and leave with `Shift+Tab`; status shows `ask` |
| Auto | Uses a classifier to auto-approve safe tools; dangerous ones may still prompt. | `/auto-review` or `Shift+Tab` when the feature is enabled |
| Always-approve | Skips permission prompts for tool calls (`deny` rules and hooks still apply). | `/always-approve` or `Shift+Tab`, or start with `grok --always-approve` |

## Notes

- MCP tools are not restricted in Ask mode, so one that writes to an outside service can still run under your permissions.
- Ask mode is separate from the Ask permission mode, which prompts before a tool call runs.
- Modes, allow/deny rules, and how they relate to the sandbox are described in the official Permissions page (`/build/features/permissions`), outside this category.
- Grok Build's modes and permissions are its own; they are not the same as Claude Code's permission modes or OpenAI Codex's approvals (see anthropic-claude-code-admin, openai-codex).
- Source: https://docs.grok.com/build/modes-and-commands (retrieved 2026-12-07)

## Related

- [Slash commands](./slash-commands.md)
- [Keyboard shortcuts](./keyboard-shortcuts.md)
- [Goals](./goals.md)
- [Enterprise security controls](./enterprise-security-controls.md)
