---
source: https://antigravity.google/docs/cli/conversations
---

# Managing conversations

Resume prior development threads, scope histories to local workspaces, fork, rewind, or compact sessions.

## Signature / Usage

```text
/fork
/fork <project_id>
```

Alias of `/fork`: `/branch`. Other session commands: `/resume` (aliases `/switch`, `/conversation`), `/rewind` (alias `/undo`), `/compact`.

```text
/rewind
```

```text
/compact
```

## Options / Props

Transcript mode keys (Antigravity CLI `v1.5.19` and later; press Esc twice on an empty prompt while the agent is idle):

| Key | Action |
| --- | --- |
| / | Search the conversation. Press n or Shift + N to go to the next or previous match. |
| \[ / \] | Jump to the previous or next prompt that you sent. |
| r | Rewind the conversation to a prompt. |
| j / k | Scroll down or up. |
| g / Shift + G | Jump to the top or bottom of the conversation. |
| Esc | Clear the search. If there’s no search, close transcript mode. |
| q | Close transcript mode. |

## Notes

- Workspace scoping: the CLI scopes conversation histories to the current working directory; `agy` only displays and resumes sessions for that repository or subdirectory.
- Resuming: interactive Session Picker (`/resume`), direct resume by ID (`/resume <conversation-id>`, full ID or unique prefix), and flags `agy -c` / `agy --continue`. In the picker press Ctrl + F to toggle flat or workspace-grouped view (or set `pickerGrouping` in `/config`).
- `/fork` clones the conversation history up to the current turn into a new independent session and prints a `/resume <conversation-id>` command for the original thread. With `<project_id>` the CLI loads `~/.gemini/config/projects/<project_id>.json`, attaches the fork to that project, and syncs its local resource directories. Forking clones the conversation thread, not your Git checkout; use Git branches or stash to isolate files.
- `/rewind`: use ↑/↓ to choose a message and press Enter. The conversation rewinds to just before that message and the message text returns to the prompt. In the CLI, `/rewind` also reverts file changes made after that point; commit or copy edits first to keep them. In the Antigravity App, the **Confirm Undo** dialog has a **Revert file changes** checkbox for conversation-only rewind.
- Transcript mode: first Esc shows a hint, second opens the view. In full-screen (alt-screen) mode it opens transcript mode; in inline mode it opens the chat-only rewind picker (only if there are prompts to rewind to). To rewind, press r once to highlight a prompt, then r again (one r if already chosen with \[ or \]). Files stay as they are.
- `/compact` summarizes the conversation into a checkpoint; text after it (for example, `/compact Now add unit tests for the new handler`) compacts then continues. Run `/context` afterward to inspect token breakdown.
- Saved-conversation housekeeping (`agy conversations list|clean|compact`) is in conversations-subcommand.md.
- Available on: Antigravity CLI.
- To monitor multiple parallel sessions side by side, search full conversation text, and keep work running after you close a terminal, use Agent View (`agy agentview`, `v1.6.0+`; see [agent-view.md](./agent-view.md)).
- Source: https://antigravity.google/docs/cli/conversations (retrieved 2026-12-26)

## Related

- [agent-view.md](./agent-view.md)
- [conversations-subcommand.md](./conversations-subcommand.md)
- [command-compact.md](./command-compact.md)
- [modes.md](./modes.md)
