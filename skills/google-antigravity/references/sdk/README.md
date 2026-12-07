# sdk

| Name | Description | Path |
| --- | --- | --- |
| Authentication | Four authentication paths: Gemini Developer API, Gemini Enterprise (Express or Standard), and offline local inference | [authentication.md](./authentication.md) |
| AgentBehavior and slash commands | Tune planning, autonomy, and prompt size with `AgentBehavior`, and trigger `/plan` via `types.SlashCommand` | [agent-behavior.md](./agent-behavior.md) |
| Cancelling in-flight turns | Abort an active turn from another coroutine with `response.cancel()` or `conversation.cancel()` | [cancellation.md](./cancellation.md) |
| Isolating application data (app_data_dir) | Where the runtime writes per-conversation `brain/` artifacts, scratch files, and generated media | [app-data-dir.md](./app-data-dir.md) |
| Execution budgets (BudgetConfig) and StopReason | Cap model calls, tool executions, and token spend across a conversation and its subagents | [budgets.md](./budgets.md) |
| Built-in tools and tool groups (BuiltinTools) | The `BuiltinTools` enum, its groups, and the defaults that `LocalAgentConfig` enables | [builtin-tools.md](./builtin-tools.md) |
| CapabilitiesConfig: shell execution, output truncation, ask_question | Configure `run_command` execution, output truncation, and interactive questions | [capabilities-config.md](./capabilities-config.md) |
| Agent Skills (skills_paths and InlineSkill) | Load Agent Skills per the open specification; the SDK loads them on demand | [agent-skills.md](./agent-skills.md) |
