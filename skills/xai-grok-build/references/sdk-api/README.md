# sdk-api

| Name | Description | Path |
| --- | --- | --- |
| Grok Build SDK Overview | The `@cursor/sdk` (TypeScript) and `cursor-sdk` (Python) packages, with local and cloud runtimes behind one interface | [overview.md](./overview.md) |
| TypeScript SDK: Installation and Quick Start | Installing `@cursor/sdk`, runtime support, single-file bundles, and running a first local agent | [typescript-install-quickstart.md](./typescript-install-quickstart.md) |
| TypeScript SDK: Creating Agents | `Agent.create()` with `local` or `cloud` runtimes, `systemPrompt`, and `Agent.prompt` | [typescript-create-agent.md](./typescript-create-agent.md) |
| TypeScript SDK: Grok Build Router | The Router as the `auto-smart` model with an `optimize_for` parameter | [typescript-router.md](./typescript-router.md) |
| TypeScript SDK: Runs and Sending Messages | `agent.send()` runs, streaming, cancel, steer, and usage | [typescript-runs.md](./typescript-runs.md) |
| TypeScript SDK: Stream Events, Interaction Updates and Conversation Types | `SDKMessage`, `InteractionUpdate`, and `ConversationTurn` types | [typescript-stream-events.md](./typescript-stream-events.md) |
| TypeScript SDK: Resuming, Listing and Managing Agents | Resuming, listing, archiving, and local stores, plus billed usage and lifecycle | [typescript-agent-management.md](./typescript-agent-management.md) |
| TypeScript SDK: The Cursor Namespace | Account-level reads, catalog reads, login, and process-wide configuration under `Cursor` | [typescript-cursor-namespace.md](./typescript-cursor-namespace.md) |
| TypeScript SDK: MCP Servers and Subagents | Configuration sources, inline MCP server definitions, and inline subagent definitions | [typescript-mcp-subagents.md](./typescript-mcp-subagents.md) |
| TypeScript SDK: Restricting the Toolset and Custom Tools | `tools` and `disallowedTools` restrictions and custom tools exposed as an MCP server | [typescript-tools.md](./typescript-tools.md) |
| TypeScript SDK: Sandbox, Auto-review, Hooks and Artifacts | Controls for gating local tool calls and listing or downloading artifacts | [typescript-safety.md](./typescript-safety.md) |
| TypeScript SDK: Configuration Reference | Option tables and types for agent, model, message, and image options | [typescript-config-reference.md](./typescript-config-reference.md) |
| TypeScript SDK: Errors and Known Limitations | SDK error classes, retry handling, and diagnostic fields | [typescript-errors.md](./typescript-errors.md) |
| Python SDK: Installation, Agents and Clients | Installing `cursor-sdk` and using sync and async clients, typed dataclasses, and agents | [python-sdk.md](./python-sdk.md) |
| Python SDK: Grok Build Router | The Router as the `auto-smart` model with an `optimize_for` parameter | [python-router.md](./python-router.md) |
| Python SDK: Runs, Streaming and Stream Events | `agent.send()` runs, the `Run` type, streaming, and message types | [python-runs.md](./python-runs.md) |
| Python SDK: Resuming, Listing, Usage and the Cursor Namespace | Reattaching to agents, listing agents and runs, archiving, billed usage, and account reads | [python-agent-management.md](./python-agent-management.md) |
| Python SDK: MCP Servers, Subagents, Tools, Hooks and Artifacts | Inline MCP servers, subagents, toolset restriction, custom Python tools, hooks, and artifacts | [python-extensions.md](./python-extensions.md) |
| Python SDK: Configuration Reference | Option tables and dataclasses for agent, model, MCP, and message options | [python-config-reference.md](./python-config-reference.md) |
| Python SDK: Errors, Troubleshooting and Known Limitations | SDK errors extending `CursorAgentError`, retry logic with `is_retryable` and `retry_after` | [python-errors.md](./python-errors.md) |
| Grok Build SDK Bridge | A local server exposing the TypeScript SDK over a Connect/protobuf protocol for other languages | [sdk-bridge.md](./sdk-bridge.md) |
| Grok Build SDK Changelog | Release notes for `@cursor/sdk` and `cursor-sdk`, versions 1.0.20 through 1.5.4 | [sdk-changelog.md](./sdk-changelog.md) |
| Grok Build API Overview | The programmatic APIs, authentication, API keys, ETag caching, and error responses | [api-overview.md](./api-overview.md) |
| Grok Build API Rate Limits | Rate limits for the Admin, Organization, Analytics, AI Code Tracking, Bugbot, and Cloud Agents APIs, and the 429 format | [api-rate-limits.md](./api-rate-limits.md) |
| Extension API (vscode.cursor) | Registering MCP servers and plugin paths from VS Code extensions without editing config files | [extension-api.md](./extension-api.md) |
| permissions.json Reference | MCP tool and terminal command allowlists, `autoRun`, and the Auto-review classifier | [reference-permissions.md](./reference-permissions.md) |
| sandbox.json Reference | Sandbox network access, filesystem paths, and temporary directory settings | [reference-sandbox.md](./reference-sandbox.md) |
| Plugins Reference | Building, structuring, and submitting plugins, with manifests and marketplace requirements | [reference-plugins.md](./reference-plugins.md) |
| Third Party Hooks | Loading Claude Code hook configurations so the same hook scripts work in Grok Build | [reference-third-party-hooks.md](./reference-third-party-hooks.md) |
| Deeplinks | `cursor://` deeplinks that pre-fill prompts, commands, and rules for the user to review | [reference-deeplinks.md](./reference-deeplinks.md) |
| Ignore File (.cursorignore) | `.cursorignore` syntax and which directories and files Grok Build can access | [reference-ignore-file.md](./reference-ignore-file.md) |
| Agents Window Keyboard Shortcuts | Keyboard shortcuts in the Agents Window | [reference-keyboard-shortcuts.md](./reference-keyboard-shortcuts.md) |
| Background commands | Background commands in the Grok Build SDK | [background-commands.md](./background-commands.md) |
