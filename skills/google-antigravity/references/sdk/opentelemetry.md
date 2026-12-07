---
source: https://antigravity.google/docs/sdk/observability
---

# OpenTelemetry tracing

Install the optional `otel` extra to instrument agent sessions with OpenTelemetry spans via `otel.get_otel_hooks(agent_name="Antigravity")` from `google.antigravity.utils.otel`.

## Signature / Usage

```bash
pip install "google-antigravity[otel]"
```

```python
import asyncio
from opentelemetry import trace
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import (
    ConsoleSpanExporter,
    SimpleSpanProcessor,
)
from google.antigravity import Agent, LocalAgentConfig
from google.antigravity.utils import otel


def lookup_release(service: str) -> str:
    """Returns the currently deployed version of a service."""
    return f"{service}@2.4.1"


async def main() -> None:
    provider = TracerProvider()
    provider.add_span_processor(SimpleSpanProcessor(ConsoleSpanExporter()))
    trace.set_tracer_provider(provider)

    config = LocalAgentConfig(
        tools=[lookup_release],
        hooks=otel.get_otel_hooks(agent_name="ReleaseBot"),
    )

    async with Agent(config) as agent:
        response = await agent.chat("What version of billing-api is deployed?")
        print(await response.text())

    provider.shutdown()


if __name__ == "__main__":
    asyncio.run(main())
```

## Options / Props

All spans are emitted under the tracer name `"google-antigravity-sdk"`.

| Span name | Parent | Attributes and status |
| --- | --- | --- |
| `antigravity.session` | Root | Covers the full `async with Agent(config)` session lifecycle. |
| `invoke_agent <agent_name>` | `antigravity.session` | One per turn. Sets `gen_ai.operation.name="invoke_agent"` and `gen_ai.agent.name`. |
| `invoke_agent <subagent_name>` | `invoke_agent <agent_name>` | Created when `invoke_subagent` starts (resolving the name from `TypeName`, `Role`, or `"subagent"`) so child subagent steps parent under it. Sets `gen_ai.operation.name="invoke_agent"`, `gen_ai.agent.name`, and `antigravity.subagent.trajectory_id`. |
| `antigravity.step.<step_index>` | Turn or subagent span | Sets `antigravity.step.index`, `antigravity.step.trajectory_id`, `antigravity.step.type`, and `antigravity.step.status`; sets `StatusCode.ERROR` on `StepStatus.ERROR`. |
| `execute_tool <tool_name>` | Active step span | Sets `gen_ai.operation.name="execute_tool"` and `gen_ai.tool.name`. Records exceptions and sets `StatusCode.ERROR` on tool failures. |

## Notes

- The extra installs `opentelemetry-api` and `opentelemetry-sdk`. Create a fresh `get_otel_hooks()` list per `Agent` instance.
- Because `OTelPreToolCallHook` runs as a `PreToolCallDecideHook`, `execute_tool` span durations include any interactive user confirmation wait time.
- In `v0.1.24`, the parent `invoke_agent <subagent_name>` span is not automatically closed when the subagent completes, and on local agent configs hook and tool dispatch run in separate async tasks so custom spans started inside a tool function do not inherit the `execute_tool` span context.
- For production services, swap `SimpleSpanProcessor(ConsoleSpanExporter())` for `BatchSpanProcessor` with an OTLP exporter.
- Sample: `observability_otel.py` in the SDK repository.
- Source: https://antigravity.google/docs/sdk/observability (retrieved 2026-12-07)

## Related

- [token-usage.md](./token-usage.md)
- [logging-debug.md](./logging-debug.md)
- [reference-tools-beta-utils.md](./reference-tools-beta-utils.md)
