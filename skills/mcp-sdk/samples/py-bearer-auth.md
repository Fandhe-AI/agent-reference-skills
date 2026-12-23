---
source: https://github.com/modelcontextprotocol/python-sdk/blob/v2.4.1/examples/stories/bearer_auth/server.py
---

# Bearer-protected HTTP server and client (Python)

A resource server that verifies bearer tokens and returns the authenticated caller from a tool, and a client that sends a fixed token with every request.

## Signature / Usage

### `server.py`

Adapted (not in the official docs): the repository-only `stories._hosting` helper is replaced with `uvicorn.run`, and DNS rebinding protection stays on.

```python
"""Resource-server-only bearer auth: ``TokenVerifier``/``AuthSettings`` → 401/PRM/principal. Exports ``build_app()``."""

import time

import uvicorn
from pydantic import AnyHttpUrl
from starlette.applications import Starlette

from mcp.server.auth.middleware.auth_context import get_access_token
from mcp.server.auth.provider import AccessToken, TokenVerifier
from mcp.server.auth.settings import AuthSettings
from mcp.server.mcpserver import MCPServer

ISSUER = "https://auth.example.com"
RESOURCE_URL = "http://127.0.0.1:8000/mcp"
REQUIRED_SCOPE = "mcp:read"
DEMO_TOKEN = "demo-token"


class StaticTokenVerifier(TokenVerifier):
    """Accepts one hard-coded token. Replace with JWT verification or RFC 7662 introspection."""

    async def verify_token(self, token: str) -> AccessToken | None:
        if token != DEMO_TOKEN:
            return None
        return AccessToken(
            token=token,
            client_id="demo-client",
            scopes=[REQUIRED_SCOPE],
            expires_at=int(time.time()) + 3600,
            resource=RESOURCE_URL,
            subject="demo-user",
        )


def build_app() -> Starlette:
    mcp = MCPServer(
        "bearer-auth-example",
        token_verifier=StaticTokenVerifier(),
        auth=AuthSettings(
            issuer_url=AnyHttpUrl(ISSUER),
            resource_server_url=AnyHttpUrl(RESOURCE_URL),
            required_scopes=[REQUIRED_SCOPE],
            validate_token_resource=True,
        ),
    )

    @mcp.tool(description="Return the authenticated principal.")
    def whoami() -> dict[str, str | list[str]]:
        token = get_access_token()
        assert token is not None  # the bearer gate guarantees this on the HTTP path
        return {"subject": token.subject or "", "client_id": token.client_id, "scopes": token.scopes}

    return mcp.streamable_http_app()


if __name__ == "__main__":
    uvicorn.run(build_app(), host="127.0.0.1", port=8000)
```

### `client.py`

Adapted (not in the official docs): the repository-only `stories._harness` helper is replaced with `Client(url, auth=...)`.

```python
"""Call the bearer-gated server with a fixed token; assert ``whoami``."""

from collections.abc import Generator

import anyio
import httpx2
from server import DEMO_TOKEN, REQUIRED_SCOPE, RESOURCE_URL

from mcp.client import Client


class StaticBearerAuth(httpx2.Auth):
    """``httpx2.Auth`` that attaches a fixed ``Authorization: Bearer <token>`` to every request."""

    def __init__(self, token: str) -> None:
        self.token = token

    def auth_flow(self, request: httpx2.Request) -> Generator[httpx2.Request, httpx2.Response, None]:
        request.headers["Authorization"] = f"Bearer {self.token}"
        yield request


async def main() -> None:
    async with Client(RESOURCE_URL, auth=StaticBearerAuth(DEMO_TOKEN)) as client:
        listed = await client.list_tools()
        assert [t.name for t in listed.tools] == ["whoami"]

        result = await client.call_tool("whoami", {})
        assert not result.is_error, result
        assert result.structured_content == {
            "subject": "demo-user",
            "client_id": "demo-client",
            "scopes": [REQUIRED_SCOPE],
        }, result.structured_content


if __name__ == "__main__":
    anyio.run(main)
```

### Run it

Adapted (not in the official docs): commands for this page.

```bash
uv add "mcp[cli]"

# Use two terminals:
uv run python server.py
uv run python client.py
```

## Notes

- Adapted: `stories._hosting` and `stories._harness` exist only in the SDK repository. The original also passes `NO_DNS_REBIND`, which turns off `Host` and `Origin` checks; without it, `streamable_http_app()` accepts only localhost values (`src/mcp/server/lowlevel/server.py`).
- `RESOURCE_URL` contains the port, and `validate_token_resource=True` compares it with the token's `resource`. If you change the port, change both.
- `demo-token` is a placeholder that anyone can read. Replace `StaticTokenVerifier` with JWT verification or token introspection, and `ISSUER` with your authorization server.
- `mcp.client.oauth.BearerAuth` does the job of `StaticBearerAuth` and also refuses to send the token over plain HTTP to a remote host. See [OAuth](../references/py-client/oauth.md#a-token-you-already-have).
- Source: https://github.com/modelcontextprotocol/python-sdk/blob/v2.4.1/examples/stories/bearer_auth/server.py (pinned to v2.4.1, retrieved 2026-12-23)
- Source: https://github.com/modelcontextprotocol/python-sdk/blob/v2.4.1/examples/stories/bearer_auth/client.py (pinned to v2.4.1, retrieved 2026-12-23)
- License: MIT.

## Related

- [Authorization](../references/py-run/authorization.md)
- [OAuth](../references/py-client/oauth.md)
- [Deploy & scale](../references/py-run/deploy.md)
