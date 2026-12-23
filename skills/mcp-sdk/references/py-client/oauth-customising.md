---
source: https://github.com/modelcontextprotocol/python-sdk/blob/v2.4.1/docs/client/oauth-customising.md
---

# Customising OAuth

[`BrowserAuth`](./oauth.md) and [`OAuthApp`](./oauth-many-users.md) discover what they need from the MCP server, so most servers need no configuration.

When you need something different, you can change one server's settings, how the user signs in, or any step of the flow.

## Signature / Usage

### Settings for one server

Pass **`server_settings`**, a mapping from an MCP server's exact URL to its `ServerSettings`:

`client.py`:

```python
from mcp import Client
from mcp.client.oauth import BrowserAuth, ServerSettings

SERVER_URL = "https://mcp.example.com/mcp"


async def main() -> None:
    settings = ServerSettings(scopes=["books:read"], authorization_params={"ui_locales": "en-GB"})
    auth = BrowserAuth("Bookshop Agent", server_settings={SERVER_URL: settings})
    async with Client(SERVER_URL, auth=auth) as client:
        result = await client.list_tools()
        print([tool.name for tool in result.tools])
```

- `scopes` replaces the scopes that the MCP server suggests. Include the `offline_access` scope if the authorization server needs it to issue a refresh token, which keeps the user signed in. If the MCP server says that a request needs more scopes, the SDK requests those too.
- `authorization_params` adds parameters to the authorization URL, and `None` removes one. For example, the SDK sends `prompt=consent` when it requests `offline_access`. If only an administrator can give consent, remove it with `{"prompt": None}`.
- Servers that aren't in the mapping use the defaults.

[`ServerSettings`](https://py.sdk.modelcontextprotocol.io/api/mcp/client/oauth/#mcp.client.oauth.ServerSettings) has more fields, including a [pre-registered client](./oauth.md#a-pre-registered-client).

If your settings are in a database, pass an async function instead of a mapping. It receives an `AuthContext` with the `server_url` and `user_id`, and returns a `ServerSettings`, or `None` for the defaults. The SDK calls it on every request, so keep it fast.

The SDK trusts the settings you return. If your customers enter their own, check the `ServerSettings` reference for the fields that they can safely fill in.

### Servers that don't advertise PKCE

**PKCE** ensures that only the application that started a sign-in can finish it. The MCP specification requires clients to refuse an authorization server whose metadata doesn't list PKCE, so the SDK raises an `OAuthError` that says the server "does not advertise PKCE with S256".

Some authorization servers support PKCE but don't list it. For those, set **`assume_pkce_support`**:

`client.py`:

```python
from mcp.client.oauth import BrowserAuth, ServerSettings

SERVER_URL = "https://mcp.example.com/mcp"

settings = ServerSettings(assume_pkce_support=True)
auth = BrowserAuth("Bookshop Agent", server_settings={SERVER_URL: settings})
```

Microsoft Entra ID needs this setting if its issuer URL ends in `/v2.0`.

### Your own sign-in interface

A CLI running over SSH has no browser to open. To use your own sign-in interface, give `OAuthApp` an **`authorization_handler`**:

`client.py`:

```python
from anyio import to_thread

from mcp import Client
from mcp.client.oauth import Challenge, InMemoryOAuthStore, OAuthApp, UserAuth

SERVER_URL = "https://mcp.example.com/mcp"


async def authorize_in_terminal(auth: UserAuth, challenge: Challenge | None) -> None:
    authorization = await auth.start_authorization(challenge)
    prompt = f"Open {authorization.url} and paste the URL you are redirected to: "
    callback_url = await to_thread.run_sync(input, prompt)
    await auth.finish_authorization(callback_url.strip())


async def main() -> None:
    oauth = OAuthApp(
        "Bookshop Agent",
        store=InMemoryOAuthStore(),
        redirect_uri="http://127.0.0.1:3030/{issuer_hash}/callback",
        authorization_handler=authorize_in_terminal,
    )
    auth = oauth.auth(SERVER_URL, user_id="local")
    async with Client(SERVER_URL, auth=auth) as client:
        result = await client.list_tools()
        print([tool.name for tool in result.tools])
```

When a request needs the user to authorize, the SDK calls your handler instead of raising `AuthorizationRequiredError`. It sends the request again when the handler returns.

- `auth` is the object that you passed to `Client`.
- `challenge` is the MCP server's parsed `WWW-Authenticate` header, which says what the request needs, or `None`. Pass it to `start_authorization()`.
- `finish_authorization()` takes the URL that the browser was redirected to. Nothing listens on port 3030, so the page fails to load, and the user copies the URL from the address bar.
- With only one user, `user_id` can be any fixed name. To share tokens with a `BrowserAuth`, use `"local"` and the same store.

In a desktop application, your handler can show a dialog and then await the SDK's `authorize_in_browser(auth, challenge)`. It runs the whole flow in the user's own browser, as `BrowserAuth` does. Some authorization servers block sign-in from a browser that is embedded in an application.

### Exchanging a JWT for a token

If your platform already gives your workload a signed JWT, you can exchange it for an access token with the **JWT bearer grant** ([RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523)). Nobody has to sign in:

`client.py`:

```python
import os

import anyio

from mcp import Client
from mcp.client.oauth import GrantContext, InMemoryOAuthStore, OAuthApp, ServerSettings, jwt_bearer

SERVER_URL = "https://mcp.example.com/mcp"


async def read_jwt(context: GrantContext) -> str:
    jwt = await anyio.Path(os.environ["WORKLOAD_JWT_FILE"]).read_text(encoding="utf-8")
    return jwt.strip()


async def main() -> None:
    settings = ServerSettings(issuer="https://auth.example.com", grant=jwt_bearer(read_jwt), scopes=["books:read"])
    oauth = OAuthApp("Stock Report", store=InMemoryOAuthStore(), server_settings={SERVER_URL: settings})
    auth = oauth.auth(SERVER_URL, user_id="stock-report")
    async with Client(SERVER_URL, auth=auth) as client:
        result = await client.list_tools()
        print([tool.name for tool in result.tools])
```

`grant=jwt_bearer(read_jwt)` replaces the sign-in. Whenever the SDK needs a new access token, it calls `read_jwt` and sends the JWT to `issuer`. There is no user, so `user_id` can be any fixed name.

**[Identity assertion](./identity-assertion.md)** uses the same grant. For that, set `client` to your `RegisteredClient`, and have your function return the JWT (an ID-JAG) that your identity provider issues for `context.user_id`, `context.issuer` and `context.resource`.

### Changing a step

**`OAuthSteps`** has one method for each step of the flow. Override the ones you want to change, and pass an instance as `steps`:

`client.py`:

```python
from mcp import Client
from mcp.client.oauth import BrowserAuth, Discovery, OAuthSteps, StepContext


class BookScopesOnly(OAuthSteps):
    async def select_scopes(self, ctx: StepContext, discovery: Discovery) -> list[str]:
        scopes = await super().select_scopes(ctx, discovery)
        return ["books:read"] + [scope for scope in scopes if scope in ("books:write", "offline_access")]


async def main() -> None:
    auth = BrowserAuth("Bookshop Agent", steps=BookScopesOnly())
    async with Client("https://mcp.example.com/mcp", auth=auth) as client:
        result = await client.list_tools()
        print([tool.name for tool in result.tools])
```

`super().select_scopes()` returns the scopes that the SDK would request, and `discovery` is the result of the `discover` step. This override always requests `books:read`, allows two more scopes, and leaves out any others, such as `billing:admin`. If you return an empty list, the authorization server uses its default scopes.

| Method | What it does |
| --- | --- |
| `discover` | Finds the authorization server and its endpoints. |
| `select_scopes` | Chooses the scopes to request. |
| `get_client` | Chooses or registers the client. |
| `start_authorization` | Builds the authorization URL. |
| `finish_authorization` | Validates the callback, and exchanges its code for tokens. |
| `refresh` | Exchanges the refresh token for new tokens. |
| `request_tokens` | Gets tokens with a grant that needs no sign-in. |
| `revoke` | Revokes tokens. |

One instance handles every user and MCP server. `ctx.user_id` and `ctx.server_url` tell you which user and server a call is for.

### Calling the steps yourself

The steps store nothing. If you already have a system that stores and refreshes tokens, skip `OAuthApp` and call them directly:

`tokens.py`:

```python
from mcp.client.oauth import OAuthSteps, PendingAuthorization, ServerSettings, StepContext, Tokens

steps = OAuthSteps()
ctx = StepContext(
    server_url="https://mcp.example.com/mcp",
    client_name="Bookshop Assistant",
    settings=ServerSettings(redirect_uri="https://app.example.com/oauth/{issuer_hash}/callback"),
)


async def start() -> PendingAuthorization:
    discovery = await steps.discover(ctx)
    scopes = await steps.select_scopes(ctx, discovery)
    client = await steps.get_client(ctx, discovery, scopes)
    return await steps.start_authorization(ctx, discovery, client, scopes)


async def finish(pending: PendingAuthorization, callback_url: str) -> Tokens:
    return await steps.finish_authorization(ctx, pending, callback_url)


async def refresh_if_needed(tokens: Tokens) -> Tokens:
    return await steps.refresh(ctx, tokens) if tokens.expires_soon else tokens
```

`PendingAuthorization` and `Tokens` are Pydantic models, so you can save them with `model_dump_json()` and load them with `model_validate_json()`. The rest is up to you:

- Show the user a link to `pending.url`, and keep `pending` itself on your server. Use it once, and only for the browser session that started it.
- A refresh token may work only once, so hold a lock from loading the tokens until you have saved the new ones.
- Give `tokens.access_token` to `Client` with [`BearerAuth`](./oauth.md#a-token-you-already-have).

### Recap

- `ServerSettings` configures one MCP server. Pass a mapping or an async function as `server_settings`.
- `authorization_handler` signs the user in with your own interface while the request waits.
- `grant=jwt_bearer(...)` exchanges a JWT for an access token.
- Subclass `OAuthSteps` to change a step, or call its methods to manage tokens yourself.

## Notes

- Warning (section: Servers that don't advertise PKCE): Set this only if the authorization server's documentation says that it supports PKCE with `S256`. The SDK always sends the PKCE parameters, but it can't tell when a server ignores them.
- Source: https://github.com/modelcontextprotocol/python-sdk/blob/v2.4.1/docs/client/oauth-customising.md (pinned to v2.4.1, retrieved 2026-12-23)
- Source: https://github.com/modelcontextprotocol/python-sdk/blob/v2.4.1/docs_src/oauth_customising/tutorial001.py (pinned to v2.4.1, retrieved 2026-12-23)
- Source: https://github.com/modelcontextprotocol/python-sdk/blob/v2.4.1/docs_src/oauth_customising/tutorial006.py (pinned to v2.4.1, retrieved 2026-12-23)
- Source: https://github.com/modelcontextprotocol/python-sdk/blob/v2.4.1/docs_src/oauth_customising/tutorial002.py (pinned to v2.4.1, retrieved 2026-12-23)
- Source: https://github.com/modelcontextprotocol/python-sdk/blob/v2.4.1/docs_src/oauth_customising/tutorial003.py (pinned to v2.4.1, retrieved 2026-12-23)
- Source: https://github.com/modelcontextprotocol/python-sdk/blob/v2.4.1/docs_src/oauth_customising/tutorial004.py (pinned to v2.4.1, retrieved 2026-12-23)
- Source: https://github.com/modelcontextprotocol/python-sdk/blob/v2.4.1/docs_src/oauth_customising/tutorial005.py (pinned to v2.4.1, retrieved 2026-12-23)

## Related

- [OAuth](./oauth.md)
- [OAuth for many users](./oauth-many-users.md)
- [Identity assertion](./identity-assertion.md)
