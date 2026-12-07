---
source: https://antigravity.google/docs/sdk/policies
---

# Automated safety assessment (policy.auto)

`policy.auto()` returns an `AutoPolicy` that runs pre-tool safety assessment on execution and network tools (`run_command` and `read_url_content`), keeping built-in workspace path containment active.

## Signature / Usage

```python
def auto(
    *,
    name: str = "auto",
    handler: AskUserHandler | None = None,
    model: str | None = None,
) -> AutoPolicy: ...
```

```python
workspaces = ["/abs/path/to/project"]

config = LocalAgentConfig(
    workspaces=workspaces,
    policies=[
        policy.auto(handler=interactive.ask_user_handler),
    ],
    hooks=[interactive.AskQuestionHook()],
    capabilities=types.CapabilitiesConfig(
        agent_behavior=types.AgentBehavior.INTERACTIVE,
        enabled_tools=[
            *types.BuiltinTools.default(),
            types.BuiltinTools.ASK_QUESTION,
        ],
    ),
)
```

## Options / Props

| Parameter | Description |
| --- | --- |
| `name` | Rule name (default `"auto"`). |
| `handler` | Headless (`None`): flagged tool calls are automatically denied (`Decision.DENY`); when launched through `run_interactive_loop()`, a handler-less `policy.auto()` is upgraded to prompt with `interactive.ask_user_handler`. With a handler: flagged calls invoke `handler(tc, reason)` (`Decision.ASK_USER`) with the pending `types.ToolCall` and a `reason: str`. Handlers can be sync or async and accept `(tc)` or `(tc, reason="")`. |
| `model` | Optionally override the Gemini model identifier used for safety assessment. Leave `None` to use the runtime default. |

## Notes

- Include at most one `policy.auto()` rule per configuration; multiple `AutoPolicy` rules raise `ValueError`.
- Used alone (`policies=[policy.auto(...)]`), native workspace path containment stays active and unassessed tools are allowed. If combined with other explicit rules (including `policy.workspace_only(workspaces)`), also include a wildcard fallback such as `policy.allow_all()` or explicit `allow()` rules so unassessed tools do not fail closed.
- Samples: `auto_policy_cli.py` in the SDK repository.
- Source: https://antigravity.google/docs/sdk/policies (retrieved 2026-12-07)

## Related

- [policy-presets.md](./policy-presets.md)
- [interactive-approval.md](./interactive-approval.md)
- [policy-precedence.md](./policy-precedence.md)
