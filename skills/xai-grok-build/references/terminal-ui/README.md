# terminal-ui

| Name | Description | Path |
| --- | --- | --- |
| Terminal UI overview | Installing, signing in to, and first running the `grok` command, plus headless use, updates, and requirements | [overview.md](./overview.md) |
| Agents Window (landing page) | Entry page of the Agents Window desktop app, with a pointer to the Terminal UI | [agents-window-overview.md](./agents-window-overview.md) |
| The new Grok Build CLI | New features of the unified CLI (agent messaging, workflows, Remote Control, cloud send) and rollback to the older version | [whats-new.md](./whats-new.md) |
| Session modes | Agent, Plan, Ask, Auto, and Always-approve session modes and how to switch between them | [modes.md](./modes.md) |
| Slash commands | The TUI slash command list and skill commands | [slash-commands.md](./slash-commands.md) |
| Goals (`/goal`) | Running an objective across many rounds without prompting each step | [goals.md](./goals.md) |
| Workflow commands | Using `/create-workflow`, `/workflow`, and `/deep-research` to orchestrate background subagents | [workflows.md](./workflows.md) |
| Terminal UI keyboard shortcuts | Keybindings of the Terminal UI and differences between terminals | [keyboard-shortcuts.md](./keyboard-shortcuts.md) |
| Settings and config scopes | Configuration scopes for `config.toml`, `grok inspect`, and configuration examples | [settings.md](./settings.md) |
| Environment variables | The list of `GROK_*` environment variables | [settings-environment-variables.md](./settings-environment-variables.md) |
| config.toml: models and MCP servers | Keys of the `[models]`, `[model.<id>]`, and `[mcp_servers]` tables | [settings-toml-models-mcp.md](./settings-toml-models-mcp.md) |
| config.toml: tools, sandbox, session | Keys of the `[tools]`, `[sandbox]`, `sandbox.toml`, `[session]`, and `[cli]` tables | [settings-toml-tools-sandbox.md](./settings-toml-tools-sandbox.md) |
| config.toml: UI | Keys of the `[ui]` tables, including the status line, display refresh, and contextual hints | [settings-toml-ui.md](./settings-toml-ui.md) |
| config.toml: permissions, features, skills and plugins | Keys of the `[permission]`, `[features]`, `[subagents]`, `[memory]`, `[goal]`, `[skills]`, `[plugins]`, and `[compat.*]` tables | [settings-toml-permissions-features.md](./settings-toml-permissions-features.md) |
| Video output storage under ZDR | S3-compatible storage setup for generated videos under Zero Data Retention | [zdr-video-storage.md](./zdr-video-storage.md) |
| Enterprise: network requirements | Required hosts, TLS, and proxy behavior for the TUI | [enterprise-network.md](./enterprise-network.md) |
| Enterprise: configuration layers | The five configuration layers and `requirements.toml` for managed deployments | [enterprise-configuration.md](./enterprise-configuration.md) |
| Enterprise: authentication | Session authentication methods: OIDC, device code, external auth providers, API keys, and login restrictions | [enterprise-authentication.md](./enterprise-authentication.md) |
| Enterprise: security controls | Enterprise policy for sandbox pinning, headless permission modes, and locking always-approve off | [enterprise-security-controls.md](./enterprise-security-controls.md) |
| Enterprise: privacy and data lifecycle | How session data moves through Grok Build and how Zero Data Retention (ZDR) applies | [enterprise-data-lifecycle.md](./enterprise-data-lifecycle.md) |
| Headless and scripting | Using `grok -p` for scripts and bots, with output formats and flags | [headless-scripting.md](./headless-scripting.md) |
| ACP (Agent Client Protocol) | Integrating with IDEs and tools through `grok agent stdio`, with an example | [acp.md](./acp.md) |
| CLI reference | The `grok` subcommands and common flags | [cli-reference.md](./cli-reference.md) |
| Terminal support | Troubleshooting color, clipboard, key input, and full-screen issues in terminals, multiplexers, and SSH | [terminal-support.md](./terminal-support.md) |
