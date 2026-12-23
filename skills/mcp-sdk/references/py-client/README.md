# py-client

Python SDK v2 (`mcp`). This is not the TypeScript SDK (`@modelcontextprotocol/*`), and the MCP specification itself is covered by a separate skill.

| Name | Description | Path |
| --- | --- | --- |
| The Client | `Client`: connect, call tools, read resources, get prompts | [overview.md](./overview.md) |
| Client transports | In-process, Streamable HTTP, stdio and SSE transports, headers, redirects | [transports.md](./transports.md) |
| OAuth | `BrowserAuth` and `BearerAuth` from `mcp.client.oauth` | [oauth.md](./oauth.md) |
| OAuth for many users | `OAuthApp` for web applications with many users | [oauth-many-users.md](./oauth-many-users.md) |
| Customising OAuth | Issuers, scopes, client registration and other OAuth settings | [oauth-customising.md](./oauth-customising.md) |
| Migrating from OAuthClientProvider | Move from `OAuthClientProvider` to `mcp.client.oauth` | [oauth-migration.md](./oauth-migration.md) |
| OAuthClientProvider | `OAuthClientProvider` and the other deprecated `mcp.client.auth` providers | [oauth-clients.md](./oauth-clients.md) |
| Identity assertion | Enterprise sign-in with an ID-JAG (`jwt_bearer` grant) | [identity-assertion.md](./identity-assertion.md) |
| Client callbacks | Answer elicitation, sampling and roots requests, `message_handler` | [callbacks.md](./callbacks.md) |
| Subscriptions | `client.listen()` for change notifications, re-listening | [subscriptions.md](./subscriptions.md) |
| Caching hints | `ttlMs` and `cacheScope` hints, the client cache | [caching.md](./caching.md) |
| Client middleware | Wrap outgoing requests and notifications: log, approve, retry | [middleware.md](./middleware.md) |
| Session groups | `ClientSessionGroup`: several servers, one tool list | [session-groups.md](./session-groups.md) |
