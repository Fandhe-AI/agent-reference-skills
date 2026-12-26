---
source: https://antigravity.google/docs/review-changes
---

# Review changes

Check what the agent changed before you keep it: review diffs file by file, send line-by-line feedback to the agent, and, in the Antigravity App, commit the result to Git without leaving Antigravity.

## Signature / Usage

In the Antigravity CLI, `/diff` opens a full-screen diff viewer for the changes in your workspace and conversation:

```text
/diff
```

If you already pushed an amended commit, force push it yourself afterward, for example with:

```text
git push --force-with-lease
```

## Options / Props

### Status letters (Antigravity App)

| Letter | Meaning |
| --- | --- |
| **M** | Modified |
| **A** | Added (a new file that's staged) |
| **U** | Untracked (a new file that isn't staged) |
| **D** | Deleted |
| **R** | Renamed |

### Choose what to compare (Antigravity App)

| Option | Shows |
| --- | --- |
| **Uncommitted** | Staged and unstaged changes in your working tree, grouped under **Staged Changes** and **Changes**. This is the default. |
| **Branch** | Every change on the current branch since it split from its base branch, such as `origin/main`, including uncommitted changes. This option appears only when Antigravity can find the base branch. |
| **Agent Edits** | The files the agent modified in this conversation, whether or not they're committed. |

### Diff view controls (Antigravity App)

| Control | What it does |
| --- | --- |
| **⋮** > **View Split Diff** | Shows the old and new versions side by side. Choose **View Stacked Diff** to return to one column. |
| **⋮** > **Hide Whitespace Changes** | Hides changes that only affect whitespace. Choose **Show Whitespace Changes** to show them again. |
| **⋮** > **Collapse All** | Collapses every file's diff. Choose **Expand All** to expand them again. |
| **Search** | Finds text in the diffs. |
| **+N more lines** | Shows the unchanged lines that are hidden between changes, such as **+6 more lines**. When 10 or more lines are hidden, **+10** buttons also appear to show 10 lines at a time. |

### CLI `/diff` views

Press ←/→ to switch between views.

| View | Shows |
| --- | --- |
| **All Changes** | Uncommitted changes in your workspace. This is the default. |
| **Per Turn** | The changes from each turn of the conversation. |
| **Commit Tree** | Your repository's commit history. Press Enter on a commit to list the files that it changed. |

## Notes

- Available on: Antigravity App, Antigravity Mobile, Antigravity CLI, Web. Git source control (status, diffs, staging, discarding, committing, and pushing) also works in projects connected to GitHub repositories in Remote Agents from the Antigravity App and `antigravity.google.com`.

### Antigravity Mobile

- Tap **Review Changes** on a turn summary card to inspect the unified diff of files the agent modified, in both Remote Agents and Remote Control sessions. Phones open a dedicated diff sheet; Android foldables and tablets, iPhone Duo, and iPad show a two-pane split inspector.
- To request follow-up edits, select a message passage and tap **Quote**, or send a prompt. Inline diff line comments and Git stage, commit, and push actions are available when you open the synced conversation in the desktop App or the CLI (`/diff`).

### Antigravity App: open the Review pane

- In the **Overview** panel, click **Review**. If the panel is hidden, click **Toggle Overview Panel** at the top right of the conversation, or press Cmd + Option + O on macOS or Ctrl + Alt + O on Windows and Linux.
- Or click **Review** on the card under an agent response that summarizes the changes, such as **2 files changed**; the pane opens filtered to that turn.
- The pane opens as a **Review** tab in the side panel. To expand it over the conversation, click **Maximize Pane**, or press Cmd + Shift + M on macOS or Ctrl + Shift + M on Windows and Linux. To list the changed files, click **Toggle sidebar**. Click a file in the sidebar to scroll to its diff.
- You can stage, unstage, and discard files only in the **Uncommitted** view.
- Review a single turn: click **Review** on that turn's **N files changed** card. The pane header shows **For Turn** and the prompt for that turn. To return to all changes, click **Clear filter** (**X**) next to the prompt.
- To collapse or expand a single file, click the arrow on the right side of its header.

### Antigravity App: send feedback to the agent

- Hover over a line and click **Add inline comment** (**+**) at the start of the line. To comment on several lines, select them and click **Comment** in the popup. Type your feedback, and then click **Add Comment**. Your comment appears below the lines it refers to, where you can edit or delete it.
- Comments are attached to your next message, and a chip such as **1 Comment** appears above the message box. Send the message, with or without more text, and the agent receives each comment with its file and line numbers.
- To reference lines without commenting, select them and click **Quote** in the popup, or press Cmd + L on macOS or Ctrl + L on Windows and Linux. A line-range reference, such as `bookmarks.js #L13-16`, is added to the message box.

### Antigravity App: stage, unstage, and discard files

- In the **Uncommitted** view, hover over a file in the sidebar: **Stage change** (**+**) moves the file to **Staged Changes**; **Unstage change** (**−**) moves a staged file back to **Changes**; **Discard unstaged changes** reverts the file's unstaged edits. If a file has both staged and unstaged changes, it's listed in both groups.
- Caution: **Discard unstaged changes** takes effect immediately, without asking you to confirm. It also deletes untracked files from disk. Staged changes are kept.

### Antigravity App: commit your changes

- Click **Commit** at the top of the pane. The **Commit** dialog shows how many file changes will be committed and to which branch. If you have staged changes, only those are committed; to commit your unstaged changes too, select **Include unstaged changes** (already selected if nothing is staged).
- Type a commit message, or leave the box empty to have the agent write one based on the conversation and the files you're committing. Click **Commit**, or press Enter. To start a new line, press Shift + Enter. While Antigravity works, the button shows **Committing…**, preceded by **Generating commit message…** if you left the message empty.
- The arrow next to **Commit** offers **Amend** (adds your changes to the latest commit and keeps its message; if nothing is staged, all changes are staged first; **Push** in the Review pane doesn't force push) and **Push** (pushes the branch's commits to its upstream branch, or publishes the branch to `origin` if it doesn't have an upstream yet; if you can't push, the menu shows why, such as **No commits to push** or **No remote configured**).
- When nothing is left to commit but the branch has commits to push, the button changes from **Commit** to **Push**.

### Antigravity CLI

- Type `/diff` in the prompt box and press Enter. The viewer opens in the **All Changes** view. Select a file and press Enter to open its diff, and press Esc to go back.
- To give the agent feedback, open a file's diff, move the cursor to a line, press C, type your comment, and press Enter. When you exit `/diff` with unsent comments, the **Unsent Comments** screen appears: press Y to send the comments to the agent as your next prompt, or N to exit without sending them.
- Source: https://antigravity.google/docs/review-changes (retrieved 2026-12-26)

## Related

- [side-panel.md](./side-panel.md)
- [artifacts.md](./artifacts.md)
- [projects.md](./projects.md)
- Antigravity docs (plain text, other scopes): Diff command (https://antigravity.google/docs/cli/commands/diff), Verification and guardrails (https://antigravity.google/docs/learn/verification-and-guardrails), Remote Agents Git source control (https://antigravity.google/docs/remote-agents#git-source-control)
