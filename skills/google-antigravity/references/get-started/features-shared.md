---
source: https://antigravity.google/docs/features
---

# Features Shared by the App and CLI

The Antigravity App and the Antigravity CLI run the same agent, so most features work on both: projects, secure defaults, Orchestrator, subagents, workflows, browser, slash commands, mentions, voice, Remote Control, Remote Agents, customizations, hooks, and plugins.

## Signature / Usage

CLI plugin management from your shell:

```text
agy plugin install <plugin-name>
```

Where a feature works differently in the App and the CLI, the source page uses surface tabs.

### Projects

Agents work in **projects**, which define the folders an agent can access and the settings and permissions it uses.

- **App**: Worktree support (projects natively support Git worktrees, allowing agents to operate in isolated background folders); scoped settings (different security settings per project; see Permission presets); scoped permissions (permissions manually granted during a conversation can persist, allowing the agent to learn trusted actions over time); multi-folder access (agents operate across different codebases within the same conversation).
- **CLI**: Conversations run in the `default-cli-project` unless you start the CLI with `--project=<project_id>` or `--new-project`. When you resume a conversation with `/resume` or `--conversation`, the CLI uses that conversation's project. Run `/fork <project_id>` to continue a copy of the current conversation in another project.

### Secure by default

By default, agents ask before sensitive actions and limit their file access to your project's folders.

- **App**: By default, commands run inside the isolated Terminal sandbox without prompting, and agents request your explicit permission before running terminal commands outside it. Under the **Auto** preset, commands outside the sandbox are evaluated automatically so safe, reversible commands proceed while risky or irreversible actions ask for your approval. With the previous permission settings, agents ask before running any terminal command. By default, your agent can only read and write within the provided folders of a project; if you broaden your permission settings (for example, by choosing the **Turbo** preset), the agent has read and write access over your full machine. Unfamiliar local repositories open in Restricted Mode, which blocks repository-defined MCP servers, hooks, custom agents, Python workflows, executable plugin components, and workspace environment variables until you explicitly trust every folder in the project.
- **CLI**: The default `request-review` permission asks before the agent writes files, runs shell commands, or uses web tools, unless one of your allow rules matches. In `auto` mode, the CLI approves workspace file edits, allows reading files outside your workspace (`v1.5.14+`), runs shell commands inside the terminal sandbox, and evaluates commands outside the sandbox so only risky or irreversible actions ask for your approval. The terminal sandbox is off by default; turn it on with `enableTerminalSandbox` in `settings.json` or the `--sandbox` flag (`auto` mode turns it on automatically). In `auto` mode (`v1.5.14+`), the agent can read files outside your workspace folders without prompting (subject to your `ask` and `deny` rules, protected configuration files, and organization policies), and asks before creating or editing files outside your workspace. In other modes, the agent asks before reading or editing files outside your workspace unless you turn on `allowNonWorkspaceAccess`.

### Orchestrator

Select **Orchestrator** in the model selector (or with `/model` in the CLI) to get the quality of a larger planner model with faster turnaround and fewer tokens used. The planner explores the codebase, plans the work, and reviews progress, while a faster executor model (**Gemini Helium** by default, falling back to **Gemini Hydrogen**) carries out the searches, edits, builds, and test runs, handing control back to the planner whenever the plan needs repair. It is included on Google AI Ultra, Google AI Pro (paid plans, or trials with eligible premium devices), Gemini Team plans, Google Workspace pay-as-you-go, and Gemini Enterprise; see the Orchestrator page for customization.

### Subagents

The main agent can delegate work, such as research, builds, or test runs, to subagents. Each subagent starts with a clean context and runs in its own conversation, in parallel with your main conversation.

- **App**: In the side panel's **Overview**, open **Subagents** and select a subagent to follow its conversation.
- **CLI**: Open the `/agents` panel to monitor subagents and approve their requests. Press Alt + J to jump to the next subagent that's waiting for approval. Press Ctrl + K to approve a pending request without leaving the main conversation.

### Dynamic Workflows

Run `/run-workflow <task>` to have the agent write a short Python script that orchestrates many agents, such as one reviewer per changed file or a test-then-fix pipeline. You approve the script, follow its phases and agents live, and can save the script to run it again later.

### Browser subagent

Let the `browser` subagent open pages, click through flows, inspect console and network errors, take screenshots, and verify visual fixes before completing a task.

- **App**: Built-in browser automation (personal Google Accounts, Google Workspace pay-as-you-go, Gemini Team, and Gemini Enterprise plans (with **Browser access** enabled), and connected Google Cloud pay-as-you-go projects): ask in plain language or run `/browser` to launch browser subagents directly inside the built-in browser, with no Chrome install or setup required. Run multiple `browser` subagents simultaneously in isolated tabs with an animated live cursor, zero focus theft, a one-click **Stop** takeover button, and pause-and-resume sign-in handoff. On free-tier or unmanaged Google Workspace accounts (without Workspace pay-as-you-go, Gemini Team, Gemini Enterprise, or a connected Google Cloud project) and older App builds, run `/browser` to drive your local Google Chrome (`v144+`) through Chrome DevTools MCP.
- **CLI**: Run `/browser` to drive local Google Chrome (`v144+`) through Chrome DevTools MCP in an isolated subagent context. Capture screenshots, console and network logs, performance traces, Lighthouse audits, and optional MP4 session recordings.

### Slash commands

Type `/` in the App's message box or the CLI's prompt box to run commands such as `/plan`, `/grill-me`, `/goal`, `/boost`, `/schedule`, `/swarm`, and `/teamwork`. Some commands are available on only one surface, and `/boost` and `/teamwork` require a paid plan.

### Mentions and quoting

- **App**: Type `@` in the message box to mention files, folders, rules, and past conversations, or select text in a response, file, diff, or artifact and click **Quote** to add it to your next message.
- **CLI**: Type `@` in the prompt box to mention files and directories, or start your prompt with `@` and a subagent's name to send that subagent a message.

### Voice transcription

- **App**: Click the microphone button next to the message box to start recording, and click it again to stop (or press Ctrl + M). Words are transcribed in real time into the message box, with your recent conversation and the text around your cursor given to the speech recognizer. Voice works in the message box and in artifact comments. For a spoken, two-way conversation, use voice mode.
- **CLI**: Run `/voice live` or press F6 to start voice mode. Run `/voice dictate` or `/record`, or press F5, to dictate into the prompt box. When the CLI runs on a remote machine, run `agy mic-serve` on your local machine to stream your microphone to it. Voice dictation in the CLI is available on personal accounts and, from CLI `v1.6.0`, on Gemini Enterprise plans managed in the Gemini Admin Console; other business and enterprise accounts aren't supported.

### Remote Control

Remote Control allows you to drive and monitor your Antigravity App sessions and Antigravity CLI instances across multiple machines from any web browser: work from any device; keep your local setup (agents keep full access to your workstation's files, toolchains, credentials, and Git worktrees); get browser push notifications when tasks complete or when your input is needed.

- **App**: In **Settings**, open **Environments** (under **System**) and turn on **Enable Remote Control**. You can then enter a **Device name** to identify the computer and scan the QR code or click **copy link** (or click **Pair a new device** on supported work accounts).
- **CLI**: Run `/remote-control` to turn on Remote Control for the active terminal session, and `/remote-control off` to turn it off. Start the CLI with the `--remote-control` flag for a new session. Run `agy remote-control start` to keep a headless CLI instance available in the background.

### Remote Agents

Remote Agents run your agent sessions and tools in an isolated, Google-managed remote environment so tasks continue executing even when your local machine is asleep or offline.

- **Workspaces and resources**: Connect projects to GitHub repositories, Google Drive files, and uploaded files, and connect Marketplace plugins such as GitHub, Google Workspace apps, and partner integrations.
- **Repeatable environments, credentials, and skills**: Configure setup scripts via `/env-setup` (`.agents/environment.json` or **Project Settings** > **Environment**), store global or per-project **Network secrets** and **Environment variables**, and use repository rules (`AGENTS.md` / `GEMINI.md`), `.agents/skills`, and uploaded personal skills.
- **Source control, terminal, previews, browser, and automations**: Stage, commit, and push Git changes, open an interactive terminal, inspect live app and interactive HTML previews, run browser automation, schedule recurring automations, and coordinate parallel `/swarm` teams.
- **Access from anywhere**: Start and monitor remote conversations from the Antigravity App, the Antigravity CLI, or any desktop or mobile browser at antigravity.google.com.
- **Availability**: Available on all personal Google Account plans (Free, Google AI Plus, Google AI Pro, and Google AI Ultra), and on eligible Gemini Team plans and Google Workspace pay-as-you-go when enabled by an administrator (off by default; not available on **Gemini Enterprise**). Cloud scheduled Automations require Google AI Pro, Google AI Ultra, or an eligible work plan.
- Start a remote conversation: in the App's left sidebar, click the new-project button next to **Projects** to create a remote project, or open antigravity.google.com in any browser. In the CLI, start with `agy --remote-agent`; add `--project` to open a specific project, and run `/projects` to create projects and attach resources.

### Skills, rules, and MCP servers

- **Skills**: Give the agent folders of instructions, each with a `SKILL.md` file, that it follows when working on specific tasks.
- **Rules**: Set persistent instructions, coding standards, and architectural constraints that apply to every conversation.
- **MCP servers**: Connect the agent to local developer tools, databases, and remote APIs through the Model Context Protocol.
- **MCP Apps**: Extend MCP tools with interactive HTML views in the Antigravity App while running the same tools as plain-text MCP tools in the Antigravity CLI.

### JSON hooks

JSON hooks allow you to execute custom local shell scripts at critical stages of an Antigravity agent's execution cycle. You can intercept and control the agent's behavior before tool calls, after model responses, or at loop stopping conditions, configured globally or per workspace using simple JSON files.

### Plugins

Plugins are namespaced bundles that can contain skills, agents, rules, MCP servers, and hooks as a single deployable unit.

- **App**: In the left sidebar, click **Plugins**, and then open the **Marketplace** tab to browse and install plugins. Plugins that you install in the App also appear in the CLI.
- **CLI**: Run `/plugin` to open the plugin manager, and press Tab to switch between the **Installed** and **Discover** tabs. Run `agy plugin install <plugin-name>` to install a plugin, and use `agy plugin list`, `enable`, `disable`, and `uninstall` to manage your plugins.

## Notes

- Antigravity skills (`SKILL.md`), rules, MCP servers, hooks, plugins and subagents are Antigravity's own mechanisms; they are separate products from Claude Code (anthropic-claude-code-extend), OpenAI Codex (openai-codex), OpenCode (opencode-usage) and Gemini CLI (google-gemini-cli).
- The `.agents/skills` path used for Antigravity skills is the same directory that `npx skills add` uses for Codex / OpenCode installs; skills placed there are visible to Antigravity.
- The source also has an Antigravity Mobile tab for each feature, a **Deploy and host apps** section, and Mobile-only features; they aren't covered here.
- Source contradiction: the features page still says CLI voice dictation isn't available for business or enterprise accounts. The availability above follows the `/voice` command page (https://antigravity.google/docs/cli/commands/voice), which also names Gemini Team plans, Google Workspace pay-as-you-go, and Google Cloud console–managed Gemini Enterprise accounts as unsupported.
- Source: https://antigravity.google/docs/features (retrieved 2026-12-26)

## Related

- [Features: Antigravity App](./features-app.md)
- [Features: Antigravity CLI](./features-cli.md)
- [Orchestrator](./orchestrator.md)
- [Cheat sheet: slash commands and customization](./cheatsheet-slash-and-customize.md)
