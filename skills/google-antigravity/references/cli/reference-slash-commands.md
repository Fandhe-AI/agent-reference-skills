---
source: https://antigravity.google/docs/cli/reference
---

# CLI slash commands

All TUI slash commands. Type `/` inside the prompt box to open the typeahead command selection menu.

## Signature / Usage

Snippet taken from https://antigravity.google/docs/cli/conversations

```text
/compact
```

## Options / Props

| Command | Category | Alias | Execution Purpose |
| --- | --- | --- | --- |
| **`/add-dir <path>`** | Utilities | — | Add a directory path to the active workspace. |
| **[`/agents`](https://antigravity.google/docs/cli/commands/agents)** | Tools & Tasks | — | Open the [Agent Manager panel](https://antigravity.google/docs/cli/commands/agents) to switch custom agents and monitor background subagents. |
| **[`/agy-customizations`](https://antigravity.google/docs/commands/agy-customizations)** `[request]` | Tools & Tasks | — | Load the [customization reference](https://antigravity.google/docs/commands/agy-customizations) so the agent can create, fix, or explain rules, skills, plugins, hooks, and MCP servers. |
| **[`/antigravity-guide`](https://antigravity.google/docs/commands/antigravity-guide)** `[question]` | Utilities | — | Ask how to use or configure Antigravity and get an answer from the [official documentation](https://antigravity.google/docs). |
| **`/artifact`** | Tools & Tasks | — | Open the Artifact Review panel. |
| **[`/boost`](https://antigravity.google/docs/boost)** `<task>` | Reasoning | — | Run on-demand multi-agent deep reasoning loops. |
| **[`/browser`](https://antigravity.google/docs/commands/browser)** `<task>` | Tools & Tasks | — | Delegate web browsing, UI verification, and in-browser debugging to the [browser subagent](https://antigravity.google/docs/commands/browser). |
| **[`/btw`](https://antigravity.google/docs/commands/btw) `<query>`** | Utilities | — | Ask a [side question in the background](https://antigravity.google/docs/commands/btw) without interrupting the main conversation. |
| **[`/changelog`](https://antigravity.google/docs/cli/commands/changelog)** | Utilities | — | Open the [interactive release notes viewer](https://antigravity.google/docs/cli/commands/changelog) or print CLI changes in headless mode. |
| **`/clear`** | Utilities | `/new` | Clear the terminal and reset active conversation contexts. |
| **[`/codesearch`](https://antigravity.google/docs/cli/commands/codesearch) `<query>`** | Utilities | `/cs`, `/search` | Open the [interactive Code Search panel](https://antigravity.google/docs/cli/commands/codesearch) to search code across the workspace. |
| **[`/compact`](https://antigravity.google/docs/commands/compact) `[message]`** | Conversations | — | Summarize the conversation so far into a [compaction checkpoint](https://antigravity.google/docs/commands/compact) to free up context, and optionally continue with `<message>`. |
| **`/config`** | Configurations | `/settings` | Open the interactive Settings Editor overlay. |
| **[`/context`](https://antigravity.google/docs/cli/commands/context)** | Utilities | — | Open the [context usage visualization panel](https://antigravity.google/docs/cli/commands/context). |
| **`/copy [n\|btw]`** | Utilities | — | Copy the last agent response, the n-th most recent response, or the latest [`/btw`](https://antigravity.google/docs/commands/btw) answer. |
| **[`/credits`](https://antigravity.google/docs/cli/commands/credits)** | Account | — | View remaining AI credits and purchase links. |
| **[`/diff`](https://antigravity.google/docs/cli/commands/diff)** | Utilities | — | Open the [interactive diff viewer](https://antigravity.google/docs/cli/commands/diff) to view changes, turns, and commits. |
| **[`/effort`](https://antigravity.google/docs/cli/commands/effort) `[level]`** | Configurations | — | Set or inspect the active model’s [reasoning effort level](https://antigravity.google/docs/cli/commands/effort) (`low` through `max`, depending on the model). |
| **`/exit`** | Core | `/quit` | Close the TUI session and restore your host shell. |
| **`/feedback`** | Utilities | — | Open the feedback submission panel. |
| **[`/fork`](https://antigravity.google/docs/fork?tab=cli)** `[project_id]` | Conversations | `/branch` | [Branch the current conversation](https://antigravity.google/docs/fork?tab=cli) into a new parallel session, optionally in another project. |
| **[`/goal`](https://antigravity.google/docs/commands/goal)** `<objective>` | Reasoning | — | Run autonomously until the [goal is verified complete](https://antigravity.google/docs/commands/goal), without intermediate pauses. |
| **[`/grill-me`](https://antigravity.google/docs/commands/grill-me)** `[task]` | Planning | — | Have the agent [interview you](https://antigravity.google/docs/commands/grill-me) one question at a time, with a recommended answer for each, before it starts work. |
| **`/help`** | Utilities | — | Open the help panel showing commands and shortcuts. |
| **`/hooks`** | Tools & Tasks | — | Browse active pre-flight/post-format script hooks. |
| **`/keybindings`** | Configurations | — | Open the interactive Keyboard Shortcut Editor. |
| **[`/learn`](https://antigravity.google/docs/commands/learn)** `[instruction]` | Tools & Tasks | — | Capture session corrections as persistent [rules or skills](https://antigravity.google/docs/commands/learn) through a reviewable proposal. |
| **`/logout`** | Account | — | Disconnect your profile and purge authentication tokens from the secure keyring. |
| **`/mcp`** | Tools & Tasks | — | Open the Model Context Protocol (MCP) server manager. |
| **`/model`** | Configurations | — | Choose your preferred reasoning model (persists across sessions). To run a single prompt on another model without changing your default, use `/model <model> <prompt>`. |
| **`/open <path>`** | Utilities | — | Force the path to open inside your default system editor. |
| **[`/permissions`](https://antigravity.google/docs/cli/commands/permissions)** | Configurations | — | Open the interactive tool permissions manager panel. |
| **[`/plan`](https://antigravity.google/docs/plan)** `[task]` | Planning | — | Explore the codebase, clarify requirements, and draft a reviewable [Implementation Plan](https://antigravity.google/docs/implementation-plan). |
| **[`/plugin`](https://antigravity.google/docs/plugins?tab=cli)** | Tools & Tasks | `/plugins` | Open the interactive [Plugins Manager](https://antigravity.google/docs/marketplace?tab=cli) or run inline `install`, `uninstall`, `enable`, `disable`, and `list` commands. |
| **`/rename <name>`** | Conversations | — | Rename the current session thread. |
| **[`/remote-control`](https://antigravity.google/docs/remote-control?tab=cli#interactive-mode) `[on/off]`** | Utilities | — | Toggle Remote Control for the active terminal session. |
| **[`/resume`](https://antigravity.google/docs/cli/commands/resume)** | Conversations | `/switch`, `/conversation` | Open the [conversation picker overlay](https://antigravity.google/docs/cli/commands/resume) to select and load previous threads. |
| **`/rewind`** | Conversations | `/undo` | Roll back your conversation history to a previous message. |
| **[`/schedule`](https://antigravity.google/docs/commands/schedule)** `<when> <task>` | Tools & Tasks | — | Set a [one-shot timer or recurring cron schedule](https://antigravity.google/docs/commands/schedule) that wakes the agent with an instruction. |
| **`/skills`** | Tools & Tasks | — | Browse loaded local and global Agent Skills. Run `/skills reload` to reload skills from disk. |
| **[`/statusline`](https://antigravity.google/docs/cli/commands/statusline)** | Configurations | — | Open the Status Bar customization overlay. |
| **`/tasks`** | Tools & Tasks | — | Open the Task Manager panel to monitor background shell execution logs. |
| **[`/swarm`](https://antigravity.google/docs/swarm)** `<task>` | Reasoning | — | Run a [swarm](https://antigravity.google/docs/swarm) of named workers and a verifier that coordinate on a shared message board. |
| **[`/swarm board`](https://antigravity.google/docs/swarm#live-board)** | Reasoning | — | Open the [live swarm board](https://antigravity.google/docs/swarm#live-board) full screen (Alt+S). |
| **[`/teamwork`](https://antigravity.google/docs/teamwork)** `<task>` | Reasoning | — | Launch [collaborative multi-agent teams](https://antigravity.google/docs/teamwork) for long-horizon projects (paid plans). |
| **[`/title`](https://antigravity.google/docs/cli/commands/title) `[on/off]`** | Configurations | — | Toggle or set terminal window title updates. |
| **[`/usage`](https://antigravity.google/docs/cli/commands/usage)** | Utilities | `/quota` | Display model quota usage. |
| **[`/voice`](https://antigravity.google/docs/cli/commands/voice)** | Utilities | — | Talk with the agent by voice (`/voice live`) or dictate a prompt (`/voice dictate`). `/record` always dictates. |

## Notes

- These slash commands, `/hooks`, `/mcp`, `/skills`, `/plugin`, `/agents`, `/permissions`, and `/model` belong to Antigravity CLI; they are separate from the same-named commands in Claude Code (anthropic-claude-code*), OpenAI Codex (openai-codex), and OpenCode (opencode-usage).
- Antigravity loads Agent Skills from `.agents/skills/`, the same directory name this repository's distribution tooling uses for Codex and OpenCode installs; treat them as separate concerns.
- Individual command pages: command-*.md in this directory (`/agy-customizations`, `/antigravity-guide`, `/browser`, `/btw`, `/compact`, `/goal`, `/grill-me`, `/learn`, `/schedule`, `/automation`, `/generative_ui`, `/mcp-app-development`).
- Available on: Antigravity CLI.
- Source: https://antigravity.google/docs/cli/reference (retrieved 2026-12-07)

## Related

- [reference-keybindings.md](./reference-keybindings.md)
- [reference-flags-subcommands.md](./reference-flags-subcommands.md)
- [reference-settings.md](./reference-settings.md)
