---
source: https://antigravity.google/docs/sdk/structured-output
---

# Structured output (response_schema)

Configure `response_schema` on `LocalAgentConfig` (or any `AgentConfig` subclass) to get a validated, machine-readable JSON payload instead of free-form prose. The agent can still reason and call tools before returning the structured result.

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

### JSON Schema string

```python
schema_json = json.dumps({
    "type": "object",
    "properties": {
        "service": {"type": "string"},
        "healthy": {"type": "boolean"},
        "issues": {"type": "array", "items": {"type": "string"}},
    },
    "required": ["service", "healthy", "issues"],
})

config = LocalAgentConfig(response_schema=schema_json)
```

### Retrieve and validate

```python
payload = await response.structured_output()
if payload is None:
    # Fall back to text and inspect stop_reason if the turn ended without one
    print(f"No structured payload (stop_reason={response.stop_reason.value})")
    print(await response.text())
else:
    typed = MeetingSummary.model_validate(payload)
    # Also accessible synchronously on the conversation until the next turn:
    assert agent.conversation.get_last_structured_output() == payload
```

### Tune validation retries

```python
config = LocalAgentConfig(
    response_schema=MeetingSummary,
    retry_config=RetryConfig(
        model_output_retry=ModelOutputRetryConfig(
            max_retries=2,  # Reduce from the default of 4 retries
        ),
    ),
)
```

### Extract typed data from files

```python
async with Agent(config) as agent:
    invoice_pdf = from_file("invoices/inv-2048.pdf")
    receipt_photo = Image.from_file("invoices/receipt-2048.png")
    notes = Document.from_file("invoices/po-notes.txt")

    response = await agent.chat([
        "Extract the invoice fields and verify line items against the receipt and notes:",
        invoice_pdf,
        receipt_photo,
        notes,
    ])

    payload = await response.structured_output()
    if payload is not None:
        record = InvoiceRecord.model_validate(payload)
        print(f"{record.vendor}: {record.total} {record.currency}")
```

## Options / Props

| Format | Validation at config time | How it is serialized |
| --- | --- | --- |
| `pydantic.BaseModel` subclass | Checks `issubclass(schema, pydantic.BaseModel)` | Calls `schema.model_json_schema()` and serializes to JSON. |
| `dict[str, Any]` | Accepts a JSON Schema mapping | Serializes the dictionary with `json.dumps(...)`. |
| `str` | Parses with `json.loads(...)` and raises `ValueError` on invalid JSON | Sends the validated JSON Schema string as provided. |

## Notes

- Any other type (including an instantiated `BaseModel` object rather than the class) raises `ValueError`. Raw `dict` and `str` schemas must define a top-level JSON object (`"type": "object"`), enforced by the backend when declaring the `finish` tool; wrap top-level lists or scalars inside a named object property.
- The SDK serializes the schema into `CapabilitiesConfig.finish_tool_schema_json` and binds it to the built-in `finish` tool (`BuiltinTools.FINISH`); the model submits conforming JSON through a `types.StepType.FINISH` step. Configuring `response_schema` registers and requires `finish` regardless of `enabled_tools` or `disabled_tools`, but declarative policies still apply to `"finish"`: do not add `policy.deny("finish")`, and include `policy.allow(BuiltinTools.FINISH.value)` with a `policy.deny_all()` allowlist.
- `await response.structured_output() -> Any | None` drains the stream, re-raises stream or cancellation errors, and returns the parsed JSON (typically a `dict`), or `None` if no payload was produced (for example a budget limit stopped the turn). `agent.conversation.get_last_structured_output()` is the synchronous accessor for the most recent root `FINISH` step; each new `send()` or `chat()` resets it. Both return decoded data, so call `Model.model_validate(payload)` for typed models.
- On malformed output or validation failure the runtime prompts the model to correct itself up to 4 retries by default; after exhausting `max_retries`, `structured_output()` returns `None`. `max_retries` is an integer `>= 0` (or `None` for the backend default); `0` fails fast.
- Works with streaming cursors (draining `response.thoughts` sequentially completes the turn first; `response.text()` may be empty when the model submits directly through `finish`) and multimodal `Content` inputs.
- Sample: `structured_output.py` in the SDK repository.
- Source: https://antigravity.google/docs/sdk/structured-output (retrieved 2026-12-07)

## Related

- [chat-response.md](./chat-response.md)
- [retry-config.md](./retry-config.md)
- [builtin-tools.md](./builtin-tools.md)
