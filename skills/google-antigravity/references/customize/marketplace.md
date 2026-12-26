---
source: https://antigravity.google/docs/marketplace
---

# Marketplace

Discover, install, and manage curated Google and partner plugins from the Antigravity App and CLI.

## Signature / Usage

```text
/plugin
```

```text
/plugin install firebase@antigravity-plugins-official
/plugin install stripe@antigravity-plugins-partners
/plugin install <local-path>
```

```text
Successfully installed plugin "firebase" from "antigravity-plugins-official".
```

```text
/plugin uninstall <plugin-name>
/plugin enable <plugin-name>
/plugin disable <plugin-name>
/plugin list
```

```bash
# Google plugins (bare name defaults to antigravity-plugins-official)
agy plugin install firebase
agy plugin install firebase@antigravity-plugins-official

# Partner plugins
agy plugin install stripe@antigravity-plugins-partners
```

```text
Installed plugin "firebase" from antigravity-plugins-official
```

```bash
agy plugin install https://github.com/<owner>/<repo>
```

```bash
agy plugin install </path/to/local/plugin>
```

```bash
agy plugin list
agy plugin list --json
```

```bash
agy plugin enable <plugin-name>
agy plugin disable <plugin-name>
agy plugin uninstall <plugin-name>
```

## Options / Props

Plugin manager keyboard shortcuts (CLI):

| Key | Tab | Action |
| --- | --- | --- |
| Tab | Both | Switch between the **Installed** tab and **Discover** tab. |
| Any key | Both | Search and filter plugins in the active tab. |
| Enter | Both | Expand plugin details (or select **Install from local directory** in **Discover**). |
| Ctrl + S | Both | Install an uninstalled plugin, or uninstall an installed plugin. |
| Space | **Installed** | Toggle enable or disable on an installed plugin. |

Deep links handled by the App:

| Destination | Link |
| --- | --- |
| Marketplace home | `antigravity://customizations/marketplaces` |
| Google plugin | `antigravity://plugin/<plugin-name>` (or `antigravity://customizations/marketplaces/antigravity-plugins-official/plugins/<plugin-name>`) |
| Partner plugin | `antigravity://customizations/marketplaces/antigravity-plugins-partners/plugins/<plugin-name>` (or `antigravity://plugin/<plugin-name>?marketplace=antigravity-plugins-partners`) |

Using installed plugins:

| Component | How to use it in your workflow |
| --- | --- |
| **Starter prompts** | In the Antigravity App (**Plugins > Installed**), open a plugin's detail view and click any **suggested prompt chip** to start a guided task immediately. |
| **Skills** | Ask for a task in natural language (Antigravity loads relevant plugin skills on demand using progressive disclosure) or invoke a skill explicitly in chat with `/<skill-name>`. |
| **MCP servers** | Ask the agent to query or act on the connected service. Bundled MCP tools (namespaced as `<plugin-name>_<server-name>`) are available automatically while the plugin is enabled. |
| **Custom agents & subagents** | The main agent delegates specialized tasks to bundled subagents automatically. You can also run a plugin's custom agent directly as your primary session agent via the agent selector in the App, `/agents` in the CLI, or `agy --agent <agent-name>` from your terminal (run `agy agents` to list all available agents). |
| **Rules & Hooks** | Run automatically in the background while the plugin is enabled. |

## Notes

- Available on: Antigravity App, Antigravity Mobile, Antigravity CLI, Web, IDE extensions (VS Code, Visual Studio, Eclipse), Antigravity IDE.
- Antigravity App: open **Plugins > Marketplace** (the **Plugins** tab is below **Automations** in the left sidebar; labeled **Customizations** in earlier 2.x releases), click a plugin card to inspect details, then **Add** (or **+** next to a plugin). Toggling a plugin that needs an API key or workspace URL on in **Plugins > Installed** opens a setup dialog; OAuth 2.0 plugins open your browser to sign in when their tools connect, and show a **Sign in required** badge until you do. Use the **⋮** menu beside an installed plugin to enable, disable, configure, or **Uninstall**. If a deep link names a plugin ID not in the catalog, the App opens the **Marketplace** browse tab.
- Antigravity Mobile: **Settings > Manage plugins** (Android) or **Settings > Plugins** (iOS and iPadOS) manages connections for **Remote** or a paired Remote Control computer, with **Browse** and **Installed** views. On **Remote**, OAuth Marketplace plugins require a personal Google Account, and **Google Cloud: Antigravity Apps** requires Google AI Pro or Google AI Ultra. Tap a plugin to see its status (**Connected**, **Installed**, or **Needs reconnect**), enable or disable it, or **Connect**; invoke installed plugin skills from the composer with `/`.
- A disabled plugin that requires setup, such as MCP configuration variables or a sidecar permission review, prompts you before it is enabled.
- Plugins installed in the App automatically sync to the CLI's **Installed** tab.
- CLI `/plugin` (alias `/plugins`): **Discover** tab (search; **Install from local directory**; Enter shows description, included components, marketplace name, and version; Ctrl + S installs or uninstalls; an installed plugin gets a green dot `●`) and **Installed** tab (search, Space to enable/disable with a prompt for required MCP `variables`, Enter for details including skills, MCP servers, rules, agents, marketplace name, local installation path, and version; Ctrl + S uninstalls).
- Marketplaces: `antigravity-plugins-official` (Google plugins; the default for a bare `<plugin-name>`) and `antigravity-plugins-partners` (partner plugins). Install from your shell requires being signed in to `agy`.
- Browse the full catalog in marketplace-catalog.md. To publish your own plugin see plugin-validation-and-publishing.md.
- The Antigravity Marketplace is a separate catalog from Claude Code plugin marketplaces (anthropic-claude-code-extend), OpenAI Codex plugins (openai-codex), OpenCode (opencode-usage), and Gemini CLI extensions (google-gemini-cli).
- Source: https://antigravity.google/docs/marketplace (retrieved 2026-12-26)

## Related

- [marketplace-catalog.md](./marketplace-catalog.md)
- [plugins.md](./plugins.md)
- [plugin-cli.md](./plugin-cli.md)
- [build-with-google.md](./build-with-google.md)
