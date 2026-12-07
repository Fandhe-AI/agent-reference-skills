# configuration-reference

| Name | Description | Path |
| --- | --- | --- |
| Configuration layers | Ways to configure the CLI (environment variables, command-line arguments, settings files) and their fixed order of precedence | [configuration-layers.md](./configuration-layers.md) |
| Settings files | JSON settings files for persistent configuration, located in four places | [settings-files.md](./settings-files.md) |
| Example settings.json | Example settings.json with the nested structure introduced in v0.3.0 | [example-settings-json.md](./example-settings-json.md) |
| general | Editor, approval mode, updates, notifications, checkpointing, Plan Mode, retries, session retention | [settings-general.md](./settings-general.md) |
| ide / privacy / billing | IDE integration, usage-statistics privacy, and AI-credit and Vertex AI billing behavior | [settings-ide-privacy-billing.md](./settings-ide-privacy-billing.md) |
| modelConfigs: aliases and overrides | Named model-config presets, custom aliases, customOverrides, and overrides | [settings-model-configs-aliases.md](./settings-model-configs-aliases.md) |
| modelConfigs: modelDefinitions | Registry of model metadata including tier, family, and features | [settings-model-configs-definitions.md](./settings-model-configs-definitions.md) |
| modelConfigs: modelChains | Availability policy chains that define model fallback behavior | [settings-model-configs-chains.md](./settings-model-configs-chains.md) |
| agents | Per-agent overrides and the browser agent | [settings-agents.md](./settings-agents.md) |
| context | Context file names, directory tree, discovery limits, include directories, and file filtering | [settings-context.md](./settings-context.md) |
| mcp and useWriteTodos | Which MCP servers start, are allowed, or are excluded; useWriteTodos toggle | [settings-mcp.md](./settings-mcp.md) |
| advanced | Node.js memory, DNS resolution order, .env exclusions, and the bug report command | [settings-advanced.md](./settings-advanced.md) |
| experimental | Gemma, voice mode, ADK sessions, subagents, worktrees, extension management, memory, and profiles | [settings-experimental.md](./settings-experimental.md) |
| hooksConfig and hooks | Toggle for the hooks system and hook arrays per event | [settings-hooks.md](./settings-hooks.md) |
| contextManagement | History windows, per-message token limits, tool output distillation, and output masking | [settings-context-management.md](./settings-context-management.md) |
| admin | Lets administrators restrict YOLO mode, extensions, MCP servers, and agent skills | [settings-admin.md](./settings-admin.md) |
| mcpServers | Connection definitions for one or more MCP servers | [settings-mcp-servers.md](./settings-mcp-servers.md) |
| Environment variables and .env files | Environment variables as a way to configure applications, including .env files | [environment-variables.md](./environment-variables.md) |
| Environment variable redaction | Best-effort redaction of potential secrets from environment variables during tool execution | [environment-variable-redaction.md](./environment-variable-redaction.md) |
| Command-line arguments | Arguments that override other configuration for a single session | [command-line-arguments.md](./command-line-arguments.md) |
| Context files (hierarchical instructional context) | Context files (GEMINI.md by default) that provide instructional context to the model | [context-files.md](./context-files.md) |
| Sandboxing | Running potentially unsafe operations in a sandbox, disabled by default, with several ways to enable it | [sandboxing.md](./sandboxing.md) |
