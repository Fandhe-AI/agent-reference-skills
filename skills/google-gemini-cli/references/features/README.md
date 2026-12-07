# features

| Name | Description | Path |
| --- | --- | --- |
| Auto Memory | Experimental feature that mines past sessions in the background and proposes memory updates and Agent Skills for review | [auto-memory.md](./auto-memory.md) |
| Checkpointing | Automatic snapshots of project state before AI-powered tools modify files, reverted with /restore | [checkpointing.md](./checkpointing.md) |
| Headless mode | Non-interactive interface returning structured text or JSON output without a terminal UI | [headless-mode.md](./headless-mode.md) |
| Git worktrees (experimental) | Gives each Gemini session its own copy of the codebase so concurrent tasks do not collide | [git-worktrees.md](./git-worktrees.md) |
| IDE integration | Workspace context and native in-editor diffing via the VS Code companion extension or ACP | [ide-integration.md](./ide-integration.md) |
| IDE integration troubleshooting | Error messages, causes, and solutions for the VS Code companion extension and ACP integrations | [ide-integration-troubleshooting.md](./ide-integration-troubleshooting.md) |
| IDE companion plugin specification | Interface specification for building a companion plugin that enables IDE mode in other editors | [ide-companion-spec.md](./ide-companion-spec.md) |
| ACP mode | Programmatic control over JSON-RPC on stdio, mainly for IDE and developer tool integrations | [acp-mode.md](./acp-mode.md) |
| Notifications (experimental) | System notifications when a session completes or needs attention, such as waiting for tool approval | [notifications.md](./notifications.md) |
| Rewind | The /rewind command returns to a previous conversation state and can revert AI file changes | [rewind.md](./rewind.md) |
| Sandboxing | Isolates shell commands and file modifications from the host system in a sandbox | [sandbox.md](./sandbox.md) |
| Sandbox: tool sandboxing, expansion, mounts, and advanced settings | Tool-level sandboxing, dynamic permission expansion, extra mounts, Docker, custom flags, and troubleshooting | [sandbox-advanced.md](./sandbox-advanced.md) |
| Observability with OpenTelemetry | Built-in OpenTelemetry support producing logs, metrics, and traces for any OpenTelemetry backend | [telemetry.md](./telemetry.md) |
| Telemetry logs | Timestamped log events emitted by Gemini CLI, grouped by category, with their attributes | [telemetry-logs.md](./telemetry-logs.md) |
| Telemetry metrics and traces | Custom metrics, GenAI semantic-convention metrics, and trace span attributes exported by Gemini CLI | [telemetry-metrics-traces.md](./telemetry-metrics-traces.md) |
| Token caching and cost optimization | Reuses system instructions and context with API key authentication to reduce tokens processed | [token-caching.md](./token-caching.md) |
