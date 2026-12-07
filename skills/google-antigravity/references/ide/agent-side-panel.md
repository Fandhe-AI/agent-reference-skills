---
source: https://antigravity.google/docs/ide/agent-side-panel
---

# Agent side panel

The **Agent** side panel in the editor is where you work directly with the agent: start conversations, switch between them, search, and review the agent's work per turn. Available on: IDE extensions (VS Code, Visual Studio, Eclipse), Antigravity IDE.

## Signature / Usage

In the prompt input, type these characters to add context or run actions:

```text
@
/
```

As the conversation progresses, the panel shows the agent's work for each turn (expand **Worked for** to see the individual steps), its reply, and a summary of the files it changed with a **Review** button. While edits are waiting for your review, a bar above the prompt input (for example, **1 File With Changes**) lists each edited file with **Reject all** and **Accept all** buttons, and the edits are highlighted inline in the editor so you can review each change.

## Options / Props

| Control | Description |
| --- | --- |
| Panel header | Start a new conversation, open the sidebar to switch between your conversations, and search across conversations. |
| `@` | Mention files and other context. |
| `/` | Run actions. |
| **+** | Add files, folders, and other context. |
| Model picker | Select between different models. |
| **Review** | On a turn's summary of changed files; opens the changes in the editor. |
| **Reject all** / **Accept all** | In the bar above the prompt input while edits are pending. |

## Notes

- The panel is not Claude Code, OpenAI Codex, or OpenCode; see the anthropic-claude-code-surfaces, openai-codex, and opencode-usage skills for those products.
- Source: https://antigravity.google/docs/ide/agent-side-panel (retrieved 2026-12-07)

## Related

- [review-changes-editor](./review-changes-editor.md)
- [extensions](./extensions.md)
