---
source: https://github.com/modelcontextprotocol/python-sdk/blob/v2.4.1/docs/client/oauth-many-users.md
---

# OAuth for many users

A web application connects to MCP servers on behalf of many people, and each of them has their own tokens.

**`OAuthApp`** gets, stores and refreshes those tokens. You create one, and use it for every user and every MCP server.

For a script or CLI with one user, see **[OAuth](./oauth.md)** instead.

## Signature / Usage

### A web application

Your application needs two routes. In this example, `tools` calls the MCP server, or returns a link if the user has to authorize first. `callback` is where their browser comes back afterwards.

The example uses Starlette, but `OAuthApp` doesn't depend on a web framework. Replace `signed_in` with your application's own sessions.

`app.py`:

```python
import os

from starlette.applications import Starlette
from starlette.exceptions import HTTPException
from starlette.requests import Request
from starlette.responses import JSONResponse, RedirectResponse, Response
from starlette.routing import Route

from mcp import Client
from mcp.client.oauth import AuthorizationFailedError, AuthorizationRequiredError, FileOAuthStore, OAuthApp

SERVER_URL = "https://mcp.example.com/mcp"
SESSIONS: dict[str, str] = {}  # Session ID to user ID, filled by your own sign-in.

oauth = OAuthApp(
    "Bookshop Assistant",
    store=FileOAuthStore("~/.bookshop-web", encryption_key=os.environ["BOOKSHOP_STORE_KEY"]),
    redirect_uri="https://app.example.com/oauth/{issuer_hash}/callback",
)


def signed_in(request: Request) -> tuple[str, str]:
    session_id = request.cookies.get("session", "")
    if session_id not in SESSIONS:
        raise HTTPException(401)
    return SESSIONS[session_id], session_id


async def tools(request: Request) -> Response:
    user_id, session_id = signed_in(request)
    auth = oauth.auth(SERVER_URL, user_id=user_id)
    try:
        async with Client(SERVER_URL, auth=auth) as client:
            result = await client.list_tools()
    except AuthorizationRequiredError as error:
        authorization = await error.start_authorization(session_id=session_id, data={"next": "/tools"})
        return JSONResponse({"authorization_url": authorization.url}, 403)
    return JSONResponse([tool.name for tool in result.tools])


async def callback(request: Request) -> Response:
    user_id, session_id = signed_in(request)
    try:
        result = await oauth.finish_authorization(str(request.url), user_id=user_id, session_id=session_id)
    except AuthorizationFailedError as error:
        return JSONResponse({"error": error.reason}, 400)
    return RedirectResponse(result.data["next"], 303)


app = Starlette(routes=[Route("/tools", tools), Route("/oauth/{issuer_hash}/callback", callback)])
```

1. `oauth.auth()` returns a **`UserAuth`**, which sends one user's access token to one MCP server. Give each user their own `Client`.
2. If the user has no usable tokens, or needs more scopes, the request raises `AuthorizationRequiredError`.
3. `error.start_authorization()` returns an object with the `url` where the user approves your application. The URL works once, and expires after 30 minutes. Show it as a link, or have your frontend open it. **Don't respond with a redirect to it.** The MCP server chooses the URL, so your route would be an [open redirect](https://datatracker.ietf.org/doc/html/rfc9700#section-4.11.1).
4. The authorization server sends the browser to your `redirect_uri`, with [`{issuer_hash}`](./oauth.md#redirect-uris) filled in. There, `finish_authorization()` gets the tokens and stores them.

`data` is an optional dictionary of your own JSON values, which you get back as `result.data`. The example uses it to remember which page to return to.

No request or task has to keep running while the user signs in. The pending authorization is in the **store**, so any process that shares the store can handle the callback. Give every process the same [encryption key](./oauth.md#the-encryption-key).

`OAuthApp` takes the same `client_metadata_url` and `server_settings` as `BrowserAuth`. See [Getting a client ID](./oauth.md#getting-a-client-id), and [Handling errors](./oauth.md#handling-errors) for the other exceptions.

### Connecting and disconnecting

A settings page usually has a button for each MCP server. The `UserAuth` from `oauth.auth()` has methods to show the status, connect and disconnect:

`settings.py`:

```python
from mcp.client.oauth import UserAuth

BUTTON_LABELS = {"not_authorized": "Connect", "authorized": "Disconnect", "expired": "Reconnect"}


async def button_label(auth: UserAuth) -> str:
    status = await auth.status()
    return BUTTON_LABELS[status.state]


async def connect(auth: UserAuth, session_id: str) -> str:
    authorization = await auth.start_authorization(session_id=session_id, data={"next": "/settings"})
    return authorization.url


async def disconnect(auth: UserAuth) -> None:
    await auth.delete_tokens()
```

- `status()` only reads the store, so it can't tell that a token was revoked until a refresh fails. `"expired"` means the tokens can't be refreshed, and the user has to authorize again.
- `start_authorization()` starts the flow without waiting for a request to fail. Return its URL to the page instead of redirecting. The browser comes back to the same callback route.
- `delete_tokens()` deletes the tokens, and asks the authorization server to revoke them.

When a request needs more scopes, the MCP server lists them in a **challenge**, which the SDK doesn't store. To request those scopes later from a Reconnect button, save the `AuthorizationRequiredError`'s `challenge` (a Pydantic model) on your server, and call `auth.start_authorization(challenge, session_id=...)`.

If a user has several accounts on one MCP server, give each a label: `oauth.auth(url, user_id=user_id, account="work")`. Each account has its own tokens.

### Writing a store

`FileOAuthStore` works for processes on one machine. For several machines, keep the tokens in your database.

An **`OAuthStore`** is a key-value store for strings. Write a class with these two async methods, and pass an instance as `store=`:

- `get(key)` returns the latest value, or `None` if it is missing or has expired. Don't read it from a cache or a replica.
- `compare_and_set(key, expected, value, ttl)` writes `value` only if `get` would return `expected`, and returns whether it did. A `value` of `None` deletes the key. `ttl` is the number of seconds until it expires, or `None` if it never does.

This example keeps the values in a SQL table, under `str(key)`. You supply `fetch_value`, a function that runs one statement with your database library, commits, and returns the single value in the result, or `None`:

`store.py`:

```python
import math
import time
from collections.abc import Awaitable, Callable, Mapping
from dataclasses import dataclass

from cryptography.fernet import Fernet

from mcp.client.oauth import StoreKey

SCHEMA = "CREATE TABLE oauth (key TEXT PRIMARY KEY, value TEXT, expires_at DOUBLE PRECISION)"

ROW = "key = :key AND expires_at > :now"
SELECT = f"SELECT value FROM oauth WHERE {ROW}"
INSERT = """
    INSERT INTO oauth VALUES (:key, :value, :expires_at) ON CONFLICT (key)
    DO UPDATE SET value = :value, expires_at = :expires_at WHERE oauth.expires_at <= :now
"""
UPDATE = f"UPDATE oauth SET value = :value, expires_at = :expires_at WHERE {ROW} AND value = :stored"
DELETE = f"DELETE FROM oauth WHERE {ROW} AND value = :stored"


@dataclass
class SQLStore:
    fetch_value: Callable[[str, Mapping[str, object]], Awaitable[str | None]]
    fernet: Fernet

    async def get(self, key: StoreKey) -> str | None:
        return self._decrypt(await self._select(key))

    async def compare_and_set(self, key: StoreKey, expected: str | None, value: str | None, ttl: int | None) -> bool:
        stored = await self._select(key)
        if self._decrypt(stored) != expected:
            return False
        if stored is None:
            statement = INSERT
        elif value is None:
            statement = DELETE
        else:
            statement = UPDATE
        now = time.time()
        expires_at = math.inf if ttl is None else now + ttl
        encrypted = self._encrypt(value)
        params = {"key": str(key), "stored": stored, "value": encrypted, "now": now, "expires_at": expires_at}
        return await self.fetch_value(f"{statement} RETURNING key", params) is not None

    async def _select(self, key: StoreKey) -> str | None:
        return await self.fetch_value(SELECT, {"key": str(key), "now": time.time()})

    def _encrypt(self, value: str | None) -> str | None:
        return None if value is None else self.fernet.encrypt(value.encode()).decode()

    def _decrypt(self, stored: str | None) -> str | None:
        return None if stored is None else self.fernet.decrypt(stored).decode()
```

The comparison and the write must be **atomic**, so that only one process refreshes a user's tokens at a time. The example writes only if the row hasn't changed since it read it.

Values contain tokens, and the SDK passes them to your store unencrypted, so the example encrypts them. Create the encryption key once with `Fernet.generate_key()`, and give every process the same one. Encrypting the same value twice gives different results, so compare `expected` with the decrypted value.

Delete expired rows from time to time.

### Servers you don't trust

If users can add their own MCP servers, those servers decide which URLs your application requests. Send those requests through an **egress proxy** that blocks private addresses:

`app.py`:

```python
import os

import httpx2

from mcp import Client
from mcp.client.oauth import FileOAuthStore, OAuthApp
from mcp.client.streamable_http import streamable_http_client

PROXY = "http://egress-proxy:3128"
TIMEOUT = httpx2.Timeout(30.0, read=300.0)

oauth = OAuthApp(
    "Bookshop Assistant",
    store=FileOAuthStore("~/.bookshop-web", encryption_key=os.environ["BOOKSHOP_STORE_KEY"]),
    redirect_uri="https://app.example.com/oauth/{issuer_hash}/callback",
    http_client_factory=lambda: httpx2.AsyncClient(proxy=PROXY),
)


async def tool_names(server_url: str, user_id: str) -> list[str]:
    auth = oauth.auth(server_url, user_id=user_id)
    async with httpx2.AsyncClient(auth=auth, proxy=PROXY, timeout=TIMEOUT) as http_client:
        async with Client(streamable_http_client(server_url, http_client=http_client)) as client:
            result = await client.list_tools()
    return [tool.name for tool in result.tools]
```

Set the proxy on both HTTP clients: `OAuthApp` uses one for OAuth requests, and the transport uses the other for MCP requests.

A proxy doesn't limit which tokens a server can ask for. For that, see [What the MCP server chooses](./oauth.md#what-the-mcp-server-chooses).

### Recap

- Create one `OAuthApp`, and call `oauth.auth(url, user_id=...)` for each user and MCP server.
- Catch `AuthorizationRequiredError`, and show the user a link to the URL from `start_authorization()`.
- Call `finish_authorization()` at your redirect URI, with the user and session from your own sign-in.
- `status()` tells you whether a user is connected, and `delete_tokens()` disconnects them.
- A store needs two methods: `get` and an atomic `compare_and_set`.
- If users add their own servers, use an egress proxy.

For settings that differ by server or by customer, see **[Customising OAuth](./oauth-customising.md)**.

## Notes

- Warning (section: A web application): Take `user_id` and `session_id` from your own session, never from the URL. The SDK uses them to check that the browser finishing the authorization is the one that started it.
- Source: https://github.com/modelcontextprotocol/python-sdk/blob/v2.4.1/docs/client/oauth-many-users.md (pinned to v2.4.1, retrieved 2026-12-23)
- Source: https://github.com/modelcontextprotocol/python-sdk/blob/v2.4.1/docs_src/oauth_many_users/tutorial001.py (pinned to v2.4.1, retrieved 2026-12-23)
- Source: https://github.com/modelcontextprotocol/python-sdk/blob/v2.4.1/docs_src/oauth_many_users/tutorial002.py (pinned to v2.4.1, retrieved 2026-12-23)
- Source: https://github.com/modelcontextprotocol/python-sdk/blob/v2.4.1/docs_src/oauth_many_users/tutorial003.py (pinned to v2.4.1, retrieved 2026-12-23)
- Source: https://github.com/modelcontextprotocol/python-sdk/blob/v2.4.1/docs_src/oauth_many_users/tutorial004.py (pinned to v2.4.1, retrieved 2026-12-23)

## Related

- [OAuth](./oauth.md)
- [Customising OAuth](./oauth-customising.md)
