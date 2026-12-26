---
source: https://antigravity.google/docs/slash-commands
---

# Slash commands overview

Catalog of Antigravity slash commands grouped by purpose, with where each is available (App, CLI, Web, IDE extensions).

## Signature / Usage

```prompt
/plan Refactor our authentication middleware to support OIDC token verification with JWKS caching
```

```prompt
/schedule "0 9 * * 1-5" Run git fetch, prune stale local branches, and summarize pending PR reviews.
```

```prompt
/browser Open http://localhost:3000/dashboard, verify that the analytics charts render, and capture a screenshot.
```

```text
/btw Which file did you say defines the UserSession interface?
```

```prompt
/compact Keep the API schema findings, and now add integration tests for the handler.
```

## Options / Props

Plan before you build:

| Command | What it does | Available on |
| --- | --- | --- |
| `/plan` | Explores the codebase, clarifies requirements, and drafts a reviewable implementation plan before any edits. | App, CLI, IDE extensions (all editors) |
| `/grill-me` | Interviews you one question at a time, with a recommended answer for each, before the agent starts work. | App, CLI, IDE extensions |

Delegate work:

| Command | What it does | Available on |
| --- | --- | --- |
| `/goal` | Keeps working, without pausing for confirmation, until the goal is verified complete. | App, CLI, IDE extensions |
| `/boost` | Runs multi-agent deep reasoning on hard bugs, race conditions, and algorithms. Paid plans only. | App, CLI, IDE extensions |
| `/swarm` | Splits a task between named agents and a verifier that coordinate on a shared message board. All plans. | App, CLI, Web |
| `/teamwork` | Starts a team of agents for multi-day projects, migrations, and research. Paid plans only. | App, CLI, IDE extensions |
| `/run-workflow` | Writes and runs a script that orchestrates many agents in parallel and sequential phases. All plans. | App, CLI |
| `/browser` | Hands UI testing, screenshots, and web checks to a browser subagent, in the App's built-in browser or in Chrome. | App, CLI, IDE extensions |
| `/automation` | Sets up a recurring background task that you manage in the Automations tab. | App, Web |
| `/schedule` | Wakes the agent later in the same conversation, once or on a recurring schedule. | App, CLI, IDE extensions |

Get help:

| Command | What it does | Available on |
| --- | --- | --- |
| `/btw` | Answers a side question in a read-only fork of the conversation, without interrupting the agent or adding to its history. | App, CLI, IDE extensions |
| `/codesearch` | Removed from Antigravity CLI; ask the agent to search your workspace instead. | CLI |
| `/voice` | Talks with the agent out loud in voice mode, or dictates a prompt with a live transcript. | CLI |
| `/generative_ui` | Builds an interactive widget, such as a diagram, chart, or explainer, in the side panel or inline in the conversation. | App |
| `/antigravity-guide` | Answers questions about using and configuring Antigravity from the official documentation. | App, CLI |

Review and manage sessions:

| Command | What it does | Available on |
| --- | --- | --- |
| `/diff` | Shows workspace changes, commit history, and the agent's turns in an interactive diff viewer. | CLI |
| `/compact` | Summarizes the conversation so far into a checkpoint to free up space in the model's context window. | App, CLI |
| `/context` | Shows how much of the model's context window the conversation uses. | CLI |
| `/resume` | Finds and reopens a past conversation. | CLI |
| `/agents` | Switches between custom agents and monitors background subagents. | CLI |

Customize the agent:

| Command | What it does | Available on |
| --- | --- | --- |
| `/learn` | Turns corrections from the session into rules or skills, through a proposal you approve. | App, CLI, IDE extensions |
| `/agy-customizations` | Loads the customization reference so the agent can create, fix, or explain rules, skills, plugins, hooks, and MCP servers. | App, CLI, IDE extensions |
| `/mcp-app-development` | Loads the MCP Apps development guide so the agent can build, theme, package, or debug interactive MCP App plugins. | App |
| `/plugin` | Manages your plugins and browses the Marketplace. | App, CLI, IDE extensions |
| `/theme` | Creates or customizes theme plugins in the App, or switches and manages color schemes in the CLI. See [themes-app.md](./themes-app.md) and [themes-cli.md](./themes-cli.md). | App, CLI |

Configure the CLI:

| Command | What it does | Available on |
| --- | --- | --- |
| `/permissions` | Manages the agent's permission rules in an interactive panel. | CLI |
| `/effort` | Sets how much reasoning effort the model spends, trading speed for depth. | CLI |
| `/statusline` | Turns the status line on or off, or sets a command that renders it. | CLI |
| `/title` | Turns live terminal window titles on or off. | CLI |

Account and updates:

| Command | What it does | Available on |
| --- | --- | --- |
| `/usage` | Shows how much of your model quota you've used. | CLI, IDE extensions (JetBrains, Android Studio, Zed, Xcode) |
| `/credits` | Shows your AI credit balance, with links to buy more. | CLI |
| `/changelog` | Opens the Antigravity CLI release notes in your terminal. | CLI |

In the Antigravity App and the VS Code, Visual Studio, and Eclipse extensions, check usage under **Settings** > **Usage** (labeled **Models & Usage** or **Models** in earlier releases) or **Model selector** > **View Usage** instead of `/usage`.

### Chain multiple commands

Leading slash commands, including skills, can be combined in one prompt, separated by spaces or newlines. They activate in the order typed, and everything from the first non-command word is the prompt:

```prompt
/plan /grill-me Design the webhook retry queue for billing events
```

### Hide a skill from the `/` menu

To hide a skill from the `/` menu and `/<skill-name>` resolution while keeping it available for the agent to discover and use on its own, set `disable-slash-command: true` in its `SKILL.md` frontmatter:

```yaml
---
name: internal-helper
description: Formats error codes during code generation.
disable-slash-command: true
---
```

## Notes

- In Antigravity Mobile (Android, iOS, and iPadOS), the `/` menu surfaces available slash commands, installed skills, workflows, and, on paired Remote Control sessions, MCP prompts from your active Cloud or host environment.
- Available on: Antigravity App, Antigravity Mobile, Antigravity CLI, Web, IDE extensions (VS Code, Visual Studio, Eclipse, JetBrains, Android Studio, Zed, Xcode), Antigravity IDE. Type `/` in the prompt box of the App, Mobile, or the CLI to open the command menu and keep typing to filter. "IDE extensions" means VS Code, Visual Studio, and Eclipse unless noted; the standalone Antigravity IDE has the same commands as the VS Code extension.
- To turn the `/grill-me` interview into a plan, use both: `/plan /grill-me <task>`.
- To choose between `/boost`, `/swarm`, and `/teamwork`, see the Swarm page section "Choose between Swarm, Teamwork, Boost, and subagents" (https://antigravity.google/docs/swarm#choose-between-swarm-teamwork-boost-and-subagents); orchestration details are in subagent-lifecycle-and-orchestration.md.
- User, workspace, and installed plugin skills appear in the `/` menu as `/<skill-name>` (plugin skills have no `/<plugin>:<skill>` prefix) and can't override built-in system commands or `/plugin` (see skill-locations.md). For keyboard shortcuts, CLI launch flags, and every CLI slash command see the cheat sheet and CLI reference (cli/reference-slash-commands.md).
- Antigravity slash commands are specific to this product and differ from the slash commands of Claude Code (anthropic-claude-code), OpenAI Codex (openai-codex), OpenCode (opencode-usage), and Gemini CLI (google-gemini-cli).
- Source: https://antigravity.google/docs/slash-commands (retrieved 2026-12-26)

## Related

- [../cli/reference-slash-commands.md](../cli/reference-slash-commands.md)
- [subagent-lifecycle-and-orchestration.md](./subagent-lifecycle-and-orchestration.md)
- [plugins.md](./plugins.md)
