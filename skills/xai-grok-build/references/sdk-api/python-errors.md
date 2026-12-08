---
source: https://docs.grok.com/build/agents-window/sdk/python
---

# Python SDK: Errors, Troubleshooting and Known Limitations

All SDK errors extend `CursorAgentError`. Use `is_retryable` and `retry_after` to drive retry logic.

## Signature / Usage

```python
class CursorAgentError(Exception):
    message: str
    code: str | None
    status: int | None
    status_code: int | None
    details: list[Mapping[str, Any]]
    is_retryable: bool
    cause: BaseException | None
    proto_error_code: str | None
    request_id: str | None
    headers: Mapping[str, str]
    retry_after: str | None
```

### Retrying with backoff

```python
import time

from cursor_sdk import Agent, AgentOptions, CursorAgentError, LocalAgentOptions, RateLimitError

for attempt in range(3):
    try:
        result = Agent.prompt(
            "Audit the auth middleware for missing input validation",
            AgentOptions(model="composer-2.5", local=LocalAgentOptions(cwd=".")),
        )
        break
    except RateLimitError as err:
        time.sleep(float(err.retry_after) if err.retry_after else 2**attempt)
    except CursorAgentError as err:
        if not err.is_retryable:
            raise
        time.sleep(2**attempt)
```

### IntegrationNotConnectedError

```python
class IntegrationNotConnectedError(ConfigurationError):
    provider: str   # e.g. "github", "gitlab", "azure-devops"
    help_url: str   # dashboard link to reconnect
```

### AgentBusyError

```python
from cursor_sdk import Agent, AgentBusyError

agent = Agent.resume("bc-00000000-0000-0000-0000-000000000001")

try:
    agent.send("Also add tests for the auth middleware.")
except AgentBusyError:
    runs = Agent.list_runs(agent.agent_id, {"runtime": "cloud", "limit": 1})
    active = runs.items[0] if runs.items else None
    if active is not None and active.status == "running":
        active.cancel()
    agent.send("Also add tests for the auth middleware.")
```

### UnsupportedRunOperationError

```python
class UnsupportedRunOperationError(ConfigurationError):
    operation: str
```

### Troubleshooting

```bash
CURSOR_SDK_LOG=debug python my_script.py
```

```bash
cursor-sdk-bridge --help
```

## Options / Props

| Error | When |
| :--- | :--- |
| `AuthenticationError` | Invalid API key or not logged in. |
| `PermissionDeniedError` | Authenticated caller does not have permission for the requested operation. |
| `RateLimitError` | Too many requests or usage limits exceeded. |
| `ConfigurationError` | Invalid model, missing required configuration, or bad request parameters. |
| `AgentBusyError` | Sending a follow-up while the agent already has a run in `CREATING` or `RUNNING` state (HTTP `409`, code `agent_busy`). |
| `BadRequestError` | Request is malformed. |
| `IntegrationNotConnectedError` | Creating a cloud agent for a repo whose SCM provider is not connected. |
| `NetworkError` | Service unavailable or network failure. |
| `APITimeoutError` | Request timed out. |
| `InternalServerError` | Grok Build service returned a server error. |
| `NotFoundError` | Requested resource was not found. |
| `AgentNotFoundError` | Agent does not exist or isn't visible under the current working directory. |
| `UnsupportedRunOperationError` | Run operation is not supported for the current run state. |

## Notes

- The concrete errors subclass `CursorSDKError`, itself a `CursorAgentError`, so either works as a catch-all. `retry_after` is an HTTP-style string (seconds, or an HTTP date) supplied by the server when set. Every `CursorAgentError` includes `request_id` when the server returned one; log it.
- `IntegrationNotConnectedError`: use `help_url` to point the user at the reconnect flow; new providers may be added without an SDK release.
- Cloud agents allow only one active run at a time. `AgentBusyError.is_retryable` is `False`; retrying immediately keeps failing until the active run is terminal or cancelled. Other `409` responses such as `agent_archived` raise `ConfigurationError`. Local agents do not raise `AgentBusyError`; pass `local={"force": True}` on `send()` to expire a stuck local run.
- `run.supports(operation)` and `run.unsupported_reason(operation)` report SDK-level capability for an operation name (`"stream"`, `"wait"`, `"cancel"`, `"conversation"`) and do not check run state; read `run.status` to guard state-sensitive calls. The most common `UnsupportedRunOperationError` is `run.cancel()` on a terminal run.
- Set `CURSOR_SDK_LOG=debug` (or `info`) to attach a stderr handler to the SDK's own `cursor_sdk` logger; it does not interfere with the host application's logging. The bundled bridge binary is installed as `cursor-sdk-bridge` on PATH alongside the package.
- Known limitations: tool-call payload schemas are intentionally not strongly typed; inline MCP servers are not persisted across `Agent.resume()`; custom tools (`local.custom_tools`) and toolset restrictions (`tools`, `disallowed_tools`) are local agents only and the restrictions don't persist; artifact download is not implemented for local agents; `local.setting_sources` (and the file-based MCP and subagent paths it gates) does not apply to cloud agents; hooks are file-based only (`.cursor/hooks.json`), no programmatic callbacks.
- Source: https://docs.grok.com/build/agents-window/sdk/python (retrieved 2026-12-07)

## Related

- [Python SDK](./python-sdk.md)
- [Python SDK: runs](./python-runs.md)
- [TypeScript SDK: errors](./typescript-errors.md)
