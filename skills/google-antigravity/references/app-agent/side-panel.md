---
source: https://antigravity.google/docs/side-panel
---

# Side panel and Overview panel

In the Antigravity App, the side panel shows your work next to the conversation: artifacts, files, diffs, terminals, subagent conversations, and web pages each open in their own tab. The Overview panel lists what the conversation has produced so far.

## Signature / Usage

Snippet taken from https://antigravity.google/docs/swarm (the Swarm pane opens in the side panel):

```text
/swarm board
```

## Options / Props

### Rows at the top of the Overview panel

| Row | What it does |
| --- | --- |
| **Review** | Opens the **Review** tab with the changes in your project's Git repository. The row shows the total lines added and deleted. |
| **Files** | Opens an **Open File** tab with your project's file tree. Click a file to open it, or click **Open File** to search for one. |
| **Terminal** | Opens a new terminal tab. Each click starts another terminal. |
| **Plugins** | Lists the views that your installed plugins and MCP Apps add to the side panel. Point to the row to see them. |

### Sections

| Section | What it lists |
| --- | --- |
| **Subagents** | The subagents that the agent started. Click one to follow its conversation in the side panel. |
| **Background Tasks** | Tasks that run in the background. Click one to open it in a tab. To stop a running task, point to it and click **Cancel Task**. |
| **Goals** | The conversation's goals, with running goals first. |
| **Documents** | PDFs, Office files, and Google Workspace links from the conversation. |
| **Artifacts** | The artifacts that the agent created, such as an implementation plan or a walkthrough. Click one to open it in a tab. |
| **Links** | Web pages that the agent shared as artifacts. Click one to open it in the built-in browser. It appears only when the agent has saved a link. |
| **Pull Requests** | GitHub pull requests linked in the conversation, with live status pills. |
| **Modified Files** | The files that changed. Click one to open its diff. This section is hidden by default. |
| **Uploads** | Files that you attached to your prompts, other than PDFs. This section is hidden by default. |

### Keyboard shortcuts

| Action | macOS | Windows and Linux |
| --- | --- | --- |
| Show or hide the Overview panel | Cmd+Option+O | Ctrl+Alt+O |
| Show or hide the side panel | Cmd+Shift+B | Ctrl+Shift+B |
| Open a new tab | Cmd+T | Ctrl+T |
| Find and open a file | Cmd+P | Ctrl+P |
| Close the current tab | Cmd+W | Ctrl+W |
| Reopen the last closed tab | Cmd+Shift+T | Ctrl+Shift+T |
| Next or previous tab | Ctrl+Tab or Ctrl+Shift+Tab | Ctrl+Tab or Ctrl+Shift+Tab |
| Maximize or restore the side panel | Cmd+Shift+M | Ctrl+Shift+M |
| Split Right | Cmd+D | Ctrl+D |
| Split Down | Cmd+Shift+D | Ctrl+Shift+D |

To see all shortcuts, go to **Settings** > **Shortcuts**.

## Notes

- Available on: Antigravity App.
- Show or hide the Overview panel with **Toggle Overview Panel** at the top right of the conversation. The panel is open by default, and Antigravity remembers your choice for each conversation. When there isn't enough room next to the conversation, the panel hides; click **Toggle Overview Panel** to open it over the conversation, and press Esc or click outside it to close it again.
- In the **Knowledge Work** interface layout (`v2.30.0+`), the Overview panel stays hidden until a conversation produces output, omits the **Review** and **Terminal** rows and **Customize Sections** menu, labels the **Files** sidebar tree **Folders**, and focuses on **Documents**, **Artifacts**, **Links**, **Uploads**, and **Background Tasks**.
- Sections with nothing in them don't appear. Each section shows up to four items; click **See all** to show the rest. In **Subagents**, **Background Tasks**, and **Goals**, running items always show, and finished ones appear when you click **See all**. To collapse or expand a section, click its title.
- Choose which sections to show: click **Customize Sections** (the three dots at the top right of the panel), then click a section to show or hide it. A check mark means the section is shown. Your choice applies to all conversations.
- Tabs: a file opened from a search or the file tree opens as a preview tab with its name in italics; the next file you open replaces it, and double-clicking the tab keeps it open. Show or hide the side panel with **Toggle Side Panel** or Cmd+Shift+B / Ctrl+Shift+B.
- New Tab (**+** after the last tab, or Cmd+T / Ctrl+T) shows: **Search or enter a URL** (searches open tabs, project files, and the conversation's subagents, artifacts, and background tasks; web addresses and search terms open in the built-in browser via **Open** or **Search Google for**); **Review**, **Open File**, **Terminal**, and **Browser**; and the conversation's Overview sections. **Open File** opens a tab with the workspace file tree when a workspace is open (App v2.43.0 changelog, https://antigravity.google/docs/changelog); the side panel page still describes the earlier behavior, which opened the **Files** category of the command palette.
- Manage tabs: drag to reorder; Ctrl+Tab / Ctrl+Shift+Tab switch tabs on all platforms; close with **X**, middle-click, or Cmd+W / Ctrl+W (closing the last tab closes the side panel); right-click to close others or tabs to the left or right (on the **Review** tab and plugin tabs you can also choose **Pin Tab**); Cmd+Shift+T / Ctrl+Shift+T reopens the last closed tab at its previous position and scroll point; **Maximize Pane** / **Restore Pane** (Cmd+Shift+M / Ctrl+Shift+M) slides the panel over the conversation.
- Split view: **More actions** (the three dots at the top of the conversation) > **Split** > **Split Right** or **Split Down** (Cmd+D / Cmd+Shift+D on macOS, Ctrl+D / Ctrl+Shift+D on Windows and Linux). To open an existing conversation next to the current one, use the sidebar row's **More options** > **Split**. **Split** > **Replace with New** starts a new conversation in place of the one in a pane; **Remove from Split** (**X**) closes a pane. Each pane has its own **Toggle Overview Panel** button.
- Source: https://antigravity.google/docs/side-panel (retrieved 2026-12-23)

## Related

- [review-changes.md](./review-changes.md)
- [artifacts.md](./artifacts.md)
- [search.md](./search.md)
- [browser-built-in-manual.md](./browser-built-in-manual.md)
- Antigravity docs (plain text, other scopes): MCP Apps (https://antigravity.google/docs/mcp-apps), Plugins (https://antigravity.google/docs/plugins), Custom subagents (https://antigravity.google/docs/subagents), Goals (https://antigravity.google/docs/commands/goal), Settings interface layout (https://antigravity.google/docs/settings#interface-layout)
