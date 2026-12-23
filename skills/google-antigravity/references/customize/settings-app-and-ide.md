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
| **Customizations (`Installed` tab)** | Lists installed **Plugins**, **Skills & Rules**, **Custom Agents**, and **MCP Servers**. | Lists installed **Plugins** only (installed skills, rules, custom agents, and MCP tools remain active in the background). |
| **Settings** | Displays developer subsections (**Terminal**, **Workspaces**, and **Labs**) and detailed permission rules directly. | Tucks advanced permission rules and developer subsections behind **Advanced Settings** in **Settings** > **General** and project settings, and hides the **Appearance** > **Conversation Steps** toggle and code syntax preview. |

IDE terminal command auto execution:

| Option | Behavior |
| --- | --- |
| **Request Review** | The agent always prompts for confirmation before executing any terminal command (except those explicitly added to your configurable allowlist). |
| **Always Proceed** | The agent executes commands automatically without prompting (except those explicitly added to your configurable denylist). High autonomy, high risk. |

## Notes

- Available on: Antigravity App, Antigravity CLI, IDE extensions (VS Code, Visual Studio, Eclipse), Antigravity IDE. This page covers the App and the IDE; the CLI is in settings-cli.md.
- Open settings with Cmd + , on any active surface, **Settings** at the bottom of the left sidebar, or the gear icon next to a project. With an active project open, **Settings** opens that project's configuration; otherwise global settings.
- Four scopes. Global: **Interface layout**, **Account settings** (authentication sessions, telemetry toggle), **Global permissions** (**Permission Preset**: **Request Review** (default in `v2.39.0+`), **Auto** (`v2.23.0+` macOS and Linux, `v2.26.0+` Windows), or **Turbo**, plus fine-grained allow, ask, and deny rules), **Appearance**, **Browser** (`v2.30.0+`: **Open Links In**, **Download Location**, **Browsing History**, **Browser Actuation Rules**), and **Models** (quota, AI credit overages, personal Gemini API key under **Settings** > **Models** > **API Keys** in `v2.38.0+` for personal Google Accounts, and on Google AI Pro and Ultra the default **Orchestrator Model** and **Executor Model**). Project: **Folders** (local vs. **Worktree** conversation targets), **Agent settings** (permission preset including **Inherit Global**; previous permission settings use a terminal execution policy, outside-of-folder file access policy, and sandbox mode), **Project-level permissions**, and **Customizations** (derived from global and project-specific). Standalone conversations run in a local scratch directory without a configurable folder but can have their own settings. Miscellaneous: **Shortcuts** and **Feedback**.
- To install or manage plugins, MCP servers, skills, rules, and custom agents across workspaces, open **Customizations** in the left sidebar instead of **Settings**. Business and enterprise accounts (including Antigravity in Gemini Enterprise) use the previous permission settings instead of the **Permission Preset**.
- Interface layouts: **Knowledge Work** (simplified interface for research, writing, and everyday tasks; hides Git, terminal, and code-diff controls) and **Software Engineering** (full interface for coding, developer tools, and managing agents). First-launch setup picks a layout from your role (**Knowledge Work** for _Knowledge Work_, _Science_, _Design_, and _Other_; **Software Engineering** for _Software Engineering_ and _Data & Analytics_), or **Software Engineering** if you click **Skip**. Business and Gemini Enterprise accounts always use **Software Engineering**. Switching applies immediately; both layouts run the same agent and support the same models, permission presets, skills, rules, MCP servers, and plugins.
- Telemetry: **Enable Telemetry** is under **Account**; when on, Antigravity collects interactions for use in evaluating, developing, and improving Antigravity and supporting models.
- Antigravity IDE: non-workspace file access lets the agent view and edit files outside active project folders; by default it has access only to the project folders and the local app data directory `~/.gemini/antigravity-ide/` (artifacts, knowledge items, and configuration files). Enable non-workspace access with caution.
- Antigravity IDE strict mode restricts access to external resources and sensitive operations: browser URL allowlist and denylist (external Markdown images render only from allowed URLs; the Read URL tool auto-executes only for allowed URLs); terminal auto execution forced to "Request Review" (the terminal allowlist is ignored), browser JavaScript execution set to "Request Review", artifact review set to "Request Review"; file system access respects `.gitignore` and disables access outside the workspace.
- Antigravity IDE terminal sandboxing provides kernel-level isolation for agent terminal commands. It is currently disabled by default (this may change) and supported on macOS (Seatbelt `sandbox-exec`) and Linux (kernel namespaces). Toggle "Enable Terminal Sandbox" in user settings; "Sandbox Allow Network" independently controls network access. When enabled, commands can only write to the workspace directory and essential system locations. When strict mode is enabled, sandboxing is automatically activated with network access denied.
- Antigravity's settings are separate from Claude Code settings (anthropic-claude-code), OpenAI Codex `config.toml` (openai-codex), OpenCode config (opencode-usage), and Gemini CLI `settings.json` (google-gemini-cli).
- Source: https://antigravity.google/docs/settings (retrieved 2026-12-07; only the statements changed by later releases were re-checked on 2026-12-23)

## Related

- [settings-cli.md](./settings-cli.md)
- [permissions.md](./permissions.md)
- [sandbox.md](./sandbox.md)
