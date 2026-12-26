---
source: https://antigravity.google/docs/plugins
---

# Plugins

Plugins package reusable skills, MCP servers, custom agents, rules, and lifecycle hooks into a single versioned unit; install from the Marketplace, a GitHub repository, or a local directory.

## Signature / Usage

```bash
# List built-in, workspace, and plugin agents
agy agents

# Start an interactive or headless session with a plugin agent
agy --agent <agent-name>
```

```json
{
  "$schema": "https://antigravity.google/schemas/v1/plugin.json",
  "name": "my-first-plugin",
  "displayName": "My First Plugin",
  "version": "1.0.0",
  "description": "Starter plugin that bundles custom skills and MCP tools.",
  "logo": "assets/logo.svg",
  "suggestedPrompts": [
    "Run a readiness check on the current project"
  ]
}
```

## Options / Props

| Component | How it extends Antigravity |
| --- | --- |
| **Skills** | Task-specific workflows, helper scripts, and reference docs loaded on demand or invoked explicitly via `/<skill-name>`. |
| **MCP servers** | Remote HTTPS or local `stdio` Model Context Protocol tool servers (`<plugin-name>_<server-name>`), including OAuth sign-in and user-prompted API key variables. |
| **Custom agents & subagents** | Specialized agents with dedicated system prompts, model tiers, and tool allowlists that can run as background subagents or as your primary session agent. |
| **Rules** | Persistent coding conventions, architectural constraints, or file-glob-scoped instructions. |
| **Lifecycle hooks** | Synchronous shell commands or prompt evaluations that inspect, block, or augment agent lifecycle events and tool calls. |
| **Sidecars** | Background processes and scheduled automations (Antigravity App only; global plugins only) that run alongside Antigravity and can start agent conversations using `agentapi`. |

| Goal | Guide |
| --- | --- |
| Browse the Marketplace catalog | marketplace.md |
| Use and manage installed plugins | This page |
| Build, validate, and publish a plugin | plugin-quickstart-and-structure.md and plugin-validation-and-publishing.md |

## Notes

- Available on: Antigravity App, Antigravity Mobile, Antigravity CLI, IDE extensions (VS Code, Visual Studio, Eclipse), Antigravity IDE.
- Using installed plugins: open a plugin's detail page and click a suggested prompt chip to start a guided task; at session startup only each enabled plugin skill's `name` and `description` are loaded and the full `SKILL.md` is read on demand; type `/<skill-name>` (for example, `/dart-add-unit-test` or `/hello`) to trigger a plugin skill. Bundled MCP tools are namespaced as `<plugin-name>_<server-name>`.
- Credentials: if a plugin declares required configuration variables, installing via the CLI leaves it disabled until configured; toggling it on in **Plugins > Installed** (or pressing Space on the plugin in the CLI's `/plugin` **Installed** tab) opens a setup dialog. A plugin using OAuth 2.0 without required variables installs enabled and prompts for browser sign-in on first tool use.
- Agents: when `subagent: true` (the default) the primary agent delegates to bundled subagents automatically; when `mainAgent: true` (the default) you can select the plugin's agent as the primary session agent (agent selector in the App, `/agents` in the CLI, or `agy --agent <agent-name>`). Bundled rules apply automatically; bundled `PreToolUse`, `PostToolUse`, `SessionStart`, and `Stop` hooks run in the background while the plugin is enabled.
- Sidecars: global plugins in the Antigravity App can bundle background sidecars (`sidecars/<sidecar-name>/sidecar.json`), which appear on the plugin's **Automations** tab under **Plugins > Installed** and run while the plugin is enabled. If a bundled sidecar declares `agent_permissions` or `arguments`, the newly added plugin starts **Disabled** until you click **More actions** (**⋮**) > **Enable** and complete the **Review permissions** dialog.
- Antigravity Mobile: **Settings > Manage plugins** (Android) or **Settings > Plugins** (iOS and iPadOS) browses the Marketplace and manages plugins for **Remote** or a paired Remote Control computer.
- Antigravity App: **Plugins** tab (below **Automations** in the left sidebar; labeled **Customizations** in earlier 2.x releases) > **Marketplace** (all available plugins) / **Installed**; click **+** on a plugin card to install, or open the card to inspect its **Overview**, **Skills**, **MCP**, **Agents**, and **Rules** tabs before clicking **Add**; use the **⋮** menu to enable, disable, or uninstall. Plugins installed in the App are synchronized to the CLI's **Installed** tab.
- Manual installation: place plugin directories in `.agents/plugins/` (workspace level, active only in that project) or `~/.gemini/config/plugins/` (global level). The CLI stages installed plugin assets in `~/.gemini/config/plugins/<plugin_name>/`. In the IDE, plugin folders go in `.agents/plugins/` or `~/.gemini/config/plugins/`; the **Customizations** dropdown in the agent side panel shows active plugin components.
- Remote Agents offer supported Marketplace plugins (including GitHub, Google Workspace apps, and partner integrations); newly added plugins take effect in new conversations; local-only plugins (such as local stdio servers or interactive-browser-login plugins) aren't carried over to remote sessions.
- Antigravity plugins are distinct from Claude Code plugins (anthropic-claude-code-extend), OpenAI Codex plugins (openai-codex), OpenCode plugins (opencode-usage), and Gemini CLI extensions (google-gemini-cli); `agy plugin import` can migrate extensions from some of them (see plugin-cli.md).
- Source: https://antigravity.google/docs/plugins (retrieved 2026-12-26)
- Tables with added or changed rows re-synced with https://antigravity.google/docs/plugins (retrieved 2026-12-26).

## Related

- [plugin-cli.md](./plugin-cli.md)
- [marketplace.md](./marketplace.md)
- [plugin-quickstart-and-structure.md](./plugin-quickstart-and-structure.md)
- [plugin-manifest.md](./plugin-manifest.md)
