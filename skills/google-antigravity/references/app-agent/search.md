---
source: https://antigravity.google/docs/search
---

# Search and command palette

Find a past conversation, a file, or a command without leaving the keyboard. In the Antigravity App, the command palette searches the full text of your conversations. In the Antigravity CLI, `/resume` finds past conversations. The `/codesearch` command was removed in Antigravity CLI `v1.5.28`; ask the agent to search your workspace instead.

## Signature / Usage

In the Antigravity CLI, open the conversation picker:

```text
/resume
```

## Options / Props

### Command palette categories (Antigravity App)

| Category | macOS | Windows and Linux |
| --- | --- | --- |
| **Conversations** | Cmd + K | Ctrl + K |
| **Files** | Cmd + P | Ctrl + P |
| **Projects** | Cmd + Shift + K | Ctrl + Shift + K |
| **Commands** | Cmd + Shift + P | Ctrl + Shift + P |

### Sort and filter conversations (version 2.26.0 and later)

| Option | What it does |
| --- | --- |
| **Sort Conversations** > **Last Updated** | Lists conversations by their most recent activity. This is the default. |
| **Sort Conversations** > **Last Prompt** | Lists conversations by when you last sent a prompt. |
| **Filter** > **Only Unread** | Shows only conversations with updates that you haven't viewed. |
| **Filter** > **Only Archived** | Shows only archived conversations. |
| **Filter** > **Only Automations** | Shows only conversations that Automations started. |

### Find bar options

| Option | What it does |
| --- | --- |
| **Match Case (Aa)** | Matches only text with the same uppercase and lowercase letters. |
| **Match Whole Word (ab)** | Matches only whole words. |
| **Use Regular Expression (.\*)** | Treats your search text as a regular expression. |

## Notes

- Available on: Antigravity App, Antigravity CLI.

### Antigravity App

- To switch category while the palette is open, click the category name at the left of the search box, or type `>` in the empty search box to switch to **Commands**. You can also open **Conversations** by clicking **Search Conversations** (the magnifying glass icon) at the top left of the window. Use ↑ and ↓ to move, Enter to open, Esc to close.
- Search past conversations (Cmd + K / Ctrl + K): with an empty search box the palette lists recent conversations, most recently updated first by default. Typing searches the conversation title (including a renamed title), the project name and folder name (the first folder, if the project has several), your prompts, and the agent's responses (including code blocks). It doesn't include the agent's thinking, artifacts, the commands that the agent ran or their output, or the contents of files that it read or changed.
- Search rules: not case-sensitive; only the word you're still typing matches the beginning of longer words (`pagin` finds pagination), other words must match whole words; with several words, every word must appear in the same part of the conversation (all in the title, all in the project name, all in the folder name, all in your prompts, or all in the agent's responses), in any order, and in long conversations within roughly the same few messages; results are sorted by relevance (exact phrases first; title and project / folder matches count more; recent conversations rank higher); archived conversations don't appear in the recent list but do appear in search results, ranked lower (marked with an archive icon in version 2.26.0 and later); the conversation open in the current view doesn't appear in the recent list but can appear in search results.
- Sorting applies to the list shown when the search box is empty, so the **Sort Conversations** options are hidden while you search. Filters apply to both the list and search results.
- To give the agent context from an earlier conversation, type `@` in the message box and choose **Conversation**; the list uses the same full-text search.
- Find files (Cmd + P / Ctrl + P): type part of a file name or path; select a file to open it in the side panel. With an empty box, **Recent Files** for the current conversation are shown. The **Files** category matches file names and paths, not file contents.
- Run commands (Cmd + Shift + P / Ctrl + Shift + P): lists commands available in the current view with their shortcuts. Some commands appear only when a conversation is open, such as **Pin This Conversation**, **Archive This Conversation**, and **Find in Conversation**. To see the main keyboard shortcuts, go to **Settings** > **Shortcuts**.
- Switch projects (Cmd + Shift + K / Ctrl + Shift + K): select a project to start a new conversation in it, or select **Outside of Project** to start a conversation that isn't part of any project.
- Find text in a conversation or file: Cmd + F (macOS) or Ctrl + F (Windows and Linux) opens the **Find** bar for the view that has focus (the current conversation, or the file, artifact, or diff open in the side panel). Enter goes to the next match, Shift + Enter to the previous, Esc closes the bar.

### Antigravity CLI

- Run `/resume` (or its aliases `/switch` and `/conversation`). Type to filter by conversation title, the first line of your first prompt, or conversation ID. The picker doesn't search the full text of your conversations. Press Enter to resume the selected conversation.
- To find a conversation that you started in the Antigravity App, press Tab to switch to the **Other** tab, select the conversation, press Enter, and then press Y to import a copy into the CLI.
- To run full-text search across past conversation messages and filter by status or workspace (CLI `v1.6.0` and later), open Agent View with `agy agentview` and press /, or pass a query directly (for example, `agy agentview webhook`).
- Resume when starting the CLI: `agy -c` resumes the most recent conversation in the current folder; `agy --conversation <conversation-id>` resumes a specific conversation.
- The `/codesearch` slash command (and its aliases `/cs` and `/search`) was removed in Antigravity CLI `v1.5.28`; the upstream page remains as reference for older CLI versions.
- Source: https://antigravity.google/docs/search (retrieved 2026-12-23)

## Related

- [at-mentions.md](./at-mentions.md)
- [side-panel.md](./side-panel.md)
- [projects.md](./projects.md)
- Antigravity docs (plain text, other scopes): Resume command (https://antigravity.google/docs/cli/commands/resume), Code search command (https://antigravity.google/docs/cli/commands/codesearch), Settings (https://antigravity.google/docs/settings)
