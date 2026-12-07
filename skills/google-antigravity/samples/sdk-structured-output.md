---
source: https://antigravity.google/docs/sdk/structured-output
---

# SDK Structured Output

Enforce a Pydantic `response_schema` so the agent returns a validated JSON payload after calling tools.

## Signature / Usage

```python
import pydantic
from google.antigravity import Agent, LocalAgentConfig


class ActionItem(pydantic.BaseModel):
    """A single follow-up task extracted from meeting notes."""

    assignee: str
    task: str
    deadline: str


class MeetingSummary(pydantic.BaseModel):
    """Structured summary of a meeting."""

    summary: str
    action_items: list[ActionItem]


async def fetch_meeting_notes(meeting_id: str) -> str:
    """Returns raw unstructured notes for the requested meeting ID."""
    if meeting_id == "meeting-2026-05":
        return (
            "Reviewed release readiness. Alice will update integration tests "
            "by Monday. Bob will run final latency benchmarks tomorrow."
        )
    return "Meeting notes not found."


config = LocalAgentConfig(
    tools=[fetch_meeting_notes],
    response_schema=MeetingSummary,
)

async with Agent(config) as agent:
    response = await agent.chat(
        "Fetch notes for 'meeting-2026-05' and extract the summary and action items."
    )
    payload = await response.structured_output()
    if payload is not None:
        result = MeetingSummary.model_validate(payload)
        for item in result.action_items:
            print(f"{item.assignee}: {item.task} (due {item.deadline})")
```

## Notes

- `response_schema` also accepts a JSON Schema `dict` or a JSON string; raw schemas must define a top-level object.
- Setting `response_schema` registers the built-in `finish` tool automatically; do not add `policy.deny("finish")`.
- `structured_output()` returns decoded data (or `None` if no payload was produced), so validate with `Model.model_validate(payload)`.
- Source: https://antigravity.google/docs/sdk/structured-output (retrieved 2026-12-07)

## Related

- [Structured output reference](../references/sdk/structured-output.md)
- [Chat response](../references/sdk/chat-response.md)
