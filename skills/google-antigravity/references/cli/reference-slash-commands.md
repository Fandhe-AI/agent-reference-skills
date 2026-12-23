---
source: https://antigravity.google/docs/cli/reference
---

# CLI slash commands

All TUI slash commands. Type `/` inside the prompt box to open the typeahead command selection menu.

## Signature / Usage

Snippet taken from https://antigravity.google/docs/cli/conversations (typing a slash command in the prompt box):

```text
/compact
```

Type `/` inside the prompt box to open the typeahead command selection menu.

## Options / Props

| Command | Category | Alias | Execution Purpose |
| --- | --- | --- | --- |
| **`/add-dir <path>`** | Utilities | — | Add a directory path to the active workspace. |
| **`/agents`** | Tools & Tasks | — | Open the Agent Manager panel to switch custom agents and monitor background subagents. |
| **`/agy-customizations`** `[request]` | Tools & Tasks | — | Load the customization reference so the agent can create, fix, or explain rules, skills, plugins, hooks, and MCP servers. |
| **`/antigravity-guide`** `[question]` | Utilities | — | Ask how to use or configure Antigravity and get an answer from the official documentation. |
| **`/artifact`** | Tools & Tasks | — | Open the Artifact Review panel. |
| **`/boost`** `<task>` | Reasoning | — | Run on-demand multi-agent deep reasoning loops. |
| **`/browser`** `<task>` | Tools & Tasks | — | Delegate web browsing, UI verification, and in-browser debugging to the browser subagent. |
| **`/btw` `<query>`** | Utilities | — | Ask a side question in the background without interrupting the main conversation. |
| **`/changelog`** | Utilities | — | Open the interactive release notes viewer or print CLI changes in headless mode. |
| **`/clear`** | Utilities | `/new` | Clear the terminal and reset active conversation contexts. |
| **`/codesearch`** | Utilities | `/cs`, `/search` | Removed from Antigravity CLI. Typing `/codesearch`, `/cs`, or `/search` prints a removal notice and no longer opens a search panel. |
| **`/compact` `[message]`** | Conversations | — | Summarize the conversation so far into a compaction checkpoint to free up context, and optionally continue with `<message>`. |
| **`/config`** | Configurations | `/settings` | Open the interactive Settings Editor overlay. |
| **`/context`** | Utilities | — | Open the context usage visualization panel. |
| **`/copy [n\|btw]`** | Utilities | — | Copy the last agent response, the n-th most recent response, or the latest `/btw` answer. |
| **`/credentials [list\|delete <credential-id>]`** | Account | `/creds` | Manage cloud credentials and secrets in Remote Agents sessions. Run without arguments to add or rotate secrets with masked input. |
| **`/credits`** | Account | — | View remaining AI credits and purchase links. |
| **`/detach`** | Core | — | Detach from the shared local CLI server, leaving active sessions running in the background (`v1.6.0+`). |
| **`/diff`** | Utilities | — | Open the interactive diff viewer to view changes, turns, and commits. |
| **`/effort` `[level]`** | Configurations | — | Set or inspect the active model’s reasoning effort level (`low` through `max`, depending on the model). |
| **`/exit`** | Core | `/quit` | Close the TUI session and restore your host shell. |
| **`/feedback`** | Utilities | — | Open the feedback submission panel. |
| **`/fork`** `[project_id]` | Conversations | `/branch` | Branch the current conversation into a new parallel session, optionally in another project. |
| **`/goal`** `<objective>` | Reasoning | — | Run autonomously until the goal is verified complete, without intermediate pauses. |
| **`/grill-me`** `[task]` | Planning | — | Have the agent interview you one question at a time, with a recommended answer for each, before it starts work. |
| **`/help`** | Utilities | — | Open the help panel showing commands and shortcuts. |
| **`/hooks`** | Tools & Tasks | — | Browse active pre-flight/post-format script hooks. |
| **`/keybindings`** | Configurations | — | Open the interactive Keyboard Shortcut Editor. |
| **`/learn`** `[instruction]` | Tools & Tasks | — | Capture session corrections as persistent rules or skills through a reviewable proposal. |
| **`/logout`** | Account | — | Disconnect your profile and purge authentication tokens from the secure keyring. |
| **`/mcp`** | Tools & Tasks | — | Open the Model Context Protocol (MCP) server manager. |
| **`/migrate-agent-settings`** | Configurations | — | Discover and migrate MCP servers, skills, slash commands, subagents, and instruction files from Claude Code, Codex, Cursor, and Gemini CLI into one Antigravity plugin. |
| **`/model`** | Configurations | — | Choose your preferred reasoning model (persists across sessions). To run a single prompt on another model without changing your default, use `/model <model> <prompt>`. |
| **`/open <path>`** | Utilities | — | Force the path to open inside your default system editor. |
| **`/permissions`** | Configurations | — | Open the interactive tool permissions manager panel. |
| **`/plan`** `[task]` | Planning | — | Explore the codebase, clarify requirements, and draft a reviewable Implementation Plan. |
| **`/plugin`** | Tools & Tasks | `/plugins` | Open the interactive Plugins Manager or run inline `install`, `uninstall`, `enable`, `disable`, and `list` commands. |
| **`/projects`** | Conversations | — | Create and edit local projects, or cloud projects during Remote Agents sessions. |
| **`/rename <name>`** | Conversations | — | Rename the current session thread. |
| **`/remote-control` `[on/off]`** | Utilities | — | Toggle Remote Control for the active terminal session. |
| **`/resume`** | Conversations | `/switch`, `/conversation` | Open the conversation picker overlay to select and load previous threads. |
| **`/rewind`** | Conversations | `/undo` | Roll back your conversation history to a previous message. |
| **`/schedule`** `<when> <task>` | Tools & Tasks | — | Set a one-shot timer or recurring cron schedule that wakes the agent with an instruction. |
| **`/skills`** | Tools & Tasks | — | Browse loaded local and global Agent Skills. Run `/skills reload` to reload skills from disk. |
| **`/statusline`** | Configurations | — | Open the Status Bar customization overlay. |
| **`/tasks`** | Tools & Tasks | — | Open the Task Manager panel to monitor background shell execution logs. |
| **`/swarm`** `<task>` | Reasoning | — | Run a swarm of named workers and a verifier that coordinate on a shared message board. |
| **`/swarm board`** | Reasoning | — | Open the live swarm board full screen (Alt+S). |
| **`/teamwork`** `<task>` | Reasoning | — | Launch collaborative multi-agent teams for long-horizon projects (paid plans). |
| **`/theme`** `[scheme]` | Configurations | — | Open the interactive **Color Scheme** picker, switch to a named scheme, or run `import`, `new`, and `delete` for custom color themes. See [Custom themes](../customize/themes-cli.md). |
| **`/thinking [on\|off]`** | Configurations | — | Toggle streaming the model’s full thinking in the transcript while it thinks and keeping it expanded when done (saved as `showThinking` in `settings.json`). |
| **`/title` `[on/off]`** | Configurations | — | Toggle or set terminal window title updates. |
| **`/usage`** | Utilities | `/quota` | Display model quota usage. |
| **`/voice`** | Utilities | — | Talk with the agent by voice (`/voice live`) or dictate a prompt (`/voice dictate`). `/record` always dictates. |

## Notes

- These slash commands, `/hooks`, `/mcp`, `/skills`, `/plugin`, `/agents`, `/permissions`, and `/model` belong to Antigravity CLI; they are separate from the same-named commands in Claude Code (anthropic-claude-code*), OpenAI Codex (openai-codex), and OpenCode (opencode-usage).
- Antigravity loads Agent Skills from `.agents/skills/`, the same directory name that the `npx skills add` CLI uses for Codex and OpenCode installs; treat them as separate concerns.
- Individual command pages: command-*.md in this directory (`/agy-customizations`, `/antigravity-guide`, `/browser`, `/btw`, `/compact`, `/goal`, `/grill-me`, `/learn`, `/schedule`, `/automation`, `/generative_ui`, `/mcp-app-development`).
- Available on: Antigravity CLI.
- Source: https://antigravity.google/docs/cli/reference (retrieved 2026-12-23). Images and on-page navigation links are not reproduced.

## Related

- [reference-keybindings.md](./reference-keybindings.md)
- [reference-flags-subcommands.md](./reference-flags-subcommands.md)
- [reference-settings.md](./reference-settings.md)
