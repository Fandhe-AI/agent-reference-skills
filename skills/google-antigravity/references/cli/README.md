# cli

| Name | Description | Path |
| --- | --- | --- |
| agy acp (Agent Client Protocol) | `agy acp` starts an ACP server so editors such as Zed, JetBrains IDEs, Android Studio, and Xcode can run the CLI agent | [acp.md](./acp.md) |
| Reviewing artifacts | Audit generated code, review proposals, attach line comments, and verify media before applying edits | [artifacts-review.md](./artifacts-review.md) |
| CLI best practices | Workflows, prompt architectures, and local configuration choices to maximize velocity while keeping control | [best-practices.md](./best-practices.md) |
| Managing conversations | Resume prior threads, scope history to workspaces, fork, rewind, or compact sessions | [conversations.md](./conversations.md) |
| agy conversations (list, clean, compact) | List, clean, or compact saved conversations from the shell without launching the TUI | [conversations-subcommand.md](./conversations-subcommand.md) |
| CLI AI credits | Monitor AI Premium credits and usage quotas tied to your subscription | [credits.md](./credits.md) |
| Headless mode (print mode) and output formats | Run the CLI non-interactively with `-p` for scripts and CI, with machine-readable output | [headless.md](./headless.md) |
| Headless stdin streaming (--input-format stream-json) | One continuous conversation process fed prompts on stdin; each prompt runs a full turn | [headless-stdin-streaming.md](./headless-stdin-streaming.md) |
| Headless model selection, permissions, exit codes, and CI | Pin a model, effort, or agent; headless permissions, exit codes, and CI usage | [headless-options.md](./headless-options.md) |
| Execution modes | Control whether the CLI pauses to ask before modifying files or running commands | [modes.md](./modes.md) |
| Prompting and interaction | Interaction patterns, multiline composition, interruption, and media pasting in the prompt box | [prompting.md](./prompting.md) |
| CLI slash commands | All TUI slash commands, opened by typing `/` in the prompt box | [reference-slash-commands.md](./reference-slash-commands.md) |
| Default keybindings | Default keyboard shortcuts for global, prompt, navigation, and approval operations | [reference-keybindings.md](./reference-keybindings.md) |
| CLI flags and subcommands | Startup flags for `agy` and standalone subcommands that run without the TUI | [reference-flags-subcommands.md](./reference-flags-subcommands.md) |
| settings.json configuration keys | Every `settings.json` key with its type and default; omitted keys use their defaults | [reference-settings.md](./reference-settings.md) |
| CLI settings and tips | Where settings and keybindings live, quick tips, and the default keybinding table | [settings-and-tips.md](./settings-and-tips.md) |
| Status line customization | Route active agent metadata as JSON to a script that customizes the TUI status line | [statusline.md](./statusline.md) |
| Terminal title customization | Configure dynamic terminal window titles from a script | [title.md](./title.md) |
| CLI troubleshooting | Diagnose PATH, self-updater lock, keyring, and SSH clipboard issues | [troubleshooting.md](./troubleshooting.md) |
| Vim editor mode | Edit prompts with modal Vim keybindings instead of the default text editor | [vim-editor-mode.md](./vim-editor-mode.md) |
| /agy-customizations | Load the customization reference before creating or changing rules, skills, plugins, hooks, or MCP configs | [command-agy-customizations.md](./command-agy-customizations.md) |
| /antigravity-guide | Ask how to use Antigravity; answers come from the official product documentation | [command-antigravity-guide.md](./command-antigravity-guide.md) |
| /automation | Set up a scheduled background automation by describing it to the agent (Antigravity App and Antigravity Web, not in the CLI) | [command-automation.md](./command-automation.md) |
| /browser | Hand a web task to the browser subagent to open pages, inspect activity, and verify visual fixes | [command-browser.md](./command-browser.md) |
| /btw | Ask a quick side question while the agent keeps working; it does not join the main conversation | [command-btw.md](./command-btw.md) |
| /changelog | Browse versioned Antigravity CLI release notes in a scrollable viewer, or print them headlessly | [command-changelog.md](./command-changelog.md) |
| /compact | Summarize the conversation into a structured checkpoint to continue with a smaller context | [command-compact.md](./command-compact.md) |
| /context | Inspect token consumption and context window usage in the Context Usage panel | [command-context.md](./command-context.md) |
| /credits | Open a panel showing your AI Premium credit balance, usage summary, and purchase links | [command-credits.md](./command-credits.md) |
| /effort | Adjust the active model's reasoning effort level (low, medium, high, xhigh, max) | [command-effort.md](./command-effort.md) |
| /permissions | Manage allow, deny, and ask permission rules interactively in the Permissions Manager | [command-permissions.md](./command-permissions.md) |
| /statusline | Toggle the TUI status line or configure a custom rendering command | [command-statusline.md](./command-statusline.md) |
| /title | Toggle the dynamic terminal window title on or off | [command-title.md](./command-title.md) |
| /usage | View model quota usage (alias /quota) in the Models & Quota panel, or via `agy usage` | [command-usage.md](./command-usage.md) |
| /generative_ui | Show an answer as an interactive widget (diagram, chart, explainer) built as an HTML artifact (Antigravity App only, not in the CLI) | [command-generative-ui.md](./command-generative-ui.md) |
| /goal | Run a long objective autonomously until the agent is confident the goal is fulfilled | [command-goal.md](./command-goal.md) |
| /grill-me | The agent interviews you one question at a time, with a recommended answer each, before starting work | [command-grill-me.md](./command-grill-me.md) |
| /learn | Capture a session's learnings as a rule or skill through a reviewable proposal | [command-learn.md](./command-learn.md) |
| /mcp-app-development | Load the MCP Apps development guide before building, theming, packaging, or debugging an MCP App plugin (Antigravity App only, not in the CLI) | [command-mcp-app-development.md](./command-mcp-app-development.md) |
| /schedule | Set a one-time timer or recurring cron schedule that wakes the agent with an instruction | [command-schedule.md](./command-schedule.md) |
| /agents | Open the Agent Manager panel to switch custom agents and monitor, inspect, or terminate background subagents | [command-agents.md](./command-agents.md) |
| /codesearch | Removed from Antigravity CLI; reference for older CLI versions | [command-codesearch.md](./command-codesearch.md) |
| /diff | Review workspace changes, per-turn agent diffs, and the commit tree in an interactive diff viewer with line comments | [command-diff.md](./command-diff.md) |
| Agent View | Full-screen split view to monitor, search, and triage parallel conversations (v1.6.0+) | [agent-view.md](./agent-view.md) |
| Shared local CLI server | `agy server`, `/detach`, Remote Agents sessions, and related settings | [shared-local-server.md](./shared-local-server.md) |
| /resume | Browse, search, rename, delete, and resume past conversations, or resume from the shell with `agy -c` | [command-resume.md](./command-resume.md) |
| /voice | Dictate prompts by voice or start a spoken two-way session, including voice over SSH with `agy mic-serve` | [command-voice.md](./command-voice.md) |
| Web UI (--hub) | Run `agy --hub` to serve the browser-based Antigravity workspace from a local or remote machine (v1.6.0+) | [hub.md](./hub.md) |
