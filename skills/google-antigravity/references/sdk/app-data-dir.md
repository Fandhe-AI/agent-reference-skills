---
source: https://antigravity.google/docs/sdk/sessions
---

# Isolating application data (app_data_dir)

While `save_dir` stores serialized session trajectories, `app_data_dir` controls where the local runtime writes per-conversation `brain/<conversation_id>/` artifacts (such as `/plan` documents and reports), scratch files, and generated or uploaded media.

## Signature / Usage

```python
import pathlib
import tempfile
from google.antigravity import (
    Agent,
    AgentBehavior,
    CapabilitiesConfig,
    LocalAgentConfig,
)

app_data = pathlib.Path(tempfile.mkdtemp(prefix="agent_appdata_")).resolve()

config = LocalAgentConfig(
    app_data_dir=str(app_data),
    capabilities=CapabilitiesConfig(
        agent_behavior=AgentBehavior.INTERACTIVE,
    ),
)

async with Agent(config) as agent:
    response = await agent.chat(
        "Create an artifact named 'audit_summary.md' outlining key checks."
    )
    print(await response.text())

    artifact = app_data / "brain" / str(agent.conversation_id) / "audit_summary.md"
    if artifact.exists():
        print(f"Artifact stored at: {artifact}")
```

## Notes

- Default: `~/.gemini/antigravity` (resolved automatically when `app_data_dir` is `None`).
- `app_data_dir` must be an absolute path (`os.path.isabs(app_data_dir)`). Relative paths and unexpanded `~` strings (such as `"~/my-agent-data"`) raise `ValueError`; expand with `pathlib.Path(...).expanduser().resolve()` first.
- Override to isolate artifacts per tenant, test run, or sandboxed job. Set `AgentBehavior.INTERACTIVE` so the agent receives the built-in `brain/<conversation_id>/` artifact directory instructions.
- Sample: `app_data_dir_override.py` in the SDK repository.
- Source: https://antigravity.google/docs/sdk/sessions (retrieved 2026-12-07)

## Related

- [session-persistence.md](https://antigravity.google/docs/sdk/sessions)
- [agent-behavior.md](./agent-behavior.md)
- [local-agent-config-fields.md](https://antigravity.google/docs/sdk/models)
