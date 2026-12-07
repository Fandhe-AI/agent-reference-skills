---
source: https://docs.grok.com/build/modes-and-commands
---

# Slash commands

The TUI has pager-local slash commands, plus a smaller set provided by `xai-grok-shell`. User-invocable skills also appear as slash commands.

## Signature / Usage

Use `/context` to check current context usage.

```text
/compact [context]
```

## Options / Props

### Core TUI commands

| Command | What it does |
| ------- | ------------ |
| `/quit` (alias `/exit`) | Quit the application |
| `/help` | Browse commands and keyboard shortcuts |
| `/home` | Return to the welcome screen |
| `/new` (alias `/clear`) | Start a new session |
| `/resume` | Resume a previous session |
| `/sessions` | Switch, rename, or close active sessions |
| `/fork` | Branch the current session into a peer agent |
| `/rename <title>` (alias `/title`) | Rename the current session |
| `/share` | Share the current session via URL |
| `/session-info` | Show session info |
| `/context` | View context usage |
| `/compact [context]` | Compact conversation history |
| `/rewind` | Rewind to a previous turn |
| `/export` | Export the conversation to a file or clipboard |
| `/copy [N]` | Copy the last (or Nth-latest) response to the clipboard |
| `/find` | Search the conversation scrollback |
| `/transcript` | View the full transcript in your pager (`$PAGER`) |
| `/model <name>` (alias `/m`) | Switch the active model |
| `/effort` | Set reasoning effort for the current model |
| `/always-approve` | Toggle always-approve mode |
| `/auto-review` | Toggle auto mode (classifier; when feature enabled) |
| `/plan [description]` | Enter plan mode |
| `/view-plan` | View the current plan |
| `/btw <question>` | Ask a side question without interrupting |
| `/loop [interval] <prompt>` | Run a prompt on a recurring interval—see Background Tasks (`/build/features/background-tasks`) |
| `/imagine <prompt>` | Generate an image from a text description |
| `/imagine-video <prompt>` | Generate a video from a text description |
| `/tasks` | List background tasks, subagents, and scheduled tasks |
| `/create-workflow [description]` | Author and save a new workflow |
| `/workflow <name> [args]` | Start a workflow, list this session's runs with `runs`, or `stop` or `resume` a run |
| `/workflows` | Browse the workflows Grok found |
| `/deep-research <query>` | Run a background research workflow |
| `/queue` | List the prompts queued behind the running turn |
| `/dashboard` | Open the Agent Dashboard (`/build/features/dashboard`) |
| `/settings` (alias `/config`) | Open the settings modal |
| `/theme [name]` (alias `/t`) | Switch the color theme |
| `/compact-mode` | Toggle denser UI layout |
| `/multiline` (alias `/ml`) | Toggle multiline input |
| `/vim-mode` | Toggle vim-style scrollback keybindings |
| `/timestamps <mode>` | Set which messages show the clock time: `off`, `minimal`, or `on` |
| `/density <level>` | Set how much of each tool call the transcript shows: `Detailed`, `Diff focus`, `Balanced`, `Grouped`, or `Compact` |
| `/terminal-setup` | Check terminal and clipboard setup |
| `/config-agents` (alias `/agents`) | Manage agent definitions |
| `/personas` | Manage personas |
| `/remember <note>` | Save a memory note |
| `/import-claude` | Open the Claude settings import modal |
| `/resume-claude [session]` | Continue from a Claude Code session: the newest one for this folder, or one you name by description or ID |
| `/resume-codex [session]` | Continue from a recent Codex session, the same way |
| `/feedback [text]` | Send feedback about the current session |
| `/release-notes` (alias `/changelog`) | View release notes for the current version |
| `/usage` | View credit usage or manage billing |
| `/privacy` | Show or toggle privacy and data-retention status |
| `/login`, `/logout` | Sign in, or sign out of the current account |
| `/hooks` | Open the unified extensions modal at the Hooks tab |
| `/plugins` | Open the unified extensions modal at the Plugins tab |
| `/marketplace` | Open the unified extensions modal at the Marketplace tab |
| `/skills` | Open the unified extensions modal at the Skills tab |
| `/mcps` (alias `/connectors`) | Open the unified extensions modal at the MCP tab |

### Shell-provided commands

| Command | What it does |
| ------- | ------------ |
| `/goal <objective>` | Work toward an objective until it is verified complete—see Goals |
| `/flush` | Flush conversation memory to disk now |
| `/memory` (alias `/mem`) | Browse, view, and manage your memories |
| `/dream` | Run memory consolidation |

## Notes

- `/hooks`, `/plugins`, `/marketplace`, `/skills`, and `/mcps` all open the same extensions modal—they pre-select a tab. A few commands appear only when their feature is available (for example `/imagine` and `/loop`).
- Skills as commands: any user-invocable skill can also appear as a slash command, for example `/<skill-name>`. If names collide, use the qualified form, such as `/local:commit`.
- `/import-claude`, `/resume-claude` and `/resume-codex` bring in sessions or settings from Claude Code and Codex; Grok Build's own hooks, skills, MCP servers, plugins and subagents remain a separate product (see anthropic-claude-code-extend, openai-codex, opencode-usage).
- Source: https://docs.grok.com/build/modes-and-commands (retrieved 2026-12-07)

## Related

- [Session modes](./modes.md)
- [Goals](./goals.md)
- [Workflows](./workflows.md)
- [Keyboard shortcuts](./keyboard-shortcuts.md)
