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

Preferences pages:

| Page | Controls |
| --- | --- |
| **General** | **Knowledge Work** / **Software Engineering** interface layouts (personal accounts), **Agent Behavior** (**Plan Review Policy**; see Plan review policy), **Input Box** (**Queued messages**, **Send message** shortcut), and **Application** (**Prevent sleep**, **Keep in menu bar**, **Automatic check for updates**). |
| **Appearance** | **Language** (display language), **Conversation steps**, **Theme** (system, light, dark), **Contrast**, **Font**, **Font size**, built-in or custom themes (`/theme`), and **Advanced Settings** (context and quota indicator under **Chat Layout**, **Screen reader mode** under **Accessibility**). |
| **Voice** | **Voice mode** voice, microphone, volume, and dictation preferences (Voice mode). |
| **Keyboard Shortcuts** | View and customize app keyboard shortcuts. |
| **Notifications** | **Enable notifications for agent**, **Enable sounds for agent**, and alert **Volume**. |

Agent pages:

| Page | Controls |
| --- | --- |
| **Models** _(split from **Models & Usage** in `v2.43.0+`)_ | Default **Orchestrator Model** / **Executor Model** thinking levels under **Orchestrator Settings** (Choose a model) and personal Gemini API key under **API Keys** (personal accounts; BYOK guide). |
| **Usage** | Plan details, model quota, and AI credit overages (Plans and quotas). |
| **Permissions** | Global **Permission preset** (**Request Review** [default], **Auto**, or **Turbo**), **Tool permissions**, and **Network access rules** (Agent permissions). Override per conversation in the composer picker and select **From settings** to reset. |
| **Browser** | **Built-in Browser** (**Open links in**, **Download location**, **Browsing history** / **Browsing data**) and **Browser Subagent** (**Browser JavaScript execution policy**, **Browser actuation rules**; Browser use). |

IDE terminal command auto execution:

| Option | Behavior |
| --- | --- |
| **Request Review** | The agent always prompts for confirmation before executing any terminal command (except those explicitly added to your configurable allowlist). |
| **Always Proceed** | The agent executes commands automatically without prompting (except those explicitly added to your configurable denylist). High autonomy, high risk. |

### Display language

**Settings** > **Appearance** > **Language** is rolling out gradually on Antigravity App (`v2.43.1+` on macOS, Windows, and Linux for personal accounts) and Antigravity Web (Remote Control). Antigravity Mobile follows your device language settings, Antigravity IDE uses your IDE's display language, and Antigravity CLI is currently English-only.

Open **Settings** > **Appearance**, open the **Language** dropdown, and select **System default** to follow your operating system language, or choose a specific language. When the app detects a supported non-English operating system language and switches automatically, a one-time notice appears (**Revert** or **Dismiss**). Changing **Language** updates menus, buttons, and labels; agent replies continue to follow the language you write in your prompts.

Supported languages (30):

| A–G | H–P | R–V |
| --- | --- | --- |
| Bengali | Hindi | Romanian |
| Chinese (Simplified) | Indonesian | Russian |
| Chinese (Traditional) | Italian | Sinhala |
| Czech | Japanese | Spanish (Latin America) |
| Dutch | Kazakh | Spanish (Spain) |
| English | Korean | Swedish |
| Filipino | Malay | Thai |
| Finnish | Polish | Turkish |
| French | Portuguese (Brazil) | Ukrainian |
| German |  | Uzbek |
|  |  | Vietnamese |

### Context and quota indicator

Turn on **Context and quota indicator** (off by default) under **Settings** > **Appearance** > **Advanced Settings** > **Chat Layout**. After a conversation has at least one model response, a circular progress ring appears next to the send button and turns a warning color when context usage reaches 80% or higher. Click it to see the **Context Window** breakdown (**Instructions and tools**, **Conversation**, **Free**) and remaining quota **Usage**. On Gemini Enterprise and other accounts under Google Cloud Terms of Service (such as Google Cloud project pay-as-you-go and ADC), the option appears as **Context window indicator** and shows context window usage only. Gemini Team users can view live 5-hour and weekly quota usage under **Settings** > **Models** (or **View Usage** in the model selector).

### Antigravity Mobile and Web

- Mobile settings are separate from the desktop **Preferences / Agent / System** sidebar; open **Settings** from the profile or gear button in the top bar.
- Android: **Account and plan** (switch accounts, plan details, **Usage** limits), **Manage plugins** (**Remote plugins** or per-computer plugins), cloud **Permissions** preset (**Request review** or **Turbo**), **Appearance**, cloud **Environment** credentials where enabled, **Notifications** (with **New run** and **Voice run** Quick Settings tiles and floating Bubbles), **Connected machines** (QR scanner, **Require authentication**, per-computer status and **Retry**), and **Data & privacy and About** (**Enable telemetry**, Terms of Service, version, feedback).
- iOS and iPadOS: **Account and Usage**, **Connected Machines** (**+** QR pairing, **Require authentication** with Face ID, Touch ID, or passcode, **Reconnect** / **Retry**), **Plugins**, **Permissions** (**Request Review** or **Turbo**), **Environment**, **Appearance**, **Notifications** (separate **Needs you** and **Finished runs** toggles), **Data & privacy**, **About**, and **Sign out**.
- Antigravity Web (antigravity.google.com) shares the **General**, **Appearance**, **Permissions**, **Usage**, and **Account** layout with the desktop App, with these differences:

| Area | Antigravity Web (`antigravity.google.com`) | Desktop Antigravity App |
| --- | --- | --- |
| **Cloud environments and projects** | Adds host-managed **Projects** and **Environments** screens for configuring Remote Agents cloud workspaces, global **Network secrets**, and **Environment variables**, plus **Devices** to inspect connected computers when Remote Control is enabled. | Configures local project folders, Git worktrees, WSL (Windows), and global **Network secrets** / **Environment variables** under **System** > **Environments**. |
| **Permissions** | Uses a single global **Permission preset** for remote and cloud conversations (plus granular tool and network rules). | Configures global and per-project **Permission preset** values for both local (**This computer**) and **Remote** runs. |
| **Desktop-only controls** | Omits local OS controls (**Prevent sleep**, **Keep in menu bar**, **Automatic check for updates**, **Built-in Browser**, **WSL**, personal **API Keys**, and custom theme plugins). | Includes full desktop **Application**, **Built-in Browser**, **Browser Subagent**, **API Keys**, and custom theme plugin controls. |
| **Remote Control sessions** | When steering a desktop computer over Remote Control, the **Remote Control** section shows a read-only notice because pairing and host toggles must be changed on the host computer itself. | Manages **Enable Remote Control**, **Device name**, and pairing QR codes directly under **System** > **Environments**. |

## Notes

- Available on: Antigravity App, Antigravity Mobile, Antigravity CLI, Web, IDE extensions (VS Code, Visual Studio, Eclipse), Antigravity IDE. This page covers the App, Antigravity Mobile and Web, and the IDE; the CLI is in settings-cli.md.
- Open settings with Cmd + , (macOS) or Ctrl + , (Windows and Linux), **Settings** at the bottom of the left sidebar, or the gear icon next to a project. With an active project open, **Settings** opens that project's configuration; otherwise global settings.
- Global settings are grouped into three sidebar sections, **Preferences** and **Agent** (tables above), and **System**, with **Account** and **Give Feedback** at the bottom of the sidebar. **System** > **Environments** holds **Remote Control**, global **Network secrets** and **Environment variables** for Remote Agents, and **Windows Subsystem for Linux (WSL)** on Windows.
- Project settings override global defaults within one project: **Folders** (**Local** or **Worktree** conversations) and permissions and agent settings (**Inherit Global**, **Request Review**, **Auto**, or **Turbo**). Standalone conversations run in a local scratch directory and can carry their own per-conversation permission overrides.
- To install or manage plugins, MCP servers, skills, rules, and custom agents, open **Plugins** (labeled **Customizations** in earlier 2.x releases) in the left sidebar instead of **Settings**. Gemini Enterprise accounts managed in the Google Cloud console (**Settings > AI developer tools**) show individual file, terminal, and sandbox settings instead of **Permission preset**; Google Cloud pay-as-you-go (`v2.30.0+`) and Gemini Admin Console (`v2.37.0+`, capped at the organization's ceiling) accounts use **Permission preset**.
- Interface layouts: **Knowledge Work** (simplified interface for research, writing, and everyday tasks; hides Git, terminal, and code-diff controls) and **Software Engineering** (full interface for coding, developer tools, and managing agents). First-launch setup picks a layout from your role (**Knowledge Work** for _Knowledge Work_, _Science_, _Design_, and _Other_; **Software Engineering** for _Software Engineering_ and _Data & Analytics_), or **Software Engineering** if you click **Skip**. Business and Gemini Enterprise accounts always use **Software Engineering**. Switching applies immediately; both layouts run the same agent and support the same models, permission presets, skills, rules, MCP servers, and plugins.
- Telemetry: **Enable Telemetry** is under **Account**; when on, Antigravity collects interactions for use in evaluating, developing, and improving Antigravity and supporting models.
- Antigravity IDE: non-workspace file access lets the agent view and edit files outside active project folders; by default it has access only to the project folders and the local app data directory `~/.gemini/antigravity-ide/` (artifacts, knowledge items, and configuration files). Enable non-workspace access with caution.
- Antigravity IDE strict mode restricts access to external resources and sensitive operations: browser URL allowlist and denylist (external Markdown images render only from allowed URLs; the Read URL tool auto-executes only for allowed URLs); terminal auto execution forced to "Request Review" (the terminal allowlist is ignored), browser JavaScript execution set to "Request Review", artifact review set to "Request Review"; file system access respects `.gitignore` and disables access outside the workspace.
- Antigravity IDE terminal sandboxing provides kernel-level isolation for agent terminal commands. It is currently disabled by default (this may change) and supported on macOS (Seatbelt `sandbox-exec`) and Linux (kernel namespaces). Toggle "Enable Terminal Sandbox" in user settings; "Sandbox Allow Network" independently controls network access. When enabled, commands can only write to the workspace directory and essential system locations. When strict mode is enabled, sandboxing is automatically activated with network access denied.
- Antigravity's settings are separate from Claude Code settings (anthropic-claude-code), OpenAI Codex `config.toml` (openai-codex), OpenCode config (opencode-usage), and Gemini CLI `settings.json` (google-gemini-cli).
- Source: https://antigravity.google/docs/settings (retrieved 2026-12-26)

## Related

- [themes-app.md](./themes-app.md)
- [settings-cli.md](./settings-cli.md)
- [permissions.md](./permissions.md)
- [sandbox.md](./sandbox.md)
