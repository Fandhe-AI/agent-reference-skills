---
source: https://docs.grok.com/build/agents-window/plugins
---

# Plugins

Plugins package rules, skills, agents, commands, MCP servers, and hooks into distributable bundles. Grok Build supports the Agent Plugins open standard (agent-plugins.org) alongside its own plugin format. This page covers the Agents Window; for the Terminal UI see Skills, plugins, and marketplaces in the Terminal UI (https://docs.grok.com/build/features/skills-plugins-marketplaces).

## Signature / Usage

Agent Plugin layout:

```text
my-plugin/
├── plugin.json
├── skills/
│   └── code-reviewer/
│       └── SKILL.md
└── mcp.json
```

Agent Plugins require a root `plugin.json` with the standard's schema identifier:

```json
{
  "$schema": "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json",
  "name": "my-plugin",
  "description": "Portable code review tools",
  "version": "1.0.0",
  "author": { "name": "Your Name" }
}
```

Grok Build Plugin layout:

```text
my-plugin/
├── .cursor-plugin/
│   └── plugin.json
├── rules/
│   └── coding-standards.mdc
├── skills/
│   └── code-reviewer/
│       └── SKILL.md
└── mcp.json
```

Grok Build Plugin manifest (only `name` is required):

```json
{
  "name": "my-plugin",
  "description": "Custom development tools",
  "version": "1.0.0",
  "author": { "name": "Your Name" }
}
```

MCP install deeplink:

```text
cursor://anysphere.cursor-deeplink/mcp/install?name=$NAME&config=$BASE64_ENCODED_CONFIG
```

## Options / Props

### What plugins contain

| Component | Available in | Description |
|:----------|:-------------|:------------|
| **Rules** | Grok Build Plugins | Persistent AI guidance and coding standards (`.mdc` files) |
| **Skills** | Both formats | Specialized agent capabilities for complex tasks |
| **Agents** | Grok Build Plugins | Custom agent configurations and prompts |
| **Commands** | Grok Build Plugins | Agent-executable command files |
| **MCP Servers** | Both formats | Model Context Protocol integrations |
| **Hooks** | Grok Build Plugins | Automation scripts triggered by events |

### Plugin installation modes (team marketplaces)

| Mode | Behavior |
| --- | --- |
| **Default Off** | Developers can find the plugin and choose whether to install it. |
| **Default On** | The plugin is installed by default, but developers can opt out. |
| **Required** | The plugin is always installed and cannot be uninstalled. |

## Notes

- Formats: Agent Plugins (spec-conformant `plugin.json` at the plugin root, packaging skills and MCP servers) and Grok Build Plugins (`.cursor-plugin/plugin.json`, adding rules, agents, commands, hooks, and variables). Grok Build does not expand the standard's `${PLUGIN_ROOT}` and `${PLUGIN_DATA}` variables in `mcp.json`; use `${CURSOR_PLUGIN_ROOT}`. Spec: agent-plugins.org and github.com/agentplugins/agent-plugins-spec.
- Plugin canvases: prebuilt shared setup templates, such as the Hex Canvas (data visualizations) and the Atlassian Canvas (Jira and Confluence view). Open from an installed plugin in Customize.
- Marketplace: https://cursor.com/marketplace distributes plugins as Git repositories submitted through the Grok Build team; every plugin is manually reviewed. Community plugins and MCP servers are at cursor.directory.
- Team marketplaces (Teams and Enterprise): Teams plan up to 1 team marketplace (the Default marketplace doesn't count toward the imported limit); Enterprise unlimited, and only admins can add them. Manage under **Dashboard -> Plugins & MCPs**. The **Default** team marketplace (cannot be renamed or deleted) connects shared plugins and MCP servers across the Agents Window, IDE, and Grok Build TUI; adding a Team MCP server to it does not install or enable it for every developer. Migrating: under **Team servers**, **Add to** > **Team marketplace**; removing a linked MCP plugin or deleting the marketplace can delete the Team MCP server for local users and Cloud Agents.
- Marketplace access: available to everyone in the team by default; admins can restrict to selected Organization Groups (SCIM can sync group membership; team-level SCIM directory group configurations are not migrated automatically).
- Add a plugin from its marketplace page: **Add to Grok Build** > **Add to Team** > select marketplaces > set **Plugin Installation** > **Add Plugin**. **Allow Members to Publish** (Default marketplace, on by default) controls whether members can publish personal skills.
- Serve from a synced copy: on a GitHub-imported team marketplace, turn on **Serve from a synced copy** so members don't need GitHub access to the source repo (GitLab, Bitbucket, and Azure DevOps imports keep serving from the source repository).
- Add a team marketplace: **Dashboard -> Plugins & MCPs** > **New marketplace** > **Create here** or **Import from a repository** (GitHub, GitLab, Bitbucket, Azure DevOps), then **Manage marketplace** to add plugins, set **Marketplace access**, optionally **Enable auto refresh**. Example repository: fieldsphere/cursor-team-marketplace-template.
- Keeping up to date: auto refresh (GitHub imports; requires the Cursor GitHub App on the repository; re-indexes at most once every 10 minutes) or manual **Refresh**. A running Cloud Agent keeps the plugin versions it started with. For marketplaces created with "Import from a repository", new plugins are picked up automatically; for individually added plugins, re-import the repository URL.
- Publish a skill to your team (Teams and Enterprise): **Customize** > **Skills** > open the personal skill > **Publish**. Grok Build packs it into a plugin named after the skill and adds it to the Default marketplace; installs are opt-in (the author gets it automatically). Publishing moves the skill out of `~/.cursor/skills/`; update with **Sync changes** or **Sync**; **Unpublish** returns it. To use personal skills with your own Cloud Agents without sharing, sync them instead.
- Installing: **Customize** > find the plugin > **Install** > project or user scope. Grok Build detects the format from the manifest. Manage installed plugins, MCP servers, rules, and skills from Customize; rules can be toggled between **Always**, **Agent Decides**, and **Manual**.
- A `workspaceOpen` hook can return plugin paths to load on workspace open (see Hooks).
- Test locally: place the plugin in `~/.cursor/plugins/local/my-plugin`, restart Grok Build or run **Developer: Reload Window**, and confirm in **Customize**. On Enterprise, admins control this with **Allow local plugin imports** under **Dashboard -> Settings -> Marketplace and plugins** (off by default; also controls **Import from Disk**). If a marketplace plugin of the same name is installed, both load in the editor and legacy CLI. Symlinks load only when the target resolves inside that folder. The Terminal UI (`grok`) loads local plugins from `.grok/plugins/` and `~/.grok/plugins/`. Submit for review at cursor.com/marketplace/publish; `.cursor-plugin/marketplace.json` supports multi-plugin repositories. Template: github.com/cursor/plugin-template. Full manifest schema: https://docs.grok.com/build/agents-window/reference/plugins.
- The source text still contains Cursor names, URLs and paths (`.cursor-plugin/`, `cursor://`, `CURSOR_PLUGIN_ROOT`, cursor.com).
- Distinct from Claude Code plugins, OpenAI Codex plugins, and OpenCode plugins; this page describes Grok Build only.
- Source: https://docs.grok.com/build/agents-window/plugins (retrieved 2026-12-07)

## Related

- [Customize](./customize.md)
- [Skills](./skills.md)
- [MCP](./mcp.md)
- [Hooks](./hooks.md)
- [Rules](./rules.md)
