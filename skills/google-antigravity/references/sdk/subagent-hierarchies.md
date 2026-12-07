---
source: https://antigravity.google/docs/sdk/subagents
---

# Multi-level subagent hierarchies, policies, and multi-agent patterns

Build multi-tier delegation trees with bounded recursion depth, and understand policy inheritance, trajectory inspection, and when to use subagents versus workflows or peer agents.

## Signature / Usage

```python
# Leaf tier (cannot invoke further subagents)
fact_checker = types.SubagentConfig(
    name="fact_checker",
    description="Reads specific files to verify claims and line references.",
    capabilities=types.SubagentCapabilities(
        enabled_tools=[BuiltinTools.VIEW_FILE],
    ),
)

# Middle tier (can delegate only to fact_checker)
lead_researcher = types.SubagentConfig(
    name="lead_researcher",
    description="Investigates modules and delegates verification to fact_checker.",
    capabilities=types.SubagentCapabilities(
        enabled_tools=[
            BuiltinTools.VIEW_FILE,
            BuiltinTools.INVOKE_SUBAGENT,
        ],
        allowed_subagents=["fact_checker"],
    ),
)

# Root tier (can delegate only to lead_researcher; depth ceiling >= 2)
config = LocalAgentConfig(
    workspaces=["./project"],
    # Register every subagent in the tree, including leaf subagents
    subagents=[lead_researcher, fact_checker],
    capabilities=CapabilitiesConfig(
        max_subagent_depth=3,
        allowed_subagents=["lead_researcher"],
    ),
)
```

### Inspect subagent steps and usage

```python
    # Inspect steps emitted inside child subagent trajectories
    for step in agent.conversation.history:
        if step.parent_trajectory_id and step.tool_calls:
            names = [tc.name for tc in step.tool_calls]
            print(
                f"traj={step.trajectory_id} "
                f"parent={step.parent_trajectory_id} tools={names}"
            )

    # Compare token usage per trajectory
    for traj_id, usage in agent.conversation.trajectory_usages.items():
        print(f"{traj_id}: {usage.total_token_count} total tokens")
```

## Options / Props

### Multi-agent patterns

| Pattern | How control flows | Best fit |
| --- | --- | --- |
| Declarative subagents (`subagents=[...]`, `invoke_subagent`) | The parent model decides at runtime when and which specialist to call. | Open-ended tasks where decomposition depends on what the agent discovers. |
| Dynamic workflows (`beta.workflows`) | Python code controls phases, `parallel()` fan-out, `pipeline()` stages, `call_tool()`, and multi-turn `WorkflowAgent` loops (including `type_name="<subagent>"`). | Repeatable audits, fan-out/fan-in pipelines, and deterministic multi-step orchestration with schema-typed intermediate outputs. |
| Peer `Agent` instances (`asyncio.gather` or reactive loops) | Your host application creates multiple top-level `Agent` instances and routes messages between them. | Multi-persona debates, separate endpoints or safety policies per agent, and long-running peer coordination (see `round_based_chat.py` and `async_chat.py`). |

## Notes

- By default `CapabilitiesConfig.max_subagent_depth` is `None`, which enforces a single delegation level (depth `1`). To build multi-tier trees combine: `CapabilitiesConfig(max_subagent_depth=N, allowed_subagents=[...])` on the root (`N >= 1`); `SubagentCapabilities(enabled_tools=[..., BuiltinTools.INVOKE_SUBAGENT], allowed_subagents=[...])` on each intermediate subagent; and top-level registration of every subagent at every tier in `LocalAgentConfig(subagents=[...])`.
- Every name in `CapabilitiesConfig.allowed_subagents` or any `SubagentCapabilities.allowed_subagents` must match a declared `SubagentConfig.name`, or config validation raises `ValueError` (the built-in `"self"` subagent remains callable whenever `INVOKE_SUBAGENT` is enabled; `[]` behaves like `None` rather than disabling delegation). Configuring `max_subagent_depth` or `allowed_subagents` when subagents are disabled also raises `ValueError`.
- Subagents do not define separate `policies` or `hooks`: policies and tool lifecycle hooks (`@hooks.pre_tool_call_decide`, `@hooks.post_tool_call`, `@hooks.on_tool_error`) on the root config enforce both the `invoke_subagent` call and every built-in, custom, or (for `"self"`) inherited MCP tool call inside child trajectories. `BudgetConfig` caps and OpenTelemetry spans also cover child trajectories.
- `step.depth` is `0` for the root (`>= 1` for children on backends that report depth); on local agent configs it remains `0` for all steps, so check `bool(step.parent_trajectory_id)`. `agent.conversation.trajectory_usages` returns per-trajectory `UsageMetadata`.
- Samples: `subagents.py`, `round_based_chat.py`, `async_chat.py` in the SDK repository.
- Source: https://antigravity.google/docs/sdk/subagents (retrieved 2026-12-07)

## Related

- [static-subagents.md](./static-subagents.md)
- [workflows-authoring.md](https://antigravity.google/docs/sdk/workflows)
- [token-usage.md](./token-usage.md)
