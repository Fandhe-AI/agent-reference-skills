---
source: https://github.com/modelcontextprotocol/python-sdk/blob/v2.4.1/examples/stories/mrtr/server.py
---

# Multi-round-trip tool with a confirmation (Python)

A tool that pauses with `InputRequiredResult` until the user confirms, and a client that answers through its callback, then drives the rounds by hand and shows that a tampered `request_state` is refused.

## Signature / Usage

### `server.py`

Adapted (not in the official docs): the repository-only `stories._hosting` helper is replaced with `MCPServer.run()`.

```python
"""Multi-round tool result (2026 era): a tool returns input_required and resumes from echoed state."""

from mcp.server.mcpserver import Context, MCPServer
from mcp.types import ElicitRequest, ElicitRequestedSchema, ElicitRequestFormParams, ElicitResult, InputRequiredResult

CONFIRM_SCHEMA: ElicitRequestedSchema = {
    "type": "object",
    "properties": {"confirm": {"type": "boolean", "description": "Proceed with the deployment?"}},
    "required": ["confirm"],
}


def build_server() -> MCPServer:
    # requestState is sealed by default under a process-local key, which suits this
    # single-process server; fleets share keys=[...] so any instance can verify.
    mcp = MCPServer("mrtr-example")

    @mcp.tool(description="Deploy to an environment, asking the user to confirm first.")
    async def deploy(env: str, ctx: Context) -> str | InputRequiredResult:
        responses = ctx.input_responses
        if responses is None or "confirm" not in responses:
            ask = ElicitRequest(
                params=ElicitRequestFormParams(message=f"Deploy to {env}?", requested_schema=CONFIRM_SCHEMA)
            )
            # The boundary seals this plaintext request_state on the way out and unseals the echo on retry.
            return InputRequiredResult(input_requests={"confirm": ask}, request_state="awaiting-confirm")
        assert ctx.request_state == "awaiting-confirm", ctx.request_state
        answer = responses["confirm"]
        if isinstance(answer, ElicitResult) and answer.action == "accept" and (answer.content or {}).get("confirm"):
            return f"deployed to {env}"
        return f"deployment to {env} cancelled"

    return mcp


if __name__ == "__main__":
    build_server().run()
```

### `client.py`

Adapted (not in the official docs): the repository-only `stories._harness` helper is replaced with an in-process `Client(build_server())`.

```python
"""Drive the deploy tool both ways: the Client auto-loop, and a manual session-level loop."""

import anyio
from server import build_server

import mcp.types as types
from mcp import MCPError
from mcp.client import Client, ClientRequestContext


async def on_elicit(context: ClientRequestContext, params: types.ElicitRequestParams) -> types.ElicitResult:
    # The same callback serves legacy push-style elicitation/create requests AND embedded
    # InputRequiredResult.input_requests entries — the driver dispatches both here.
    assert isinstance(params, types.ElicitRequestFormParams)
    assert "confirm" in params.requested_schema["properties"]
    return types.ElicitResult(action="accept", content={"confirm": True})


async def main() -> None:
    async with Client(build_server(), elicitation_callback=on_elicit) as client:
        # ── auto-loop: Client.call_tool dispatches input_requests to on_elicit and retries
        # internally; the caller just sees the final CallToolResult.
        deployed = await client.call_tool("deploy", {"env": "production"})
        assert isinstance(deployed.content[0], types.TextContent)
        assert deployed.content[0].text == "deployed to production", deployed

        # ── manual loop: drop to client.session for the raw InputRequiredResult so the
        # request_state can be persisted between rounds (e.g. across a process restart).
        first = await client.session.call_tool("deploy", {"env": "staging"}, allow_input_required=True)
        assert isinstance(first, types.InputRequiredResult)
        assert first.input_requests is not None and "confirm" in first.input_requests
        # The boundary sealed server.py's plaintext "awaiting-confirm"; the wire token is opaque.
        token = first.request_state
        assert token is not None and token != "awaiting-confirm", token

        responses: types.InputResponses = {"confirm": types.ElicitResult(action="decline")}

        # Tamper demo: flipping any one character fails verification, and every failure
        # maps to one frozen wire error; the real reason appears only in the server log.
        i = len(token) // 2
        tampered = token[:i] + ("A" if token[i] != "A" else "B") + token[i + 1 :]
        try:
            await client.session.call_tool(
                "deploy",
                {"env": "staging"},
                input_responses=responses,
                request_state=tampered,
                allow_input_required=True,
            )
        except MCPError as e:
            assert e.code == types.INVALID_PARAMS
            assert e.message == "Invalid or expired requestState"
            assert e.data == {"reason": "invalid_request_state"}
        else:
            raise AssertionError("expected MCPError for a tampered requestState")

        # The untampered token still completes the round; decline so this path diverges from the auto run.
        second = await client.session.call_tool(
            "deploy",
            {"env": "staging"},
            input_responses=responses,
            request_state=token,
            allow_input_required=True,
        )
        assert isinstance(second, types.CallToolResult)
        assert isinstance(second.content[0], types.TextContent)
        assert second.content[0].text == "deployment to staging cancelled", second


if __name__ == "__main__":
    anyio.run(main)
```

### Run it

The client connects in memory to the server object, in the same Python process, so this is also the shape of a test:

Adapted (not in the official docs): commands for this page.

```bash
uv add "mcp[cli]"
uv run python client.py

# To serve the same file to a host over stdio:
uv run python server.py
```

## Notes

- Adapted: the original server and client import `stories._hosting` and `stories._harness`, scaffolding that exists only in the SDK repository. The server now calls `MCPServer.run()`, which serves stdio by default, and the client passes the server object to `Client`, as in [Testing](../references/py-get-started/testing.md).
- `InputRequiredResult` needs a connection on protocol version `2026-07-28`. The in-process client negotiates it by default.
- `on_elicit` accepts without asking, because the example runs unattended. A real client shows the message to the user.
- The key that seals `request_state` is random per process. Share keys between instances when you run more than one.
- Source: https://github.com/modelcontextprotocol/python-sdk/blob/v2.4.1/examples/stories/mrtr/server.py (pinned to v2.4.1, retrieved 2026-12-23)
- Source: https://github.com/modelcontextprotocol/python-sdk/blob/v2.4.1/examples/stories/mrtr/client.py (pinned to v2.4.1, retrieved 2026-12-23)
- License: MIT.

## Related

- [Multi-round-trip requests](../references/py-handlers/multi-round-trip.md)
- [Elicitation](../references/py-handlers/elicitation.md)
- [Dependencies](../references/py-handlers/dependencies.md)
