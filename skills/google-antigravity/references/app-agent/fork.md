---
source: https://antigravity.google/docs/fork
---

# Fork conversations

Branch an existing conversation into a new, independent conversation so you can test an alternative approach, compare two implementations side by side, or rewind to an earlier turn without modifying your original thread.

## Signature / Usage

In an interactive CLI session, run `/fork` (or its alias `/branch`) to branch the active conversation into a new conversation ID:

```text
# Branch the current conversation in the same project and folder
/fork

# Branch using the /branch alias
/branch

# Branch the current conversation into another configured project
/fork <project_id>
```

The CLI copies your conversation history, model selection, active custom agent, and workspace directories, and prints:

```text
Forked conversation.
To go back, use: /resume a7c85357-8648-4cf4-b0d1-54d32f828f1c
```

Fork into another project:

```text
/fork billing-service
```

```text
Forked conversation into project "billing-service".
To go back, use: /resume a7c85357-8648-4cf4-b0d1-54d32f828f1c
```

## Options / Props

### Folder or worktree destination (Antigravity App)

| Menu option | When it appears | Latest-turn fork | Earlier-turn fork |
| --- | --- | --- | --- |
| **Fork in Current Folder** | All folders (Git repositories and plain folders). Shown as **Fork conversation in this folder** in the Knowledge Work layout. | Branches the conversation in the same folder and project. No files are copied or changed. | Rewinds the conversation history only. Files in the folder stay as they are. |
| **Fork in New Git Worktree** | Git repositories in the default Software Engineering layout. | Creates a new Git worktree in the same project from the current commit and copies your uncommitted changes (staged, unstaged, and untracked) into it, leaving the original folder unchanged. | Creates a new Git worktree from the current commit and copies your current uncommitted changes rather than rewinding files, so the worktree may include edits made after the forked turn. |

### What a forked conversation inherits

| Item | Antigravity App | Antigravity CLI |
| --- | --- | --- |
| **Conversation history** | Copies all messages, reasoning, and tool outputs up to the selected turn. | Copies all messages, reasoning, and tool outputs up to the latest step. |
| **Model and agent settings** | Inherits the active custom agent, project context, and conversation title metadata. | Inherits the selected model, active custom agent (or switches agents when forking from `/agents`), workspace directories, and project. |
| **Workspace files** | Unchanged for **Fork in Current Folder**; new Git worktree at the current commit with your uncommitted (staged, unstaged, and untracked) changes copied in for **Fork in New Git Worktree** (without modifying the original folder; falls back to the current commit with a warning if copying fails). | Unchanged; continues in the current workspace directories (plus any folders loaded by `/fork <project_id>`). |
| **Artifacts** | Copies artifacts (such as plans and walkthroughs), scratch files, and bookmarks from the source conversation's current state into the new conversation's artifact folder (up to 256 MiB / 2,000 files, skipping `scratch/` first if over the limit), updating conversation ID references in text artifacts. For earlier-turn forks, copied artifacts reflect the current state rather than the earlier turn. | Keeps artifact files in the original conversation's artifact folder without duplicating them. |
| **Subagents and background tasks** | Stay attached to the original conversation and aren't duplicated into the fork. Start new subagents in the fork if needed. | Stay attached to the original conversation and aren't duplicated into the fork. |

### Choose between fork, `/btw`, `/compact`, and rewind

| Goal | What to use | Effect on history |
| --- | --- | --- |
| Explore an alternative approach without losing your current thread | **Fork Conversation** (App) or `/fork` (CLI) | Creates a new conversation starting from a copy of your history up to that point. |
| Ask a quick question without interrupting the agent | `/btw <question>` | Answers in a separate read-only fork and leaves your main conversation untouched. |
| Free up context window space on the same task | `/compact` | Summarizes earlier turns into a checkpoint and continues in the same conversation. |
| Undo a wrong turn in place | **Undo** on an earlier prompt (App) or `/rewind` (CLI) | Drops later turns in the current conversation (with optional file preservation in the App; reverts files in the CLI). |

## Notes

- Available on: Antigravity App (version 2.36.0 and later), Antigravity CLI. Forking is for local sessions only and isn't supported in remote conversations yet, according to the fork page. The App v2.43.0 changelog (December 22, 2026, https://antigravity.google/docs/changelog) instead lists conversation forking as added to Remote Agents on the web for personal Google Accounts.
- "Fork" and "branch" here refer to Antigravity conversations; this is separate from Claude Code (anthropic-claude-code-* skills), OpenAI Codex (openai-codex), and OpenCode (opencode-usage) session handling.

### Antigravity App

- Open the fork menu from: any completed turn (click **Fork Conversation**, the branch icon next to **Copy** and the feedback buttons; forking from an earlier turn keeps only the history up to that turn); the conversation header (**More actions** (**⋮**) > **Fork**; branches from the latest step, including while a turn is running, and in-progress steps are canceled in the new branch); or the left sidebar (**More options** (**⋮**) or right-click > **Fork**).
- Send your next prompt in the new conversation. Antigravity opens the fork with a **Forked from** banner at the top and a collapsible **Conversation Forked** notice at the branch point.
- Choose **Fork in Current Folder** for design, review, or research branches that read the same files without making conflicting edits. Choose **Fork in New Git Worktree** when you want two conversations to edit, build, and test different implementations at the same time.
- Navigate: click the **Forked from** banner bar to view the original on the left and the fork on the right; click the parent conversation title inside the banner to open the original (if deleted, the banner displays _Deleted conversation_); expand **Conversation Forked** to view the parent conversation ID, the forked artifact directory, and any folder or worktree notes.
- Continue a `/btw` side question as a conversation: when a `/btw` side question finishes in the side panel, click **Continue as a New Conversation** in the tab header. If your project is a Git repository, choose **Continue in Current Workspace** or **Continue in Shared Workspace**. Antigravity creates a new top-level conversation from the side question's history, carries over any unsent draft or attachments, and closes the side question tab.

### Antigravity CLI

- In the CLI, `/fork` branches the conversation history, not your local Git working tree. If you plan to make conflicting file edits across branches, create a separate Git branch or worktree, or stash uncommitted changes first.
- With `<project_id>`, the CLI loads `~/.gemini/config/projects/<project_id>.json`, associates the forked conversation with that project, adds the project's local folders to the active session, and prints the `/resume` command for the original conversation. If `<project_id>` doesn't match a valid project configuration file, `/fork` reports an error and keeps you in the current conversation.
- Switch between branches: run the `/resume <conversation_id>` command printed by `/fork` (or any unique ID prefix, such as `/resume a7c85357`), or run `/resume` with no arguments (aliases `/switch` and `/conversation`) to browse all branches. `/fork` always branches from the latest step; to roll back in place use `/rewind` (alias `/undo`), which also reverts workspace file edits made after the selected message.

### Limitations

- Local sessions only: App forking and CLI `/fork` aren't available in remote agent conversations. In the CLI, `/fork` is an interactive TUI command (usable with both Google sign-in and a Gemini API key) and isn't available in headless mode (`-p` or `--print`).
- App: the per-turn **Fork Conversation** button appears only on completed agent responses; to fork while a turn is running, use the header or sidebar menus.
- Git worktree prerequisites: **Fork in New Git Worktree** requires a single-folder workspace whose Git repository has at least one commit. For multi-folder workspaces or repositories with no commits yet, use **Fork in Current Folder** (or make an initial commit first).
- Custom executable agents: in the App, conversations driven directly by an executable custom agent can't be forked. In the CLI, `/fork` starts a fresh agent process without carrying over in-memory process state.
- Concurrent CLI sessions: if you open a conversation that's already active in another CLI window on the same machine, the CLI displays a banner suggesting `/fork` so the two terminals don't write to the same conversation.
- Source: https://antigravity.google/docs/fork (retrieved 2026-12-23)

## Related

- [projects.md](./projects.md)
- [search.md](./search.md)
- Antigravity docs (plain text, other scopes): /btw (https://antigravity.google/docs/commands/btw), /compact (https://antigravity.google/docs/commands/compact), Resume command (https://antigravity.google/docs/cli/commands/resume), Managing conversations (https://antigravity.google/docs/cli/conversations), Remote Agents current limitations (https://antigravity.google/docs/remote-agents#current-limitations)
