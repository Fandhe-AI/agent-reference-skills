# extensions-skills-hooks

| Name | Description | Path |
| --- | --- | --- |
| Gemini CLI extensions overview | Extensions package prompts, MCP servers, commands, themes, hooks, sub-agents, and agent skills for sharing | [extensions-overview.md](./extensions-overview.md) |
| gemini extensions commands | The gemini extensions group: install, update, enable, disable, scaffold, and link extensions | [extension-manage-commands.md](./extension-manage-commands.md) |
| gemini-extension.json manifest | Manifest each extension needs in its root directory | [extension-manifest.md](./extension-manifest.md) |
| Extension settings and environment sanitization | User-provided settings such as API keys stored in an extension .env file, with environment sanitization | [extension-settings.md](./extension-settings.md) |
| Extension contents: commands, hooks, skills, sub-agents | What an extension directory can bundle, and how command name conflicts resolve | [extension-contents.md](./extension-contents.md) |
| Extension policy engine rules | Policy rules and safety checkers an extension contributes via .toml files in a policies directory | [extension-policy-engine.md](./extension-policy-engine.md) |
| Extension themes | Custom themes an extension provides in the themes array of gemini-extension.json | [extension-themes.md](./extension-themes.md) |
| Extension variables | Variable substitution in gemini-extension.json and hooks/hooks.json | [extension-variables.md](./extension-variables.md) |
| Build Gemini CLI extensions | Step-by-step guide to creating an extension from a template, with settings, commands, GEMINI.md, and a skill | [writing-extensions.md](./writing-extensions.md) |
| Extension best practices | Guidance for developing, securing, releasing, testing, and troubleshooting extensions | [extension-best-practices.md](./extension-best-practices.md) |
| Release extensions | Releasing through a Git repository or GitHub Releases, and listing in the extension gallery | [extension-releasing.md](./extension-releasing.md) |
| Migrate an extension repository and how updates work | Moving users to a new repository with migratedTo, and how extension updates are detected | [extension-migrate-and-updates.md](./extension-migrate-and-updates.md) |
| Agent Skills overview | Agent Skills extend the CLI with on-demand expertise and workflows, based on the Agent Skills open standard | [agent-skills-overview.md](./agent-skills-overview.md) |
| Managing Agent Skills | Managing skills with /skills in a session or gemini skills in the terminal | [agent-skills-management.md](./agent-skills-management.md) |
| Creating Agent Skills | Creating a skill with the built-in skill-creator or manually, with SKILL.md and optional resources | [creating-agent-skills.md](./creating-agent-skills.md) |
| Agent Skill best practices | Design principles for high-quality, reliable Agent Skills | [agent-skills-best-practices.md](./agent-skills-best-practices.md) |
| activate_skill tool | Loads specialized expertise and resources when they are relevant to a request | [activate-skill-tool.md](./activate-skill-tool.md) |
| Gemini CLI hooks overview | Scripts that run at points in the agentic loop to intercept and customize behavior | [hooks-overview.md](./hooks-overview.md) |
| Hooks configuration, environment, and management | Hooks configured in settings.json, merged across layers, with environment and management | [hooks-configuration.md](./hooks-configuration.md) |
| Hooks reference: schemas and common fields | Technical specification for hook definitions, base input, and common output fields | [hooks-reference-schema.md](./hooks-reference-schema.md) |
| Tool hooks: BeforeTool and AfterTool | Hooks that fire before and after a tool executes, matched by tool name | [hooks-tool-events.md](./hooks-tool-events.md) |
| Agent hooks: BeforeAgent and AfterAgent | Hooks around the agent turn: prompt validation before planning and response validation after | [hooks-agent-events.md](./hooks-agent-events.md) |
| Model hooks: BeforeModel, BeforeToolSelection, AfterModel | Hooks around the LLM request and response, using a stable SDK-agnostic request format | [hooks-model-events.md](./hooks-model-events.md) |
| Lifecycle and system hooks | SessionStart, SessionEnd, Notification, and PreCompress hooks | [hooks-lifecycle-events.md](./hooks-lifecycle-events.md) |
| Stable Model API (LLMRequest / LLMResponse) | Request and response structures that keep hooks from breaking across SDK updates | [hooks-stable-model-api.md](./hooks-stable-model-api.md) |
| Writing hooks: quick start | Creating a simple logging hook and choosing between the two exit-code strategies | [writing-hooks.md](./writing-hooks.md) |
| Practical hook examples | Blocking secrets in writes, injecting git history as context, and filtering tools with BeforeToolSelection | [hooks-examples.md](./hooks-examples.md) |
| Complete example: Smart Development Workflow Assistant | Example demonstrating all hook events together: memory, tool filtering, and security checks | [hooks-complete-example.md](./hooks-complete-example.md) |
| Hooks performance best practices | Keeping hooks fast, caching expensive work, choosing the right event, and filtering with matchers | [hooks-performance.md](./hooks-performance.md) |
| Debugging hooks | Strict JSON rule, file logging, stderr, independent testing, exit codes, and the hook panel | [hooks-debugging.md](./hooks-debugging.md) |
| Hooks development practices | Starting simple, documenting hooks, parsing JSON with libraries, and using version control | [hooks-development-practices.md](./hooks-development-practices.md) |
| Hook security | Threat model, project hook trust, environment redaction, and secure hook authoring | [hooks-security.md](./hooks-security.md) |
| Hooks troubleshooting | Diagnosing hooks that do not execute, time out, emit invalid JSON, or miss environment variables | [hooks-troubleshooting.md](./hooks-troubleshooting.md) |
| Hooks privacy considerations | Hook inputs and outputs may contain sensitive information; controlling telemetry and output suppression | [hooks-privacy.md](./hooks-privacy.md) |
