---
source: https://antigravity.google/docs/sdk/sessions
---

# SDK Session Persistence and Budgets

Save a conversation to disk, resume it in a later process, and cap spend with `BudgetConfig`.

## Signature / Usage

Persist and resume with `save_dir` and `conversation_id`:

```python
from google.antigravity import Agent, LocalAgentConfig, types

save_dir = "./agent_sessions"

# Session 1: Create a persisted conversation and record its ID
async with Agent(LocalAgentConfig(save_dir=save_dir)) as agent:
    response = await agent.chat(
        "We are migrating the billing service from REST to gRPC."
    )
    print(await response.text())
    saved_id = agent.conversation_id
    print(f"Saved conversation ID: {saved_id}")

# Session 2: Resume the saved trajectory in a later process
resume_config = LocalAgentConfig(
    save_dir=save_dir,
    conversation_id=saved_id,
    session_continuation_mode=types.SessionContinuationMode.RESUME,
)

async with Agent(resume_config) as agent:
    response = await agent.chat("Which service and protocol are we migrating?")
    print(await response.text())
```

Budgets with a forward-looking scope on resume:

```python
from google.antigravity import Agent, LocalAgentConfig, types

save_dir = "./agent_sessions"

# Initial session with a tight lifetime budget
initial_config = LocalAgentConfig(
    save_dir=save_dir,
    budget_config=types.BudgetConfig(
        max_model_calls=5,
        max_tool_calls=10,
        max_total_tokens=25_000,
    ),
)

async with Agent(initial_config) as agent:
    res = await agent.chat("Analyze failing unit tests in tests/.")
    print(await res.text())
    print(f"Stop reason: {res.stop_reason.value}")
    conv_id = agent.conversation_id

# Resume later with a fresh forward-looking budget for follow-up work
resumed_config = LocalAgentConfig(
    save_dir=save_dir,
    conversation_id=conv_id,
    session_continuation_mode=types.SessionContinuationMode.RESUME,
    budget_config=types.BudgetConfig(
        max_model_calls=3,
        max_output_tokens=4_000,
        scope=types.BudgetScope.FORWARD_LOOKING,
    ),
)

async with Agent(resumed_config) as agent:
    follow_up = await agent.chat("Propose the smallest fix for the top failure.")
    try:
        text = await follow_up.text()
        if follow_up.stop_reason != types.StopReason.UNSPECIFIED:
            print(f"Budget stop: {follow_up.stop_reason.value}")
        else:
            print(text)
    except types.AntigravityExecutionError as err:
        print(f"Stopped ({follow_up.stop_reason.value}): {err}")
```

## Notes

- Custom `conversation_id` values must be at least 32 characters of ASCII letters, digits, and hyphens.
- `SessionContinuationMode.RESUME` requires `conversation_id` and fails if no matching session exists in `save_dir`.
- Budget exhaustion halts the turn cleanly (check `response.stop_reason`); `QUOTA_EXHAUSTED` raises `AntigravityExecutionError` when the response is drained.
- Default `BudgetScope.LIFETIME` counts all prior sessions restored from `save_dir`; `FORWARD_LOOKING` counts only new spend.
- Source: https://antigravity.google/docs/sdk/sessions (retrieved 2026-12-07)

## Related

- [Session persistence](../references/sdk/session-persistence.md)
- [Budgets](../references/sdk/budgets.md)
- [Conversation](../references/sdk/conversation.md)
