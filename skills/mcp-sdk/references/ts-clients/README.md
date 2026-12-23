# ts-clients

TypeScript SDK v2 (`@modelcontextprotocol/*`). This is not the Python SDK (`mcp`), and the MCP specification itself is covered by a separate skill.

| Name | Description | Path |
| --- | --- | --- |
| Connect to a server | `Client`, Streamable HTTP and stdio transports, SSE fallback, disconnect | [connect.md](./connect.md) |
| Call tools, read resources, get prompts | Tools, resources, prompts, completion, pagination, progress, ping | [calling.md](./calling.md) |
| Handle requests from the server | Elicitation and sampling handlers, `inputRequired` limits | [server-requests.md](./server-requests.md) |
| Provide roots | `roots/list` handler and change notification (deprecated) | [roots.md](./roots.md) |
| Subscribe to changes | `listen()` streams, `listChanged` option, legacy resource subscribe | [subscriptions.md](./subscriptions.md) |
| Tasks (extension) | `TasksClientExtension`, `callTool`, `waitFor` (experimental) | [tasks.md](./tasks.md) |
| Authenticate a user with OAuth | `OAuthClientProvider`, authorization code flow, issuer mismatch, resource indicator | [oauth.md](./oauth.md) |
| Authenticate without a user | Client credentials, private key JWT, cross-app access, bearer token | [machine-auth.md](./machine-auth.md) |
| Compose client middleware | `createMiddleware`, `applyMiddlewares`, `withLogging`, `withOAuth` | [middleware.md](./middleware.md) |
| Cache responses | Response cache, `cacheHints`, `cacheMode`, `cachePartition` | [caching.md](./caching.md) |
| Skills | `SkillsClient`: list, verify and read skills | [skills.md](./skills.md) |
| Events | `EventsClientExtension`, subscribe, cursor, webhook delivery (experimental) | [events.md](./events.md) |
