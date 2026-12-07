---
source: https://docs.grok.com/build/agents-window/agent/plan-mode
---

# Agents Window plan mode

Plan Mode creates detailed implementation plans before writing any code. Agent researches your codebase, asks clarifying questions, and generates a reviewable plan you can edit before building.

## Signature / Usage

Press the shortcut from the chat input to rotate to Plan Mode. In the Terminal UI the following commands also apply:

```text
/plan <description>
```

```text
/view-plan
```

## Options / Props

### Terminal UI differences

| Item | Description |
| --- | --- |
| `/plan` | Enters Plan Mode. `/plan <description>` enters Plan Mode and starts a turn. |
| Approval screen | When planning finishes, the TUI opens an approval screen. Auto and always-approve do not skip that review. |
| `/view-plan` | Reopen a saved plan. |
| Editing | Only Markdown files may be edited until you approve the plan. |
| Leaving | Leave Plan Mode with `Shift+Tab` when idle, or with `q` on the approval screen. |

## Notes

- Press `Shift+Tab` from the chat input to rotate to Plan Mode. Grok Build also suggests it automatically when you type keywords that indicate complex tasks. You can also use the mode picker dropdown in Agent.
- Flow in the Agents Window: clarifying questions, codebase research, comprehensive plan, review and edit through chat or markdown files, click to build. Plans are saved by default in your home directory; click "Save to workspace" to move one into the workspace.
- Best for complex features with multiple valid approaches, tasks touching many files or systems, unclear requirements, and architectural decisions. For quick changes, jump straight to Agent mode.
- Starting over: revert the changes, refine the plan to be more specific, and run it again.
- Plan Mode works the same way in the Agents Window and the Terminal UI, differing only in its UI. The Terminal UI page is https://docs.grok.com/build/features/plan-mode. The TUI agent can also enter Plan Mode on its own when a task looks ambiguous.
- Distinct from Claude Code, OpenAI Codex, and OpenCode plan modes; this page describes Grok Build only.
- Source: https://docs.grok.com/build/agents-window/agent/plan-mode (retrieved 2026-12-07)

## Related

- [Debug mode](./debug-mode.md)
- [Agent overview](./agent-overview.md)
- [Quickstart](./quickstart.md)
