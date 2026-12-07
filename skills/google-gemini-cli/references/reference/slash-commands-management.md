---
source: https://geminicli.com/docs/reference/commands
---

# Slash commands: agents, extensions, hooks, MCP, memory, skills, tools

Built-in `/` commands that manage subagents, custom commands, extensions, hooks, MCP servers, hierarchical memory, Agent Skills, policies and tools.

## Signature / Usage

```text
/agents list
/agents reload
/agents enable <agent-name>
/agents disable <agent-name>
/agents config <agent-name>
/commands list
/commands reload
/mcp auth <server-name>
/skills disable <name>
/skills enable <name>
/permissions trust [<directory-path>]
/tools [desc]
```

## Options / Props

| Command | Sub-commands |
| --- | --- |
| `/agents` | `list` (lists all discovered agents, including built-in, local, and remote agents); `reload` (alias: `refresh`; rescans agent directories (`~/.gemini/agents` and `.gemini/agents`) and reloads the registry); `enable`; `disable`; `config` (opens a configuration dialog for the specified agent to adjust its model, temperature, or execution limits). |
| `/commands` | `list` (list available custom command `.toml` files from all sources: user-level `~/.gemini/commands/`, project-level `<project>/.gemini/commands/`, and active extensions); `reload` (reload custom command definitions from all sources: user-level `~/.gemini/commands/`, project-level `<project>/.gemini/commands/`, MCP prompts, and extensions; picks up new or modified `.toml` files without restarting the CLI). |
| `/extensions` | `config` (configure extension settings); `disable`; `enable`; `explore` (open extensions page in your browser); `install` (from a git repo or local path); `link` (from a local path); `list` (list active extensions); `restart` (restart all extensions); `uninstall`; `update` (usage: update <extension-names>\|--all). |
| `/hooks` | `disable-all`; `disable <hook-name>`; `enable-all`; `enable <hook-name>`; `list` (or `show`, `panel`; display all registered hooks with their status). |
| `/mcp` | `auth` (authenticate with an OAuth-enabled MCP server; if no server name is provided, lists all configured servers that support OAuth authentication); `desc` (list servers and tools with descriptions); `disable`; `enable`; `list` or `ls` (default action if no subcommand is specified); `reload` (reloads all MCP servers and re-discovers their available tools); `schema` (list servers and tools with descriptions and schemas). |
| `/memory` | `list` (lists the paths of the GEMINI.md files in use for hierarchical memory); `refresh` (reload the hierarchical instructional memory from all `GEMINI.md` files found in the configured locations: global, project/ancestors, and sub-directories); `show` (display the full, concatenated content of the current hierarchical memory). |
| `/skills` | `disable <name>`; `enable <name>`; `list` (list all discovered skills and their current status (enabled/disabled)); `reload` (refresh the list of discovered skills from all tiers: workspace, user, and extensions). |
| `/policies` | `list` (list all active policies grouped by mode). |
| `/permissions` | `trust` (manage folder trust settings). |
| `/tools` | Display a list of tools that are currently available. `desc` or `descriptions`: show detailed descriptions of each tool, including each tool's name with its full description as provided to the model. `nodesc` or `nodescriptions`: hide tool descriptions, showing only the tool names. |

## Notes

- `/extensions`: see Gemini CLI Extensions documentation.
- `/memory`: for how `GEMINI.md` files contribute to hierarchical memory, see the CLI Configuration documentation.
- `/skills` manages Gemini CLI Agent Skills ("on-demand expertise and specialized workflows"); `/hooks` manages Gemini CLI hooks ("intercept and customize Gemini CLI behavior at specific lifecycle events"); `/agents` manages local and remote subagents. These are distinct from Claude Code (anthropic-claude-code-* skills), OpenAI Codex (openai-codex) and OpenCode (opencode-usage) features of the same names.
- Source: https://geminicli.com/docs/reference/commands (v0.72.1, retrieved 2026-12-07)

## Related

- [slash-commands-session.md](./slash-commands-session.md)
- [slash-commands-general.md](./slash-commands-general.md)
- [policy-engine.md](./policy-engine.md)
