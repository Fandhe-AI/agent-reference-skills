---
source: https://antigravity.google/docs/sdk/observability
---

# Error handling and exception hierarchy

SDK exceptions and the recommended catch order for production applications.

## Signature / Usage

```python
import asyncio
import pydantic
from google.antigravity import (
    Agent,
    LocalAgentConfig,
    ToolExecutionError,
    hooks,
    types,
)


@hooks.on_tool_error
def recover_tool_error(err: Exception) -> str | None:
    if isinstance(err, ToolExecutionError):
        print(
            f"Tool failed: name={err.tool_name} server={err.server_name} "
            f"call_id={err.call_id} step_id={err.step_id}: {err}"
        )
        # Return a non-empty string to replace the raw error sent to the model
        return f"Tool '{err.tool_name}' failed ({err}). Try an alternative approach."
    return None


async def run_safely(prompt: str) -> str | None:
    response: types.ChatResponse | None = None
    try:
        config = LocalAgentConfig(hooks=[recover_tool_error])
        async with asyncio.timeout(120), Agent(config) as agent:
            response = await agent.chat(prompt)
            return await response.text()
    except types.AntigravityCancelledError as err:
        print(f"Turn cancelled by caller: {err}")
    except (TimeoutError, asyncio.CancelledError):
        print("Session timed out or parent task was cancelled; runtime cleaned up.")
    except (types.AntigravityValidationError, pydantic.ValidationError, ValueError) as err:
        print(f"Invalid configuration or input: {err}")
    except types.AntigravityConnectionError as err:
        print(f"Backend connection error: {err}")
    except types.AntigravityExecutionError as err:
        if (
            response is not None
            and response.stop_reason == types.StopReason.QUOTA_EXHAUSTED
        ):
            print("Halted: model API quota exhausted.")
        else:
            print(f"Agent execution failed: {err}")
    except ToolExecutionError as err:
        print(f"Workflow or tool failure ({err.tool_name}): {err}")
    except RuntimeError as err:
        print(f"Runtime startup or handshake failure: {err}")
    return None
```

## Options / Props

| Exception | Import | Base class | Extra attributes | When raised |
| --- | --- | --- | --- | --- |
| `AntigravityConnectionError` | `google.antigravity.types` | `Exception` | None | Unexpected WebSocket transport closure/reader failure, or non-retryable HTTP `400`, `401`, or `403` system error steps (including on `LocalOpenAIAgentConfig`). |
| `AntigravityExecutionError` | `google.antigravity.types` | `Exception` | None | Terminal agent loop error (including `StopReason.QUOTA_EXHAUSTED`, other terminal HTTP errors such as `404` or exhausted `429`/`5xx` retries, or `@hooks.pre_turn` denial) or non-zero local runtime exit code. |
| `AntigravityCancelledError` | `google.antigravity.types` | `asyncio.CancelledError` | None | Active turn aborted programmatically using `await response.cancel()` or `await agent.conversation.cancel()`. |
| `AntigravityValidationError` | `google.antigravity.types` | `Exception` | `message: str`, `errors: list[dict[str, Any]]` | Session-startup validation failures (such as missing `GEMINI_API_KEY` or Vertex credentials, a `ModelTarget` in `models` without `endpoint`, a missing `base_url` on `LocalOpenAIAgentConfig`, or a nonexistent `LiteRTAgentConfig.model_path`). |
| `ToolExecutionError` | `google.antigravity` (and `types`) | `RuntimeError` | `tool_name: str`, `server_name: str \| None`, `call_id: str \| None`, `step_id: str \| None` | Delivered to `@hooks.on_tool_error` on tool failures, and raised by `await agent.beta.run_workflow(...)` when `run_workflow` is not invoked or ends with `StepStatus.ERROR`. |
| `RuntimeError` | built-in | `Exception` | Standard | Missing `localharness` binary or `litert-lm` dependency, local subprocess/WebSocket startup or handshake failure (such as missing `LocalOpenAIAgentConfig.model`), or accessing `agent.conversation` before session start. |
| `WorkflowError` | `google.antigravity.beta.workflows` | `Exception` | None | Workflow syntax/AST validation failures (arguments on `@workflows.define`, top-level `return`, any `yield`, or `print()`). |
| `ToolError` | `google.antigravity.beta.workflows` | `WorkflowError` | `tool: str`, `message: str` | Raised inside a running workflow script when `await workflows.call_tool(...)` fails or targets an unsupported or disabled tool. |
| `pydantic.ValidationError` / `ValueError` | `pydantic` / built-in | `ValueError` | Standard | Invalid config arguments, empty `chat()` prompt, missing safety policy, or mutually exclusive fields. |

## Notes

- The timeout example uses `asyncio.timeout()`, which was added in Python 3.11; the SDK itself supports Python 3.10+, so on Python 3.10 use `asyncio.wait_for()` around the awaited call instead.
- Because `AntigravityCancelledError` inherits from `asyncio.CancelledError`, always catch `types.AntigravityCancelledError` before `asyncio.CancelledError`.
- Normal tool failures inside `agent.chat()` do not abort the turn: the runtime captures them, invokes `@hooks.on_tool_error` hooks as a `ToolExecutionError` (original Python exception subclasses like `ValueError` are not preserved across the runtime boundary), and feeds the message back to the model so it can self-correct.
- When a session exits due to `asyncio.timeout()`, `asyncio.CancelledError`, or a startup exception, `Agent.__aexit__` terminates and reaps the local runtime subprocess and closes stdio pipes and WebSocket transports deterministically.
- Sample: `error_handler.py` in the SDK repository.
- Source: https://antigravity.google/docs/sdk/observability (retrieved 2026-12-07)

## Related

- [troubleshooting.md](./troubleshooting.md)
- [cancellation.md](./cancellation.md)
- [hook-patterns.md](./hook-patterns.md)
