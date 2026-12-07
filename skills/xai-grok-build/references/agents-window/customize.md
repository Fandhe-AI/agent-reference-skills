---
source: https://docs.grok.com/build/agents-window/customize-cursor
---

# Customize Grok Build

Plugins, skills, and MCPs customize Grok Build for your workflows. The **Customize** page, opened from the sidebar, brings them into one place at the user, team, or workspace level.

## Signature / Usage

Home paths that hold extension config:

```text
~/.cursor/skills/
```

```text
~/.agents/skills/
```

```text
~/.cursor/mcp.json
```

## Options / Props

### Extension components

| Component | Description |
|:----------|:------------|
| **Plugins** | Distributable bundles that package rules, skills, subagents, commands, MCP servers, and hooks. Install from the marketplace or a team marketplace. |
| **Rules** | Persistent instructions that shape how Agent works with your code: project rules, user rules, team rules, or `AGENTS.md`. |
| **Skills** | Specialized capabilities Agent loads when relevant, packaged in `SKILL.md` files. |
| **Subagents** | Specialized assistants Agent delegates to for parallel or isolated work. Each runs in its own context window. |
| **Hooks** | Scripts that observe, control, or extend the agent loop at specific lifecycle events. |
| **Commands** | Reusable prompts you invoke with `/` in Agent chat. Commands are markdown files that define a focused workflow or action. |

### What each surface reads from your home folder

| Home path | Editor | Legacy CLI (`cursor-agent`) | Hosted Cloud Agent | Self-hosted worker |
| :-- | :-- | :-- | :-- | :-- |
| `~/.cursor/skills/` | Yes | Yes | No. Sync skills instead. | Yes, and listed in the `/` menu |
| `~/.agents/skills/` | Yes | Yes | No | Yes, to the agent. Not listed in the `/` menu. |
| `~/.cursor/agents/` (subagents) | Yes | No | No | Yes |
| `~/.cursor/commands/` | Yes | Yes | No | Yes |
| `~/.cursor/mcp.json` | Yes | Yes | No | Command and loopback URL servers, read when the worker starts |
| `~/.cursor/hooks.json` | Yes | Yes | No | Yes |
| `~/.cursor/plugins/local/` | If local plugin imports are allowed | If local plugin imports are allowed | No | If local plugin imports are allowed |

## Notes

- From Customize you can browse and install plugins, skills, and MCPs from the Grok Build Marketplace (https://cursor.com/marketplace) with one click; install Team MCP servers shared through your team's Default marketplace; see your team leaderboard of the most popular plugins, skills, and MCPs; add and manage plugins, skills, MCPs, subagents, rules, commands, and hooks; filter by scope (you, workspace, team); and open plugin canvases for shared setup templates.
- Config in your home folder applies only on the machine where it lives. The Grok Build Terminal UI (`grok`) reads `~/.grok/` and optional `[compat.cursor]` paths in `config.toml`. A self-hosted worker reads the home folder of the account it runs as. A hosted Cloud Agent runs on a Grok Build VM whose home folder doesn't hold your files, so it uses synced skills, dashboard MCP servers, and plugins installed for your account and team. Synced personal skills load in Cloud Agents on both hosted VMs and self-hosted workers.
- A self-hosted worker also loads the `.mdc` rule files in its own `~/.cursor/rules/`. MCP servers for self-hosted workers are configured at cursor.com/agents, the same as for hosted Cloud Agents; a worker also runs command (stdio) servers bundled in its local plugins and command and loopback URL servers in its own `~/.cursor/mcp.json`.
- Marketplace leaderboard: shows the most popular entries across your team; community plugins and MCP servers are at cursor.directory.
- The source text still contains Cursor names, URLs and paths (page path `customize-cursor`, `~/.cursor/`, `cursor-agent`, cursor.com/marketplace).
- Distinct from Claude Code, OpenAI Codex, and OpenCode plugins, skills, MCP, subagents, and hooks; this page describes Grok Build only.
- Source: https://docs.grok.com/build/agents-window/customize-cursor (retrieved 2026-12-07)
- See also: Plugins (https://docs.grok.com/build/agents-window/plugins)
- See also: Rules (https://docs.grok.com/build/agents-window/rules)
- See also: Skills (https://docs.grok.com/build/agents-window/skills)
- See also: MCP (https://docs.grok.com/build/agents-window/mcp)
- See also: Subagents (https://docs.grok.com/build/agents-window/subagents)
- See also: Hooks (https://docs.grok.com/build/agents-window/hooks)
