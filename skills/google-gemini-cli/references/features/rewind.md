---
source: https://geminicli.com/docs/cli/rewind
---

# Rewind

The `/rewind` command goes back to a previous state in the conversation and, optionally, reverts file changes made by the AI during those interactions.

## Signature / Usage

Type `/rewind` into the input prompt and press Enter (or press `Esc` twice):

```text
/rewind
```

## Options / Props

After selecting an interaction (Up/Down arrows, most recent at the bottom; a preview shows the user prompt and the number of files changed; Enter to confirm), a dialog offers up to these options:

| Option | Description |
| --- | --- |
| Rewind conversation and revert code changes | Reverts both the chat history and the file modifications to the state before the selected interaction. |
| Rewind conversation | Only reverts the chat history. File changes are kept. |
| Revert code changes | Only reverts the file modifications. The chat history is kept. |
| Do nothing (esc) | Cancels the rewind operation. |

If no code changes were made since the selected point, the options related to reverting code changes are hidden.

## Notes

- Destructive action for the current session history and potentially your files.
- When you rewind the conversation, the model loses all memory of the removed interactions. If you only revert code changes, you may need to tell the model the files changed.
- Only file changes made by the AI's edit tools are affected; manual edits and changes triggered by the shell tool (`!`) are not undone.
- Rewind works across chat compression points by reconstructing the history from stored session data.
- Gemini CLI `/rewind` is distinct from Claude Code (anthropic-claude-code-* skills), OpenAI Codex (openai-codex) and OpenCode (opencode-usage) rewind/undo features.
- Source: https://geminicli.com/docs/cli/rewind (v0.72.1, retrieved 2026-12-07)

## Related

- [Checkpointing](./checkpointing.md)
- [Git worktrees](./git-worktrees.md)
