# customize

| Name | Description | Path |
| --- | --- | --- |
| Rules | Persistent instructions and coding standards discovered from the filesystem and injected into agent context | [rules.md](./rules.md) |
| Rule file includes, rules.json sharing, and size limits | Referencing other files from rules, sharing rules across projects, and staying within size and token budgets | [rule-includes-and-limits.md](./rule-includes-and-limits.md) |
| Agent skills | Open-standard skills: a folder with a SKILL.md of instructions the agent follows for specific tasks | [agent-skills.md](./agent-skills.md) |
| Skill locations and invocation by surface | Where the App, CLI, and IDE discover skills, how to invoke them, and how the CLI manages plugin-bundled skills | [skill-locations.md](./skill-locations.md) |
| Custom subagents (Markdown definitions) | Reusable custom agents defined in Markdown with YAML frontmatter, or transient subagents via `define_subagent` | [custom-subagents.md](./custom-subagents.md) |
| Subagent invocation, lifecycle, and multi-agent orchestrators | How subagents spawn and end, their nesting limits, and the Boost, Swarm, and Teamwork orchestrators | [subagent-lifecycle-and-orchestration.md](./subagent-lifecycle-and-orchestration.md) |
| Subagents in the Antigravity CLI | Asynchronous delegation in the CLI: the /agents panel, custom agents, and messaging subagents | [subagents-cli.md](./subagents-cli.md) |
| Hooks | Run custom scripts at points in the execution loop to enforce rules, run linters, or capture diagnostics | [hooks.md](./hooks.md) |
| Hook matchers and supported tools | Regex matchers for PreToolUse and PostToolUse hooks and the tool names and arguments they can match | [hook-matchers-and-tools.md](./hook-matchers-and-tools.md) |
| Hook input/output contract: SessionStart, PreToolUse, PostToolUse | Hooks read JSON on stdin and return JSON on stdout; common fields and three events | [hook-input-output.md](./hook-input-output.md) |
| Hook events: PreInvocation, PostInvocation, Stop | Input and output contracts for hooks around each model invocation and at loop termination | [hook-invocation-and-stop-events.md](./hook-invocation-and-stop-events.md) |
| Model Context Protocol (MCP) in Antigravity | Connect local stdio and remote Streamable HTTP MCP servers from the App, CLI, IDE, or mcp_config.json | [mcp.md](./mcp.md) |
| MCP configuration structure, timeouts, and tool loading | The mcp_config.json schema, per-server properties, timeouts, and lazy vs. eager tool loading | [mcp-config.md](./mcp-config.md) |
| MCP authentication: Google credentials, custom headers, and signing in | Authenticate MCP servers with ADC, custom HTTP headers, or interactive OAuth | [mcp-authentication.md](./mcp-authentication.md) |
| MCP OAuth: PKCE, CIMD, DCR, redirect URIs, and manual client credentials | How OAuth-protected remote MCP servers are authenticated on local surfaces and Remote Agents | [mcp-oauth.md](./mcp-oauth.md) |
| MCP Apps | MCP tools ship an interactive HTML interface (`ui://` resource) rendered in the App | [mcp-apps.md](./mcp-apps.md) |
| MCP Apps: Antigravity entrypoints, file viewers, host actions, and limits | The `com.google.antigravity/ui` extension: entrypoints, file read/write, host actions, and limits | [mcp-apps-extensions.md](./mcp-apps-extensions.md) |
| Plugins | Package skills, MCP servers, agents, rules, and hooks into one versioned unit installable from Marketplace, GitHub, or a local directory | [plugins.md](./plugins.md) |
| Plugin management in the CLI: /plugin and agy plugin | Install, import, list, enable, disable, uninstall, and validate plugins from the CLI | [plugin-cli.md](./plugin-cli.md) |
| Build plugins: quickstart and directory structure | Create a working plugin with a custom skill, validate it locally, and understand the directory layout | [plugin-quickstart-and-structure.md](./plugin-quickstart-and-structure.md) |
| Plugin manifest (plugin.json), JSON schema, and path variables | Required plugin.json fields, the JSON schema, supported components, and `${PLUGIN_ROOT}` variables | [plugin-manifest.md](./plugin-manifest.md) |
| Plugin components: skills and MCP servers | Author skills and MCP server definitions bundled in a plugin, including variables, OAuth, and Remote Agents | [plugin-component-skills-and-mcp.md](./plugin-component-skills-and-mcp.md) |
| Plugin components: subagents, rules, and lifecycle hooks | Author custom agents, rules, and lifecycle hooks bundled in a plugin | [plugin-component-agents-rules-hooks.md](./plugin-component-agents-rules-hooks.md) |
| Validating and publishing plugins | Validate with `agy plugin validate`, handle CI, run the pre-publish checklist, and submit to the Marketplace | [plugin-validation-and-publishing.md](./plugin-validation-and-publishing.md) |
| Marketplace | Discover, install, and manage curated Google and partner plugins from the App and CLI | [marketplace.md](./marketplace.md) |
| Marketplace plugin catalog | Curated Google and partner plugins with the plugin IDs used by `agy plugin install` | [marketplace-catalog.md](./marketplace-catalog.md) |
| Build with Google | Curated official Google plugins bundling skills, MCP servers, rules, and agents for Google ecosystems | [build-with-google.md](./build-with-google.md) |
| Agent permissions (Antigravity App, updated permission settings) | Unified permission engine evaluating sensitive tool operations against Deny, Ask, and Allow lists, plus presets | [permissions.md](./permissions.md) |
| Agent permissions: previous permission settings (business and enterprise accounts) | The earlier permission model for business and enterprise accounts, with the extra `unsandboxed` action | [permissions-previous.md](./permissions-previous.md) |
| Workspace trust | Restricted Mode for untrusted project folders in the Antigravity App | [workspace-trust.md](./workspace-trust.md) |
| Antigravity CLI permissions | Fine-grained allow / ask / deny rules in settings.json, execution modes, and CLI defaults | [permissions-cli.md](./permissions-cli.md) |
| Terminal sandbox (Antigravity App, updated permission settings) | The terminal sandbox isolates agent shell commands in OS-level boundaries, controlled by the permission preset | [sandbox.md](./sandbox.md) |
| Terminal sandbox: previous permission settings (business and enterprise accounts) | Sandbox configuration for business and enterprise accounts, including security presets and unsandboxed escape hatches | [sandbox-previous.md](./sandbox-previous.md) |
| Terminal sandbox in the Antigravity CLI | Enable and configure the OS-level terminal sandbox with settings.json, `--sandbox`, and `--mode=auto` | [sandbox-cli.md](./sandbox-cli.md) |
| Settings: Antigravity App and Antigravity IDE | Settings architecture and layouts in the App, and execution, strict mode, and sandbox settings in the IDE | [settings-app-and-ide.md](./settings-app-and-ide.md) |
| Antigravity CLI settings file, panel, and rendering modes | Where preferences are stored, how they are read and saved, the /config panel, overrides, and rendering modes | [settings-cli.md](./settings-cli.md) |
| Antigravity CLI configuration options | Options in the /config panel and settings.json: safety, display, editor, conversations, and AI credits | [settings-cli-options.md](./settings-cli-options.md) |
| Antigravity CLI object settings: permissions, statusLine, title, sandboxProxy, customModelsConfig, gcp, orchestrator, voice | settings.json keys whose values are JSON objects | [settings-cli-object-settings.md](./settings-cli-object-settings.md) |
| Custom themes: Antigravity App theme plugins | Create, apply, and edit App theme plugins (palettes, syntax, wallpapers) with `/theme` | [themes-app.md](./themes-app.md) |
| Custom themes: Antigravity CLI color schemes | `/theme` commands, importable formats, native JSON theme keys, live reload, and adaptive mode | [themes-cli.md](./themes-cli.md) |
| CLI keybindings configuration | Customize CLI keyboard shortcuts by mapping actions to hotkey sequences in keybindings.json | [keybindings.md](./keybindings.md) |
| Customization discovery | Where rules, skills, agents, plugins, hooks, and MCP servers load from, scan depth, and precedence on name conflicts | [customization-discovery.md](./customization-discovery.md) |
| Discovery manifests and personal customization folders | JSON manifests (skills.json, rules.json, agents.json, plugins.json) that load customizations from non-standard locations | [discovery-manifests.md](./discovery-manifests.md) |
| Slash commands overview | Catalog of slash commands grouped by purpose, with availability across the App, CLI, and IDE extensions | [slash-commands.md](./slash-commands.md) |
| Firebase Studio migration | Move a Firebase Studio project to the local Antigravity IDE automatically or with the Firebase CLI | [firebase-studio-migration.md](./firebase-studio-migration.md) |
