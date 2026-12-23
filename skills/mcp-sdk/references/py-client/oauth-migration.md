---
source: https://github.com/modelcontextprotocol/python-sdk/blob/v2.4.1/docs/client/oauth-migration.md
---

# Migrating from OAuthClientProvider

`OAuthClientProvider` and the other providers in `mcp.client.auth` are deprecated, and **[`mcp.client.oauth`](./oauth.md)** replaces them. They still work, so you can migrate one part of your application at a time.

| If you use | Replace it with |
| --- | --- |
| `OAuthClientProvider` in a script, CLI or desktop application | [`BrowserAuth`](#a-cli) |
| `OAuthClientProvider` in a web application | [`OAuthApp`](#a-web-application) |
| `ClientCredentialsOAuthProvider` | [`ClientCredentialsAuth`](#a-background-job) |
| `PrivateKeyJWTOAuthProvider` | [`ClientCredentialsAuth` with `assertion_provider`](#with-a-private-key) |
| `IdentityAssertionOAuthProvider` | [`OAuthApp` with `jwt_bearer`](#identity-assertion) |

After you replace `OAuthClientProvider`, each user signs in once more, unless you [copy their tokens](#keeping-users-signed-in). Either way, finish by deleting the tokens that your `TokenStorage` saved.

## Signature / Usage

### A CLI

This CLI searches a bookshop, and saves the user's tokens between runs:

`cli.py (before)`:

```python
import httpx2
from anyio import Path
from pydantic import AnyUrl

from mcp import Client
from mcp.client.auth import AuthorizationCodeResult, OAuthClientProvider
from mcp.client.streamable_http import streamable_http_client
from mcp.shared.auth import OAuthClientInformationFull, OAuthClientMetadata, OAuthToken

SERVER_URL = "https://mcp.example.com/mcp"


class FileTokenStorage:
    def __init__(self, directory: Path) -> None:
        self.tokens = directory / "tokens.json"
        self.client = directory / "client.json"

    async def get_tokens(self) -> OAuthToken | None:
        if await self.tokens.exists():
            return OAuthToken.model_validate_json(await self.tokens.read_bytes())

    async def set_tokens(self, tokens: OAuthToken) -> None:
        await self.tokens.write_text(tokens.model_dump_json(), encoding="utf-8")

    async def get_client_info(self) -> OAuthClientInformationFull | None:
        if await self.client.exists():
            return OAuthClientInformationFull.model_validate_json(await self.client.read_bytes())

    async def set_client_info(self, client_info: OAuthClientInformationFull) -> None:
        await self.client.write_text(client_info.model_dump_json(), encoding="utf-8")


async def show_link(authorization_url: str) -> None:
    print(f"Sign in at {authorization_url}")


async def read_callback() -> AuthorizationCodeResult:
    params = httpx2.URL(input("Paste the URL you were redirected to: ")).params
    return AuthorizationCodeResult(code=params["code"], state=params["state"], iss=params.get("iss"))


async def search(query: str) -> None:
    directory = await Path("~/.bookshop").expanduser()
    await directory.mkdir(mode=0o700, exist_ok=True)
    auth = OAuthClientProvider(
        server_url=SERVER_URL,
        client_metadata=OAuthClientMetadata(
            client_name="Bookshop CLI",
            redirect_uris=[AnyUrl("http://localhost:3030/callback")],
        ),
        storage=FileTokenStorage(directory),
        redirect_handler=show_link,
        callback_handler=read_callback,
    )
    async with httpx2.AsyncClient(auth=auth) as http_client:
        transport = streamable_http_client(SERVER_URL, http_client=http_client)
        async with Client(transport) as client:
            result = await client.call_tool("search_books", {"query": query})
    print(result.structured_content)
```

Replace the provider and its two handlers with **`BrowserAuth`**, and your storage class with **`FileOAuthStore`**:

`cli.py (after)`:

```python
import os

from mcp import Client
from mcp.client.oauth import BrowserAuth, FileOAuthStore

SERVER_URL = "https://mcp.example.com/mcp"


async def search(query: str) -> None:
    store = FileOAuthStore("~/.bookshop", encryption_key=os.environ["BOOKSHOP_STORE_KEY"])
    auth = BrowserAuth("Bookshop CLI", store=store)
    async with Client(SERVER_URL, auth=auth) as client:
        result = await client.call_tool("search_books", {"query": query})
    print(result.structured_content)
```

- `BrowserAuth` opens the browser and listens for the redirect. If you wrote a local callback server, delete it.
- `FileOAuthStore` encrypts the tokens. [The encryption key](./oauth.md#the-encryption-key) shows how to create the key and keep it in the user's keychain.
- If your CLI runs over SSH, you can [keep asking the user to paste the URL](./oauth-customising.md#your-own-sign-in-interface).

### A web application

This chat assistant searches the bookshop for many users. Replace `Chat` with your application's own session class.

With `OAuthClientProvider`, the search waits while the user signs in, so the callback has to reach the same process:

`assistant.py (before)`:

```python
import asyncio
from typing import Protocol

import httpx2
from pydantic import AnyUrl

from mcp import Client
from mcp.client.auth import AuthorizationCodeResult, OAuthClientProvider, TokenStorage
from mcp.client.streamable_http import streamable_http_client
from mcp.shared.auth import OAuthClientMetadata

SERVER_URL = "https://mcp.example.com/mcp"

waiting: dict[str, asyncio.Future[AuthorizationCodeResult]] = {}


class Chat(Protocol):
    session_id: str
    token_storage: TokenStorage

    async def send(self, message: str) -> None: ...


async def search(chat: Chat, query: str) -> None:
    async def send_link(authorization_url: str) -> None:
        waiting[chat.session_id] = asyncio.Future()
        await chat.send(f"Connect your Bookshop account: {authorization_url}")

    async def wait_for_callback() -> AuthorizationCodeResult:
        try:
            return await asyncio.wait_for(waiting[chat.session_id], timeout=300)
        finally:
            del waiting[chat.session_id]

    auth = OAuthClientProvider(
        server_url=SERVER_URL,
        client_metadata=OAuthClientMetadata(
            client_name="Bookshop Assistant",
            redirect_uris=[AnyUrl("https://app.example.com/oauth/callback")],
        ),
        storage=chat.token_storage,
        redirect_handler=send_link,
        callback_handler=wait_for_callback,
    )
    async with httpx2.AsyncClient(auth=auth) as http_client:
        transport = streamable_http_client(SERVER_URL, http_client=http_client)
        async with Client(transport) as client:
            result = await client.call_tool("search_books", {"query": query})
    await chat.send(f"Found {result.structured_content}")


# Called by your /oauth/callback route.
async def callback(chat: Chat, url: str) -> None:
    params = httpx2.URL(url).params
    result = AuthorizationCodeResult(code=params["code"], state=params["state"], iss=params.get("iss"))
    waiting[chat.session_id].set_result(result)
```

With **`OAuthApp`**, the search raises `AuthorizationRequiredError` instead of waiting. You send the link, and run the search again after the callback:

`assistant.py (after)`:

```python
import os
from typing import Protocol

from mcp import Client
from mcp.client.oauth import AuthorizationFailedError, AuthorizationRequiredError, FileOAuthStore, OAuthApp

SERVER_URL = "https://mcp.example.com/mcp"

oauth = OAuthApp(
    "Bookshop Assistant",
    store=FileOAuthStore("~/.bookshop-web", encryption_key=os.environ["BOOKSHOP_STORE_KEY"]),
    redirect_uri="https://app.example.com/oauth/{issuer_hash}/callback",
)


class Chat(Protocol):
    session_id: str
    user_id: str

    async def send(self, message: str) -> None: ...


async def search(chat: Chat, query: str) -> None:
    auth = oauth.auth(SERVER_URL, user_id=chat.user_id)
    try:
        async with Client(SERVER_URL, auth=auth) as client:
            result = await client.call_tool("search_books", {"query": query})
    except AuthorizationRequiredError as error:
        authorization = await error.start_authorization(
            session_id=chat.session_id,
            data={"query": query},
        )
        await chat.send(f"Connect your Bookshop account: {authorization.url}")
    else:
        await chat.send(f"Found {result.structured_content}")


# Called by your /oauth/{issuer_hash}/callback route.
async def callback(chat: Chat, url: str) -> None:
    try:
        result = await oauth.finish_authorization(
            url,
            user_id=chat.user_id,
            session_id=chat.session_id,
        )
    except AuthorizationFailedError:
        await chat.send("Your Bookshop account wasn't connected.")
        return
    if not result.repeated:
        await search(chat, result.data["query"])
```

- One `OAuthApp` and one store replace the provider and `TokenStorage` that you had for each user. To keep tokens in your database, [write an `OAuthStore`](./oauth-many-users.md#writing-a-store).
- Any process that shares the store can handle the callback. The `data` that you pass to `start_authorization()` comes back as `result.data`.
- `result.repeated` is true if the user reloads the callback page. Check it so that the tool doesn't run twice.
- Your redirect URI now needs [`{issuer_hash}`](./oauth.md#redirect-uris) in its path. The SDK fills in a different value for each authorization server, so make it a path parameter in your callback route.
- Show the authorization URL as a link instead of redirecting to it, because the MCP server chooses that URL.

**[OAuth for many users](./oauth-many-users.md)** has a complete application, including the routes.

### A background job

This nightly job reports which books are out of stock. It has its own client ID and secret:

`job.py (before)`:

```python
import os

import httpx2

from mcp import Client
from mcp.client.auth import TokenStorage
from mcp.client.auth.extensions.client_credentials import ClientCredentialsOAuthProvider
from mcp.client.streamable_http import streamable_http_client

SERVER_URL = "https://mcp.example.com/mcp"


async def report_stock(storage: TokenStorage) -> None:
    auth = ClientCredentialsOAuthProvider(
        server_url=SERVER_URL,
        storage=storage,
        issuer="https://auth.example.com",
        client_id="stock-report",
        client_secret=os.environ["BOOKSHOP_CLIENT_SECRET"],
    )
    async with httpx2.AsyncClient(auth=auth) as http_client:
        transport = streamable_http_client(SERVER_URL, http_client=http_client)
        async with Client(transport) as client:
            result = await client.call_tool("search_books", {"query": "stock:0"})
    print(f"Out of stock: {result.structured_content}")
```

Replace the provider with **`ClientCredentialsAuth`**, which keeps its token in memory:

`job.py (after)`:

```python
import os

from mcp import Client
from mcp.client.oauth import ClientCredentialsAuth

SERVER_URL = "https://mcp.example.com/mcp"


async def report_stock() -> None:
    auth = ClientCredentialsAuth(
        SERVER_URL,
        issuer="https://auth.example.com",
        client_id="stock-report",
        client_secret=os.environ["BOOKSHOP_CLIENT_SECRET"],
        scopes=["books:read"],
    )
    async with Client(SERVER_URL, auth=auth) as client:
        result = await client.call_tool("search_books", {"query": "stock:0"})
    print(f"Out of stock: {result.structured_content}")
```

- `issuer` is the URL of the authorization server that gave you the client ID. `scopes` lists the permissions that your job needs, which the old provider took from the MCP server.
- If you passed `token_endpoint_auth_method`, remove it. The SDK chooses the method.
- The SDK requests a token for `SERVER_URL`. If the MCP server expects a token for a different URL, you get an `OAuthError`. See [when to pass `resource`](./oauth.md#machine-to-machine).

#### With a private key

`ClientCredentialsAuth` also replaces `PrivateKeyJWTOAuthProvider`. Pass your existing `assertion_provider` instead of a secret:

`auth.py`:

```python
from mcp.client.auth.extensions.client_credentials import SignedJWTParameters
from mcp.client.oauth import ClientCredentialsAuth


def create_auth(private_key: str) -> ClientCredentialsAuth:
    jwt = SignedJWTParameters(issuer="stock-report", subject="stock-report", signing_key=private_key)
    return ClientCredentialsAuth(
        "https://mcp.example.com/mcp",
        issuer="https://auth.example.com",
        client_id="stock-report",
        assertion_provider=jwt.create_assertion_provider(),
        scopes=["books:read"],
    )
```

`SignedJWTParameters` and `static_assertion_provider` are not deprecated.

### Identity assertion

For **[Identity assertion](./identity-assertion.md)**, replace `IdentityAssertionOAuthProvider` with an `OAuthApp` that uses the **`jwt_bearer`** grant:

`auth.py`:

```python
import os

from mcp.client.oauth import GrantContext, InMemoryOAuthStore, OAuthApp, RegisteredClient, ServerSettings, jwt_bearer

SERVER_URL = "https://mcp.example.com/mcp"
ISSUER = "https://auth.example.com"


async def fetch_id_jag(user_id: str, audience: str, resource: str) -> str:
    raise NotImplementedError  # Your existing request to your identity provider.


async def get_assertion(context: GrantContext) -> str:
    return await fetch_id_jag(context.user_id, context.issuer, context.resource)


def create_oauth_app() -> OAuthApp:
    settings = ServerSettings(
        issuer=ISSUER,
        client=RegisteredClient(
            issuer=ISSUER,
            client_id="purchasing-agent",
            client_secret=os.environ["BOOKSHOP_CLIENT_SECRET"],
        ),
        grant=jwt_bearer(get_assertion),
        resource=SERVER_URL,
        scopes=["books:read"],
    )
    return OAuthApp("Purchasing Agent", store=InMemoryOAuthStore(), server_settings={SERVER_URL: settings})
```

- `get_assertion` replaces your `assertion_provider`. Read the audience from `context.issuer`, and the resource from `context.resource`.
- Create the `OAuthApp` once. For each user, pass `oauth.auth(SERVER_URL, user_id=...)` to `Client` as `auth`.
- List every scope that you need, because the SDK doesn't add scopes that the MCP server asks for.

### Other options

Some options are now in [`ServerSettings`](./oauth-customising.md#settings-for-one-server). Pass those to `BrowserAuth` or `OAuthApp` as `server_settings={SERVER_URL: ServerSettings(...)}`.

| If you use | Replace it with |
| --- | --- |
| A client ID that you registered by hand and return from `get_client_info()` | [`ServerSettings(client=...)`](./oauth.md#a-pre-registered-client) |
| `client_metadata_url` | [The same argument](./oauth.md#a-client-id-metadata-document), which is used only if the authorization server supports `iss` |
| `redirect_uris` | `redirect_uri`, with [`{issuer_hash}`](./oauth.md#redirect-uris) in its path |
| `scope="read write"` | `ServerSettings(scopes=["read", "write"])` |
| Other `OAuthClientMetadata` fields, such as `logo_uri` | `registration_params={"logo_uri": ...}` |
| `select_scopes` | [`OAuthSteps.select_scopes`](./oauth-customising.md#changing-a-step) |
| `generate_state` | `start_authorization(data=...)` |
| `validate_resource_url` | `ServerSettings(resource=...)` |
| A subclass of `OAuthClientProvider` | [A subclass of `OAuthSteps`](./oauth-customising.md#changing-a-step) |

### Before you deploy

- **Register your new redirect URI.** If you [registered your client by hand](./oauth.md#a-pre-registered-client), or publish a [Client ID Metadata Document](./oauth.md#a-client-id-metadata-document), add the new URI there. If you can't change the URI, see [A fixed redirect URI](./oauth.md#a-fixed-redirect-uri).
- **Pass your proxy and TLS settings.** OAuth requests now use a separate HTTP client. Configure it with `http_client_factory=lambda: httpx2.AsyncClient(...)`.
- **Catch [`OAuthError`](./oauth.md#handling-errors).** It replaces `OAuthFlowError`, and the `httpx2` exceptions that OAuth requests raised.
- **Reconnect after [`SessionNotFoundError`](./oauth.md#handling-errors).** With Dynamic Client Registration, signing in again can now change your client ID, for example to add a scope. That can end an open 2025-era session.
- **Check for `http://` URLs.** Except on a loopback address such as `localhost`, they need `allow_insecure_http=True` in `ServerSettings` or `ClientCredentialsAuth`. For an `http://` authorization server, also set `issuer`.
- **Try signing in to each MCP server.** The SDK refuses an authorization server that [doesn't advertise PKCE](./oauth-customising.md#servers-that-dont-advertise-pkce).

### Keeping users signed in

If you trust the MCP server and know which authorization server issued your saved tokens, you can copy them to the new store with **`set_tokens`**. Otherwise, for example if users add their own MCP servers, let them sign in again.

`migrate.py`:

```python
from mcp.client.auth import TokenStorage
from mcp.client.oauth import RegisteredClient, Tokens, UserAuth

ISSUER = "https://auth.example.com"


async def copy_tokens(storage: TokenStorage, auth: UserAuth) -> None:
    token, info = await storage.get_tokens(), await storage.get_client_info()
    if token is None or info is None:
        return
    if any(saved and saved.rstrip("/") != ISSUER.rstrip("/") for saved in (token.bound_issuer, info.issuer)):
        return

    discovery = await auth.discover()
    tokens = Tokens(
        access_token=token.access_token,
        refresh_token=token.refresh_token,
        scopes=tuple((token.scope or "").split()),
        authorization_server=discovery.authorization_server,
        resource=discovery.resource,
        client=RegisteredClient(
            kind="dynamic",
            issuer=ISSUER,
            client_id=info.client_id,
            client_secret=info.client_secret,
            token_endpoint_auth_method=info.token_endpoint_auth_method,
        ),
    )
    await auth.set_tokens(tokens, overwrite=False)
```

- Call `copy_tokens` once for each user and MCP server. To get `auth`, call `.for_server(url)` on your `BrowserAuth`, or `.auth(url, user_id=...)` on your `OAuthApp`.
- `ISSUER` is the authorization server that issued the tokens. Set it yourself instead of reading it from `discovery`, so that `set_tokens` raises `OAuthError` if the MCP server now uses a different one. The example skips tokens and clients that were saved with another issuer.
- The example is for a dynamically registered client. If your client is in `ServerSettings`, leave out `client`.
- `overwrite=False` keeps any tokens that are already in the new store.

A refresh token may work only once, so stop using the old provider before you copy its tokens, and delete the old copy afterwards.

### Recap

- Use `BrowserAuth` for one user, `OAuthApp` for many users, and `ClientCredentialsAuth` for a job or service.
- A web application catches `AuthorizationRequiredError` instead of waiting for the callback.
- Your redirect URI changes, so update it wherever you registered it.
- Users sign in once more, unless you copy their tokens with `set_tokens`.

## Notes

- Source: https://github.com/modelcontextprotocol/python-sdk/blob/v2.4.1/docs/client/oauth-migration.md (pinned to v2.4.1, retrieved 2026-12-23)
- Source: https://github.com/modelcontextprotocol/python-sdk/blob/v2.4.1/docs_src/oauth_migration/tutorial001.py (pinned to v2.4.1, retrieved 2026-12-23)
- Source: https://github.com/modelcontextprotocol/python-sdk/blob/v2.4.1/docs_src/oauth_migration/tutorial002.py (pinned to v2.4.1, retrieved 2026-12-23)
- Source: https://github.com/modelcontextprotocol/python-sdk/blob/v2.4.1/docs_src/oauth_migration/tutorial003.py (pinned to v2.4.1, retrieved 2026-12-23)
- Source: https://github.com/modelcontextprotocol/python-sdk/blob/v2.4.1/docs_src/oauth_migration/tutorial004.py (pinned to v2.4.1, retrieved 2026-12-23)
- Source: https://github.com/modelcontextprotocol/python-sdk/blob/v2.4.1/docs_src/oauth_migration/tutorial005.py (pinned to v2.4.1, retrieved 2026-12-23)
- Source: https://github.com/modelcontextprotocol/python-sdk/blob/v2.4.1/docs_src/oauth_migration/tutorial006.py (pinned to v2.4.1, retrieved 2026-12-23)
- Source: https://github.com/modelcontextprotocol/python-sdk/blob/v2.4.1/docs_src/oauth_migration/tutorial007.py (pinned to v2.4.1, retrieved 2026-12-23)
- Source: https://github.com/modelcontextprotocol/python-sdk/blob/v2.4.1/docs_src/oauth_migration/tutorial008.py (pinned to v2.4.1, retrieved 2026-12-23)
- Source: https://github.com/modelcontextprotocol/python-sdk/blob/v2.4.1/docs_src/oauth_migration/tutorial009.py (pinned to v2.4.1, retrieved 2026-12-23)

## Related

- [OAuth](./oauth.md)
- [Customising OAuth](./oauth-customising.md)
- [OAuth for many users](./oauth-many-users.md)
- [Identity assertion](./identity-assertion.md)
