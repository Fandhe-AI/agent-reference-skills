# configuration

| Name | Description | Path |
| --- | --- | --- |
| Settings command (/settings) | Dialog to view and edit all settings, stored in settings.json | [settings-command.md](./settings-command.md) |
| Settings reference tables | All available settings grouped by category, in the order shown in the /settings UI | [settings-reference.md](./settings-reference.md) |
| Custom commands | Save and reuse frequently used prompts as personal shortcuts, per project or globally | [custom-commands.md](./custom-commands.md) |
| Custom command arguments | Context-aware injection with {{args}} or default argument handling | [custom-command-arguments.md](./custom-command-arguments.md) |
| Custom command shell and file injection | Shell execution with !{...} and file or directory injection with @{...} in command prompts | [custom-command-injection.md](./custom-command-injection.md) |
| Ignoring files (.geminiignore) | Excludes paths from supporting tools, similar to .gitignore | [geminiignore.md](./geminiignore.md) |
| Project context (GEMINI.md) | Instructional context files that give the model project instructions, a persona, or style guides | [gemini-md.md](./gemini-md.md) |
| System prompt override (GEMINI_SYSTEM_MD) | Full replacement of core system instructions with your own Markdown file | [system-prompt-override.md](./system-prompt-override.md) |
| Model configuration (modelConfigs) | Deterministic control of model hyperparameters through aliases and overrides | [model-configuration.md](./model-configuration.md) |
| Themes | Predefined color themes, changed with the /theme command or the theme setting | [themes.md](./themes.md) |
| Custom color themes | Custom themes defined in settings.json, a standalone theme.json, or an explicit file path | [custom-themes.md](./custom-themes.md) |
| Trusted folders | Asks you to approve a folder before loading its project-specific configuration | [trusted-folders.md](./trusted-folders.md) |
| Enterprise configuration: system settings | System-wide settings files that enforce a baseline configuration for all users on a machine | [enterprise-configuration.md](./enterprise-configuration.md) |
| Enterprise security controls: tools, MCP and sandbox | Settings-based patterns for restricting tool access, managing MCP catalogs, and enforcing sandboxing | [enterprise-security-controls.md](./enterprise-security-controls.md) |
| Enterprise network, telemetry and authentication | Proxy routing, telemetry for auditing, enforced authentication method, and restricted corporate login domains | [enterprise-network-auth.md](./enterprise-network-auth.md) |
| Enterprise admin controls | Policies set in the Management Console that are enforced globally and cannot be overridden locally | [enterprise-admin-controls.md](./enterprise-admin-controls.md) |
