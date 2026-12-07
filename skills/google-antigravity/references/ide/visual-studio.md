---
source: https://antigravity.google/docs/ide/extensions/visual-studio
---

# Visual Studio

The Antigravity for Visual Studio extension brings Google's agentic engineering platform to Windows and .NET developers working with complex enterprise solutions and multi-project MSBuild architectures.

## Signature / Usage

MCP configuration files (add servers manually):

```text
~/.gemini/config/mcp_config.json
.agents/mcp_config.json
```

Installation:

1. Open Visual Studio 2026.
2. In the top menu, navigate to **Extensions** > **Manage Extensions**.
3. In the search box in the top-right corner, enter **Google Antigravity**.
4. Select the official **Google Antigravity** extension published by **Google** and click **Download** (Marketplace: https://marketplace.visualstudio.com/items?itemName=Google.GoogleAntigravity).
5. Close all Visual Studio instances to allow the VSIX installer to complete the installation.
6. Reopen Visual Studio. The **Antigravity** tool window opens automatically on first launch, docked as a tab next to Solution Explorer. To open it later, navigate to **View** > **Other Windows** > **Antigravity**, or press Ctrl + \\, Ctrl + Alt + L.

## Options / Props

### Keyboard shortcuts

Antigravity shortcuts in Visual Studio are chords that start with Ctrl + \\. Press Ctrl + \\, release both keys, then press the second key combination.

| Action | Shortcut |
| --- | --- |
| Open or close the Antigravity tool window, adding the active file or selection as context | Ctrl + \\, Ctrl + Alt + L |
| Start a new conversation | Ctrl + \\, Ctrl + Shift + L |
| Approve a pending agent step | Ctrl + \\, Alt + Enter |
| Reject a pending agent step | Ctrl + \\, Shift + Alt + Enter |
| Interrupt the running agent | Ctrl + \\, Esc |

### Subagent workspace modes

Each subagent can share its parent's workspace (`inherit`), work in an isolated Git worktree (`branch`), or share directory storage (`share`).

## Notes

- **Prerequisites**: Visual Studio 2022 (version 17.14 or later) or Visual Studio 2026 on Windows 10 or 11; a valid Google Account with any Antigravity plan (including the free tier) or a **Gemini Enterprise** entitlement.
- **Antigravity tool window**: The chat window where you converse with the agent. Dock it anywhere, like any other Visual Studio tool window. Antigravity restores your last active conversation for each solution when you restart Visual Studio.
- **Antigravity Settings tool window**: A separate, dockable settings window that keeps its state across restarts.
- **Solution sync**: Antigravity uses the folder of the open solution (or your **Open Folder** workspace) as the agent's workspace, and follows along when you switch solutions or folders, asking first if a chat is in progress.
- **Output window**: Choose **Google Antigravity** in the Output window to see extension logs, or **Google Antigravity Language Server** to stream logs from the background server.
- **Review agent changes**: Each change is shown as an inline or side-by-side diff in Visual Studio's native diff viewer. Changes are computed with Visual Studio's hierarchical diff engine, with word-level comparison and normalized line endings (`CRLF` and `LF`). Use the **Accept All** and **Reject All** bar to apply or discard the agent's edits; files under review stay read-only until you decide. Artifacts such as implementation plans (for example, after you run `/plan`) and walkthroughs open in Visual Studio document tabs.
- **Agents and settings**: In the **Antigravity** tool window, you can track the parent agent and any child subagents it starts, such as the built-in `research` and `self` subagents or your own custom subagents. In the **Antigravity Settings** tool window, choose **Request Review** to approve each terminal command or **Always Proceed** to let the agent run commands without asking (Terminal command auto execution, https://antigravity.google/docs/agent-settings#terminal-command-auto-execution), and allow or block access to files outside your workspace (Non-workspace file access, https://antigravity.google/docs/agent-settings#agent-non-workspace-file-access).
- **MCP**: Connect the agent to databases such as BigQuery, Spanner, AlloyDB, and Cloud SQL for SQL Server, and to tools such as GitHub, Atlassian, Linear, and Notion, through MCP servers (https://antigravity.google/docs/mcp). Browse and install supported MCP servers from the built-in MCP Store, or add servers manually in `~/.gemini/config/mcp_config.json` (all projects) or `.agents/mcp_config.json` in your workspace (that workspace only). Credentials for MCP servers stay on your machine, and the agent asks for your approval before it calls an MCP tool, unless you change that in your permission settings (https://antigravity.google/docs/permissions).
- Antigravity MCP configuration and subagents are separate from those of Claude Code (anthropic-claude-code-extend skill), OpenAI Codex (openai-codex skill), and OpenCode (opencode-usage skill). Note that `.agents/` is Antigravity's workspace directory name.
- Source: https://antigravity.google/docs/ide/extensions/visual-studio (retrieved 2026-12-07)

## Related

- [extensions](./extensions.md)
- [agent-side-panel](./agent-side-panel.md)
