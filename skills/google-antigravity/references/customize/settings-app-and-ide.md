---
source: https://antigravity.google/docs/settings
---

# Settings: Antigravity App and Antigravity IDE

Settings architecture and interface layouts in the Antigravity App, and agent execution, strict mode, and terminal sandboxing settings in the Antigravity IDE.

## Signature / Usage

Snippet taken from https://antigravity.google/docs/permissions (fine-grained rules shown in the settings **Global Permissions** and project **Permissions** sections):

```text
command(*)                         # Prompt all commands
execute_url(aws.amazon.com)        # Prompt before opening AWS pages
mcp(sql/execute_mutation)          # Prompt modifying SQL queries
```

## Options / Props

Interface layouts (**Settings** > **General** > **Interface Layout**, `v2.30.0+`, personal Google Accounts):

| Area | Software Engineering | Knowledge Work |
| --- | --- | --- |
| **Projects and folders** | Prompts for **Local** or **New worktree** mode on Git repos; shows Git branch pickers, GitHub controls, and **Open in IDE**; forks can target a new worktree. | Runs directly in your project's folders without worktree or Git branch prompts; hides GitHub and **Open in IDE** controls; forks stay in the current folder (_Fork conversation in this folder_). |
| **Conversation and approvals** | Keeps expandable `Worked for` tool groups, inline code diffs, line counts, and subagent cards in the thread; permission prompts include raw command-rule editors. | Shows a live progress line while the agent works that clears once the response finishes, keeping focus on replies and artifacts; permission prompts present plain-language summaries. |
| **Side panel and Overview panel** | **Overview** includes **Review**, **Files**, **Terminal**, and **Plugins** rows, a **Customize Sections** menu, and sections for **Subagents**, **Background Tasks**, **Goals**, **Documents**, **Artifacts**, **Links**, **Modified Files**, and **Uploads**. | **Overview** stays hidden until the conversation produces output, omits **Review**, **Terminal**, and **Customize Sections**, labels the **Files** sidebar tree **Folders**, and focuses on **Documents**, **Artifacts**, **Links**, **Uploads**, and **Background Tasks**. |
| **Plugins (`Installed` tab)** | Lists installed **Plugins**, **Skills & Rules**, **Custom Agents**, and **MCP Servers**. | Lists installed **Plugins** only (installed skills, rules, custom agents, and MCP tools remain active in the background; switch to **Software Engineering** layout to view, add, or authenticate custom MCP servers). |
| **Settings** | Displays developer subsections (**Terminal**, **Workspaces**, and **Labs**) and detailed permission rules directly. | Tucks advanced permission rules and developer subsections behind **Advanced Settings** in **Settings** > **General** and project settings, and hides the **Appearance** > **Conversation Steps** toggle and code syntax preview. |

IDE terminal command auto execution:

| Option | Behavior |
| --- | --- |
| **Request Review** | The agent always prompts for confirmation before executing any terminal command (except those explicitly added to your configurable allowlist). |
| **Always Proceed** | The agent executes commands automatically without prompting (except those explicitly added to your configurable denylist). High autonomy, high risk. |

## Notes

- Available on: Antigravity App, Antigravity Mobile, Antigravity CLI, Web, IDE extensions (VS Code, Visual Studio, Eclipse), Antigravity IDE. This page covers the App and the IDE; the CLI is in settings-cli.md, and the Mobile and Web settings screens aren't covered here.
- Open settings with Cmd + , (macOS) or Ctrl + , (Windows and Linux), **Settings** at the bottom of the left sidebar, or the gear icon next to a project. With an active project open, **Settings** opens that project's configuration; otherwise global settings.
- Global settings are grouped into three sidebar sections, with **Account** and **Give Feedback** at the bottom of the sidebar:
  - **Preferences**: **General** (interface layout, **Queued messages**, **Send message** shortcut, **Prevent sleep**, **Keep in menu bar**, **Automatic check for updates**), **Appearance**, **Voice**, **Keyboard Shortcuts**, and **Notifications**.
  - **Agent**: **Usage** (labeled **Models & Usage** or **Models** in earlier releases: plan details, quota, AI credit overages, personal Gemini API key under **API Keys** in `v2.38.0+` for personal accounts, and default **Orchestrator Model** / **Executor Model** under **Orchestrator Settings**), **Permissions** (**Permission preset**: **Request Review** (default in `v2.39.0+`), **Auto** (`v2.23.0+` macOS and Linux, `v2.26.0+` Windows), or **Turbo**, plus **Tool permissions** and **Network access rules**), and **Browser** (`v2.30.0+`: **Built-in Browser** and **Browser Subagent** settings).
  - **System**: **Environments** (**Remote Control**, global **Network secrets** and **Environment variables** for Remote Agents, and **Windows Subsystem for Linux (WSL)** on Windows).
- Project settings override global defaults within one project: **Folders** (**Local** or **Worktree** conversations) and permissions and agent settings (**Inherit Global**, **Request Review**, **Auto**, or **Turbo**). Standalone conversations run in a local scratch directory and can carry their own per-conversation permission overrides.
- The official pages differ on where **API Keys** and **Orchestrator Settings** are: the Settings page lists them under **Usage**, while the Models, Plans, and Install pages place them under **Settings** > **Models**. The `v2.43.0` release notes say that **Models & Usage** was split into **Models** and **Usage**, with the plan, model credits, and model quota moved to **Usage**, so look under **Models** first.
- To install or manage plugins, MCP servers, skills, rules, and custom agents, open **Plugins** (labeled **Customizations** in earlier 2.x releases) in the left sidebar instead of **Settings**. Gemini Enterprise accounts managed in the Google Cloud console (**Settings > AI developer tools**) show individual file, terminal, and sandbox settings instead of **Permission preset**; Google Cloud pay-as-you-go (`v2.30.0+`) and Gemini Admin Console (`v2.37.0+`, capped at the organization's ceiling) accounts use **Permission preset**.
- Interface layouts: **Knowledge Work** (simplified interface for research, writing, and everyday tasks; hides Git, terminal, and code-diff controls) and **Software Engineering** (full interface for coding, developer tools, and managing agents). First-launch setup picks a layout from your role (**Knowledge Work** for _Knowledge Work_, _Science_, _Design_, and _Other_; **Software Engineering** for _Software Engineering_ and _Data & Analytics_), or **Software Engineering** if you click **Skip**. Business and Gemini Enterprise accounts always use **Software Engineering**. Switching applies immediately; both layouts run the same agent and support the same models, permission presets, skills, rules, MCP servers, and plugins.
- Telemetry: **Enable Telemetry** is under **Account**; when on, Antigravity collects interactions for use in evaluating, developing, and improving Antigravity and supporting models.
- Antigravity IDE: non-workspace file access lets the agent view and edit files outside active project folders; by default it has access only to the project folders and the local app data directory `~/.gemini/antigravity-ide/` (artifacts, knowledge items, and configuration files). Enable non-workspace access with caution.
- Antigravity IDE strict mode restricts access to external resources and sensitive operations: browser URL allowlist and denylist (external Markdown images render only from allowed URLs; the Read URL tool auto-executes only for allowed URLs); terminal auto execution forced to "Request Review" (the terminal allowlist is ignored), browser JavaScript execution set to "Request Review", artifact review set to "Request Review"; file system access respects `.gitignore` and disables access outside the workspace.
- Antigravity IDE terminal sandboxing provides kernel-level isolation for agent terminal commands. It is currently disabled by default (this may change) and supported on macOS (Seatbelt `sandbox-exec`) and Linux (kernel namespaces). Toggle "Enable Terminal Sandbox" in user settings; "Sandbox Allow Network" independently controls network access. When enabled, commands can only write to the workspace directory and essential system locations. When strict mode is enabled, sandboxing is automatically activated with network access denied.
- Antigravity's settings are separate from Claude Code settings (anthropic-claude-code), OpenAI Codex `config.toml` (openai-codex), OpenCode config (opencode-usage), and Gemini CLI `settings.json` (google-gemini-cli).
- Source: https://antigravity.google/docs/settings (retrieved 2026-12-23)

## Related

- [themes-app.md](./themes-app.md)
- [settings-cli.md](./settings-cli.md)
- [permissions.md](./permissions.md)
- [sandbox.md](./sandbox.md)
