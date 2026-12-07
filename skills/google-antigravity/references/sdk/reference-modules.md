---
source: https://antigravity.google/docs/sdk/reference
---

# API reference: package, modules, and top-level exports

Module-by-module reference for the public classes, functions, enums, exceptions, and environment variables in the `google-antigravity` Python SDK (`v0.1.24`, Python 3.10+, Apache-2.0).

## Signature / Usage

```bash
pip install google-antigravity
pip install "google-antigravity[otel]"  # Optional OpenTelemetry tracing hooks
```

```python
from google.antigravity import types, policy, hooks, triggers, beta, models
```

## Options / Props

### Public modules

| Module | Contents |
| --- | --- |
| `google.antigravity` | `Agent`, agent configs, model types, system instructions, media helpers, `CapabilitiesConfig`, `BuiltinTools`, `CompactionConfig`, `InlineSkill`, `ToolContext`, `UsageMetadata`, `SandboxStatus`, `ToolExecutionError`, `beta`. |
| `google.antigravity.models` | `DEFAULT_MODEL`, `DEFAULT_IMAGE_GENERATION_MODEL`, endpoints, options, `ThinkingLevel`, `ServiceTier`, `ModelTarget`, `ModelType`. |
| `google.antigravity.types` | Full Pydantic V2 boundary type library (all 73 config, response, step, tool, MCP, subagent, budget, interaction, stop, multimodal, and error types). |
| `google.antigravity.policy` | Policy builders, presets, `Policy`, `AutoPolicy`, and `Decision` (plus `enforce`, `flatten_policies`, `Predicate`, `AskUserHandler` in `google.antigravity.hooks.policy`). |
| `google.antigravity.hooks` | Lifecycle hook base classes, 10 hook classes and decorators, `HookContext`, `policy` (plus `HookRunner` in `google.antigravity.hooks.hook_runner`). |
| `google.antigravity.triggers` | `trigger`, `Trigger`, `TriggerContext`, `every`, `on_file_change`, `FileChange`, `FileChangeKind` (plus `TriggerRunner` in `google.antigravity.triggers.trigger_runner`). |
| `google.antigravity.tools` | `ToolContext` (`tools.tool_context`), `ToolRunner` and `ToolWithSchema` (`tools.tool_runner`). |
| `google.antigravity.conversation.conversation` | `Conversation` stateful Layer 2 session API. |
| `google.antigravity.connections.connection` | `AgentConfig`, `Connection`, `ConnectionStrategy`, `DebugConfig`, `resolve_active_tools`. |
| `google.antigravity.connections.local` | `LocalAgentConfig`, `LiteRTAgentConfig`, `LiteRTBackend`, `LocalOpenAIAgentConfig`, `LocalConnection`, `LocalConnectionStrategy`, `LocalConnectionStep`, `callable_to_tool_proto`, and structured built-in tool result models (`ToolOutput`). |
| `google.antigravity.beta` | `beta` decorator, `BetaNamespace`, `is_beta`, `workflows`, `WorkflowResult`, `WorkflowProgress`. |
| `google.antigravity.utils` | `utils.interactive` (terminal REPL and approval hooks), `utils.otel` (OpenTelemetry hooks), `utils.state` (`StateStore`). |

### Top-level `google.antigravity.__all__` (39 symbols)

| Group | Symbols |
| --- | --- |
| Entry point and configs | `Agent`, `AgentConfig`, `LocalAgentConfig`, `LiteRTAgentConfig`, `LiteRTBackend`, `LocalOpenAIAgentConfig` |
| Models, endpoints, and retries | `ModelTarget`, `ModelType`, `ModelEndpoint`, `GeminiAPIEndpoint`, `VertexEndpoint`, `GeminiModelOptions`, `ThinkingLevel`, `ServiceTier`, `RetryConfig`, `ModelAPIRetryConfig`, `ModelOutputRetryConfig` |
| Capabilities, skills, and context | `CapabilitiesConfig`, `BuiltinTools`, `AgentBehavior`, `CompactionConfig`, `ToolOutputTruncationConfig`, `InlineSkill`, `ToolContext` |
| System instructions | `SystemInstructions`, `TemplatedSystemInstructions`, `SystemInstructionSection`, `CustomSystemInstructions` |
| Multimodal content | `Content`, `Image`, `Document`, `Audio`, `Video`, `from_file`, `from_bytes` |
| Telemetry, status, errors, and beta | `UsageMetadata`, `SandboxStatus`, `ToolExecutionError`, `beta` |

## Notes

- Platform wheels exist for macOS `arm64`/`x86_64`, Linux `manylinux_2_17` and `musllinux_1_1` `aarch64`/`x86_64`, and Windows `amd64`/`arm64`. Submodules (`types`, `policy`, `hooks`, `triggers`, `beta`, `models`) can be imported with `from google.antigravity import ...`.
- Further reference sections are split into [reference-agent-configs.md](./reference-agent-configs.md), [reference-models.md](./reference-models.md), [reference-responses-conversation.md](./reference-responses-conversation.md), [reference-types.md](./reference-types.md), [reference-policy-hooks-triggers.md](./reference-policy-hooks-triggers.md), [reference-tools-beta-utils.md](./reference-tools-beta-utils.md); environment variables are in [environment-variables.md](./environment-variables.md).
- Source: https://antigravity.google/docs/sdk/reference (retrieved 2026-12-07)

## Related

- [overview.md](./overview.md)
- [reference-agent-configs.md](./reference-agent-configs.md)
