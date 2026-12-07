---
source: https://docs.grok.com/build/features/plan-mode
---

# Terminal UI plan mode

In plan mode the agent explores the codebase and drafts a plan for your approval before it edits anything. This page covers the Terminal UI; the Agents Window has its own plan mode page.

## Signature / Usage

Enter plan mode with `/plan` (active on your next prompt); `/plan <description>` enters and starts a turn. Reopen a saved preview with `/view-plan`.

```text
/plan
/plan <description>
/view-plan
```

`Shift+Tab` also cycles modes: from Agent, one press lands on Plan (then Ask, Auto when available, then Always-approve).

## Options / Props

Plan review shortcuts:

| Shortcut | Action |
| -------- | ------ |
| `a` | Approve and start building (or approve with pending comments) |
| `s` | Request changes (type notes, then Enter) |
| `c` | Comment on the selected line or range |
| `q` | Quit plan and turn plan mode off |
| `Tab` | Focus between plan preview and prompt |

## Notes

- Use for ambiguous architecture, unclear requirements, or high-impact restructures. Skip for clear one-path changes, obvious bug fixes, renames, formatting, and pure research (use the explore subagent instead).
- The agent can enter plan mode on its own when a task looks ambiguous; that is not a permission prompt. Leave with `Shift+Tab` when idle, or with `q` on the approval screen.
- When planning finishes, the TUI opens a plan preview. Auto and always-approve do not skip this review. `/view-plan` has aliases `/show-plan` and `/plan-view`. An empty plan still opens this surface. Plan mode stays on until you approve or quit.
- Only Markdown files may be edited until you approve. Other edits are rejected, including under auto or always-approve. Reads, bash, and MCP still follow permission mode. Plan mode gates edit tools, not the shell; bash can still write via redirection.
- Edits by subagents are refused the same way. They inherit permission mode (including auto and always-approve).
- Status shows `plan` while planning and `plan approval` on the review screen. `Shift+Tab` always reaches plan mode with auto-review and always-approve off. After `/plan` in an open session, or when the agent enters plan mode itself, the `auto-review` or `always-approve` flag stays beside `plan` and `plan approval`.
- Grok Build's plan mode is a separate product feature from Claude Code plan mode (anthropic-claude-code skill), OpenAI Codex (openai-codex skill), and OpenCode plan agent (opencode-usage skill).
- Source: https://docs.grok.com/build/features/plan-mode (retrieved 2026-12-07)

## Related

- [Permissions](./permissions.md)
- [Subagents](./subagents.md)
