---
source: https://antigravity.google/docs/sdk/observability
---

# Evaluations and benchmarks (.eval())

Use the fluent `.eval()` preset on `AgentConfig` (`LocalAgentConfig`, `LiteRTAgentConfig`, or `LocalOpenAIAgentConfig`) to benchmark coding and agentic tasks under a standardized, autonomous configuration.

## Signature / Usage

```python
def eval(
    self,
    thinking_level: ThinkingLevel | None = ThinkingLevel.HIGH,
) -> Self: ...
```

```python
async def evaluate_task(workspace: str, task_prompt: str) -> dict[str, object]:
    config = LocalAgentConfig(
        workspaces=[workspace],
        capabilities=CapabilitiesConfig(
            run_command_config=types.RunCommandConfig(
                enable_sandbox=True,
                timeout_seconds=300,
            ),
        ),
        budget_config=types.BudgetConfig(max_model_calls=40),
    ).eval(thinking_level=ThinkingLevel.HIGH)

    async with Agent(config) as agent:
        response = await agent.chat(task_prompt)
        final_text = await response.text()

        tool_calls = [call.name async for call in response.tool_calls]
        steps = agent.conversation.history
        failed_steps = [
            (step.step_index, step.error)
            for step in steps
            if step.status == types.StepStatus.ERROR
        ]
        usage = agent.conversation.total_usage
```

## Options / Props

| Setting | `.eval()` default | Override behavior |
| --- | --- | --- |
| `capabilities.disabled_tools` | `[BuiltinTools.GENERATE_IMAGE]` | Omitted if you explicitly set `capabilities.enabled_tools`, or replaced by your `disabled_tools`. |
| `capabilities.enable_subagents` | `False` | Preserved if explicitly set on `capabilities`. |
| `capabilities.run_command_config` | `RunCommandConfig(enable_daemons=True)` | Merged with any explicit `RunCommandConfig` fields (such as `enable_sandbox=True` or `timeout_seconds`). |
| `policies` | `[policy.allow_all()]` | Preserved if you explicitly passed `policies=[...]`. |
| `retry_config` | `RetryConfig.benchmark()` | Preserved if you explicitly passed `retry_config=...`. Uses up to `4,294,967,295` API retries (`initial_sleep_duration_ms=1000`) for transient 429/503 errors while keeping default model output validation retries. |
| Text model `thinking_level` | `ThinkingLevel.HIGH` | Applied to every `ModelType.TEXT` target using `GeminiAPIEndpoint` or `VertexEndpoint`. Pass `thinking_level=ThinkingLevel.EXTRA_HIGH` (or another level) to customize. |

## Notes

- `.eval()` returns a modified copy and preserves fields you explicitly set.
- Because `.eval()` sets `policies=[policy.allow_all()]` and allows daemon commands, run evaluation harnesses inside isolated containers or VMs, and consider `RunCommandConfig(enable_sandbox=True)` together with a policy rule denying `BypassSandbox=True`.
- If a text `ModelTarget` already sets `GeminiModelOptions(thinking_level=...)`, or if you call `.eval()` on `LiteRTAgentConfig` or `LocalOpenAIAgentConfig`, it raises `ValueError` unless you pass `thinking_level=None` (for example `LiteRTAgentConfig(model_path=path).eval(thinking_level=None)`). On `LiteRTAgentConfig`, that preserves the auto-applied `.lightweight()` defaults (`BuiltinTools.minimal()`, `AgentBehavior.MINIMAL`, `CompactionConfig(token_threshold=40960)`) while adding `enable_daemons=True`, `policy.allow_all()`, and `RetryConfig.benchmark()`.
- Pair `.eval()` with `agent.conversation.history`, `response.stop_reason`, and `response.usage_metadata` to grade final outputs and intermediate actions. Each `types.Step` exposes `id`, `step_index`, `trajectory_id`, `parent_trajectory_id` (non-empty for subagent steps), `depth` (stays `0` for subagent steps on local configs), `type`, `source`, `target`, `status`, `content`, `thinking`, `tool_calls`, `error`, `is_complete_response`, `structured_output`, and `workflow_progress`.
- This is the SDK's own benchmark preset; it is distinct from OpenAI Evals (openai-evals-tuning skill) and prompt evaluation guides (anthropic-prompt-eval skill).
- Source: https://antigravity.google/docs/sdk/observability (retrieved 2026-12-07)

## Related

- [config-presets.md](./config-presets.md)
- [command-sandboxing.md](./command-sandboxing.md)
- [retry-config.md](./retry-config.md)
