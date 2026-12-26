---
source: https://antigravity.google/docs/cheatsheet#common-slash-commands
---

# Cheat Sheet: Common Slash Commands and Customization

Slash commands shared by the App and CLI, and the customization building blocks (skills, rules, subagents, plugins, hooks, MCP, dynamic workflows).

## Signature / Usage

Type `/` in the message box or prompt box to filter available slash commands and skills. Customization paths live inside `.agents/` (workspace) or `~/.gemini/config/` (personal defaults):

```text
skills/<name>/SKILL.md
rules/*.md
agents/<name>.md
agents/<name>/agent.md
plugins/<plugin-folder>/
hooks.json
mcp_config.json
```

Run `/agy-customizations` or see Customization discovery for full loading priority.

## Options / Props

### Common slash commands

All commands work in both the **Antigravity App** and **Antigravity CLI**, pulled directly from the shared command registry.

| Command | What it does | Available on |
| :-- | :-- | :-- |
| `/plan` | Explores the codebase, clarifies requirements, and drafts a reviewable implementation plan before any edits. | App, CLI, IDE extensions (all editors) |
| `/grill-me` | Interviews you one question at a time, with a recommended answer for each, before the agent starts work. | App, CLI, IDE extensions |
| `/goal` | Keeps working, without pausing for confirmation, until the goal is verified complete. | App, CLI, IDE extensions |
| `/swarm` | Splits a task between named agents and a verifier that coordinate on a shared message board. All plans. | App, CLI, Web |
| `/run-workflow` | Writes and runs a script that orchestrates many agents in parallel and sequential phases. All plans. | App, CLI |
| `/browser` | Hands UI testing, screenshots, and web checks to a browser subagent, in the App’s built-in browser or in Chrome. | App, CLI, IDE extensions |
| `/schedule` | Wakes the agent later in the same conversation, once or on a recurring schedule. | App, CLI, IDE extensions |
| `/teamwork` | Starts a team of agents for multi-day projects, migrations, and research. Paid plans only. | App, CLI, IDE extensions |
| `/boost` | Runs multi-agent deep reasoning on hard bugs, race conditions, and algorithms. Paid plans only. | App, CLI, IDE extensions |
| `/btw` | Answers a side question in a read-only fork of the conversation, without interrupting the agent or adding to its history. | App, CLI, IDE extensions |
| `/antigravity-guide` | Answers questions about using and configuring Antigravity from the official documentation. | App, CLI |
| `/compact` | Summarizes the conversation so far into a checkpoint to free up space in the model’s context window. | App, CLI |
| `/learn` | Turns corrections from the session into rules or skills, through a proposal you approve. | App, CLI, IDE extensions |
| `/agy-customizations` | Loads the customization reference so the agent can create, fix, or explain rules, skills, plugins, hooks, and MCP servers. | App, CLI, IDE extensions |
| `/plugin` | Manages your plugins and browses the Marketplace. | App, CLI, IDE extensions |
| `/theme` | Creates or customizes theme plugins in Antigravity App, or switches and manages color schemes in Antigravity CLI. | App, CLI |

For **IDE extensions**, the **Available on** column shows which slash commands your editor supports; keyboard shortcuts follow each host editor's keymap.

### Customize and extend

| Feature | Path (`.agents/` or `~/.gemini/config/`) | How to use or configure | What it does |
| --- | --- | --- | --- |
| Skills | `skills/<name>/SKILL.md` | Type `/` or let the agent load automatically | Reusable task instructions, scripts, and references loaded on demand. |
| Rules | `rules/*.md`, `AGENTS.md`, `GEMINI.md` | Always on, file-scoped, or `@`-mentioned | Persistent coding conventions, style guidelines, and repo constraints. |
| Subagents | `agents/<name>.md` or `agents/<name>/agent.md` | Mention with `@` or manage with `/agents` (CLI) | Specialized agents with their own prompts and tools for delegated tasks. |
| Plugins and Marketplace | `plugins/<plugin-folder>/` | Manage with `/plugin` or browse the Marketplace | Installable bundles of skills, rules, subagents, hooks, and MCP servers. |
| Hooks | `hooks.json` | Edit hooks JSON | Shell commands triggered on agent lifecycle events (such as before or after tool calls). |
| MCP servers | `mcp_config.json` | Connect with MCP configuration | External tools, APIs, and data sources exposed to the agent. |
| MCP Apps | MCP server / plugin | Ship `ui://` HTML resources with MCP tools (App) | Interactive panels inline in chat, in the side panel, full page, or as file viewers. |
| Sidecars | `sidecars/<name>/sidecar.json` | Enable under **Automations** (App) | Background scripts and scheduled helpers managed alongside Antigravity App. |
| Custom themes | `plugins/<theme>/` (App) or `themes/` (CLI) | Run `/theme` in App or CLI | Custom UI color palettes, wallpapers, and terminal color schemes. |
| Dynamic workflows | — | Run with `/run-workflow` | Python scripts that orchestrate multiple agents in parallel or staged pipelines. |
| `@` mentions | — | Type `@` in the prompt or message box | Attach files, directories, rules, and other context directly to a prompt. |

## Notes

- Antigravity skills, rules, subagents, plugins, hooks and MCP servers are Antigravity's own mechanisms, separate from Claude Code (anthropic-claude-code-extend), OpenAI Codex (openai-codex), OpenCode (opencode-usage) and Gemini CLI (google-gemini-cli). `AGENTS.md` / `GEMINI.md` here are Antigravity rule files.
- The `.agents/skills/` location is the same directory used by `npx skills add` for Codex / OpenCode installs; skills placed there are also discovered by Antigravity.
- Next steps listed on the page: Quickstart, Slash commands overview, Skills and Rules, CLI commands, Settings (`keybindings.json`).
- Source: https://antigravity.google/docs/cheatsheet (retrieved 2026-12-23)
- Tables with added or changed rows re-synced with https://antigravity.google/docs/cheatsheet (retrieved 2026-12-26).

## Related

- [Cheat sheet: App](./cheatsheet-app.md)
- [Cheat sheet: CLI](./cheatsheet-cli.md)
- [Features shared by the App and CLI](./features-shared.md)
