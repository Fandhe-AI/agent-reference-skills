---
source: https://antigravity.google/docs/sdk/sessions
---

# Persisting and resuming sessions

Preserve conversation trajectories across process restarts with `save_dir`, `conversation_id`, and `session_continuation_mode`.

## Signature / Usage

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

### Custom conversation IDs

```python
config = LocalAgentConfig(
    save_dir="./agent_sessions",
    conversation_id="customer-42-session-2026-11-18-0001",
    session_continuation_mode=types.SessionContinuationMode.CREATE_OR_RESUME,
)
```

## Options / Props

| Mode | Value | Behavior |
| --- | --- | --- |
| `SessionContinuationMode.RESUME` | `"resume"` | Resumes an existing session in `save_dir` and fails if no matching session exists (including when `save_dir` is `None`, which starts from a fresh temporary directory and raises `RuntimeError`). Requires `conversation_id` (omitting it raises `ValueError`). |
| `SessionContinuationMode.CREATE_OR_RESUME` | `"create_or_resume"` | Resumes the session if `conversation_id` already exists in `save_dir`, or creates a new session if it does not. |
| `SessionContinuationMode.CREATE_ONLY` | `"create_only"` | Creates a brand-new session and fails if a session with the same `conversation_id` already exists. |

## Notes

- When `save_dir` is `None`, the SDK creates a per-session temporary directory (`antigravity_*`) in the OS temp directory (not deleted automatically on exit).
- Custom `conversation_id` values are validated at config construction: at least 32 characters (`len(conversation_id) >= 32`) and only ASCII letters, digits, and hyphens (`^[a-zA-Z0-9-]+$`); underscores and spaces raise `ValueError`.
- When `session_continuation_mode` is omitted (`None`), supplying `save_dir` and an existing `conversation_id` restores the saved session if present and creates it otherwise.
- Sample: `persistence.py` in the SDK repository.
- Source: https://antigravity.google/docs/sdk/sessions (retrieved 2026-12-07)

## Related

- [conversation.md](./conversation.md)
- [app-data-dir.md](./app-data-dir.md)
- [budgets.md](./budgets.md)
