---
source: https://antigravity.google/docs/learn/extending-antigravity
---

# Extending Antigravity

Antigravity already reads and edits files, searches the web, runs commands, and browses pages out of the box. Add only the simplest extra layer your task needs: skills, external connections (MCP), interactive panels, background helpers, or plugins.

## Signature / Usage

Capture a skill right after a task you want to repeat:

```prompt
/learn Turn our release-notes checklist into a reusable skill.
```

## Options / Props

### Ways to extend

Start near the top and move down only when a simpler option isn't enough.

| Way to extend | What it does | When to reach for it |
| --- | --- | --- |
| **Built-in tools** | Read files, edit text, search the web, or run commands (plus [Python SDK](../sdk/custom-tools.md) functions). | Everyday work. |
| **[Skills](../customize/agent-skills.md)** | Saved step-by-step instructions, with optional templates or scripts. | Repeatable tasks. Plain text files that are fast to write or capture and loaded only when needed. |
| **[External connections (MCP)](../customize/mcp.md)** | A standard way (Model Context Protocol) to connect outside apps. | Live access to another app. |
| **[Interactive panels (MCP Apps)](../customize/mcp-apps.md)** | A clickable screen paired with MCP (Antigravity App only). | Plain text isn't enough. |
| **[Background helpers (sidecars)](../app-agent/sidecars.md)** | Custom background code running beside the App (off until enabled). | Watching events or custom schedules. |
| **[Plugins](../customize/plugins.md)** | One shareable package bundling customizations together. | Reuse or share a setup. |

### Companions

| Companion | Role |
| --- | --- |
| **[Rules](../customize/rules.md)** | Set always-on habits, like tone or naming. |
| **[Hooks](../customize/hooks.md)** | Run automatic checks before or after an action so guardrails always fire. |
| **[Custom agents](../customize/custom-subagents.md)** | Specialist roles with their own instructions and allowed tools. |

### Interactive panel vs. one-off visual vs. background helper

| Option | Behavior |
| --- | --- |
| **[MCP Apps](../customize/mcp-apps.md)** | A reusable clickable screen inside the Antigravity App: in chat, in the side panel, full page, or as a file viewer. Other surfaces show plain text. |
| **[`/generative_ui`](../cli/command-generative-ui.md)** | A one-off chart, diagram, or prototype for a single chat in the Antigravity App, with no MCP connection. |
| **[Sidecars](../app-agent/sidecars.md)** | Custom background code beside the App. Unlike MCP, which waits until you ask, a sidecar wakes up on a custom schedule or external event and can start a new chat. |

## Notes

- Source: https://antigravity.google/docs/learn/extending-antigravity (retrieved 2026-12-23)
- Antigravity skills, hooks, MCP, and plugins are separate from Claude Code, OpenAI Codex, and OpenCode equivalents (see the anthropic-claude-code-extend, openai-codex, and opencode-usage skills).

### Skill vs. external connection (MCP)

- Try a **skill** first when you just need repeatable steps. Antigravity reads only a skill's short summary until your prompt matches it (or you run `/<skill-name>` directly), so extra skills don't clutter the chat. If you already have a signed-in command-line tool, a skill can guide Antigravity through it with no extra MCP setup.
- Pick an **MCP connection** when you need live access to an app without a good command-line tool (like Google Docs, Notion, Linear, or a database), built-in sign-in prompts instead of manual login or API-key setup, cloud-hosted [Remote Agents](../app-agent/remote-agents.md) that reach an outside service, or an interactive panel (MCP App).
- They pair well: MCP opens the door to an app, and a skill teaches Antigravity how you use it. In the Python SDK you can combine custom [Python tools](../sdk/custom-tools.md) and [MCP connections](../sdk/mcp-servers.md) the same way.
- Skills follow the open Agent Skills standard (https://agentskills.io/home); Google's examples are at https://github.com/google/skills/tree/main/plugins/cloud/google-cloud-developer.

### Build skills that improve over time with `/learn`

- Walk Antigravity through a task once, or correct a mistake along the way, and run [`/learn`](../cli/command-learn.md) (App, CLI, and IDE extensions). It drafts a reusable skill or rule and shows a proposal to review and approve before saving anything.
- Run `/learn` again when you catch a new edge case; it updates the existing skill in place instead of creating a duplicate.
- Save skills in your project folder to share them with teammates, or in your personal folder to reuse them across surfaces.

### Plugins

- A plugin is a folder that bundles skills, MCP connections (including MCP App panels), custom agents, rules, and hooks under one version. Local plugins can also include sidecars, which stay off until you turn them on; sidecars aren't distributed in Marketplace bundles.
- Start in one project folder. To share your setup on GitHub or the [Marketplace](../customize/marketplace.md), package it by following [Build plugins](../customize/plugin-quickstart-and-structure.md), then the [validation and publishing checklist](../customize/plugin-validation-and-publishing.md). Plugins installed in the App update and sync to the CLI automatically.

### One workflow, every extension type

For a team that writes release notes, the pieces fit together like this:

1. Skill: save the outline, checklist, and link checker in one skill.
2. MCP: add the official Google Docs plugin from the Marketplace to read comments and edit shared drafts.
3. MCP App: open a clickable checklist beside the draft in the App. Teammates in the CLI or a code editor still get plain text.
4. Automation or sidecar: use `/automation` for a simple Monday reminder, or a sidecar for custom code that watches a folder or external event and starts a review chat.
5. A rule keeps wording consistent, a hook blocks edits to archived folders, and a custom agent runs a final accuracy pass. Bundle the pieces into one plugin so writers install them in one step.

### Quick timer or repeating task

- Use [`/schedule`](../cli/command-schedule.md) for a timer inside your current chat, [`/automation`](../cli/command-automation.md) in the App for a repeating schedule that opens a fresh chat, or a sidecar for custom event-driven background code. Check [Permissions and unattended runs](./permissions-and-unattended-runs.md) first.

### Fastest way to start

- Browse skills in **Plugins** > **Installed** (App), **Customizations** (editor side panel), or with `/skills` in the CLI. In the App's **Knowledge Work** layout, **Installed** lists plugins only.
- Install a plugin from the Marketplace in the App, with `/plugin` in the CLI, or by running `agy plugin install <name>`. See [Build with Google](../customize/build-with-google.md) for Google-maintained picks.
- Import an existing setup from [Claude Code](../migration/import-from-claude-code.md), [Codex](../migration/import-from-codex.md), [Cursor](../migration/import-from-cursor.md), or [Gemini CLI](../migration/gemini-cli-migration.md) without modifying your original files.
- For guided help, run [`/agy-customizations`](../cli/command-agy-customizations.md) in chat, or [`/mcp-app-development`](../cli/command-mcp-app-development.md) in the App to build an interactive panel.

## Related

- [Choosing a surface](./choosing-a-surface.md)
- [Choosing an agent pattern](./choosing-an-agent-pattern.md)
- [Customization discovery](../customize/customization-discovery.md)
- [Learn overview](./overview.md)
