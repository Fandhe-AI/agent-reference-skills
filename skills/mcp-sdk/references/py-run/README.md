# py-run

Python SDK v2 (`mcp`). This is not the TypeScript SDK (`@modelcontextprotocol/*`), and the MCP specification itself is covered by a separate skill.

| Name | Description | Path |
| --- | --- | --- |
| Add to an existing app | Mount the Streamable HTTP app in Starlette or FastAPI: lifespan, custom routes, CORS | [asgi.md](./asgi.md) |
| Deploy & scale | Host allowlist, `TransportSecuritySettings`, `requestState` keys across workers | [deploy.md](./deploy.md) |
| Authorization | Resource server with `TokenVerifier` and `AuthSettings`, protected resource metadata, scopes | [authorization.md](./authorization.md) |
| Serving legacy clients | Serve both protocol eras, legacy sessions, `stateless_http`, `event_store` | [legacy-clients.md](./legacy-clients.md) |
| OpenTelemetry | Built-in server spans, exporters, turning tracing off | [opentelemetry.md](./opentelemetry.md) |
