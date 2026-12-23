# ts-advanced

TypeScript SDK v2 (`@modelcontextprotocol/*`). This is not the Python SDK (`mcp`), and the MCP specification itself is covered by a separate skill.

| Name | Description | Path |
| --- | --- | --- |
| Protocol versions | Legacy and modern eras, `versionNegotiation`, probe, behavior matrix | [protocol-versions.md](./protocol-versions.md) |
| Low-level Server | `Server` protocol layer, `setRequestHandler`, hand-written JSON Schema and validation, `mcp.server` | [low-level-server.md](./low-level-server.md) |
| Custom methods | Vendor-prefixed requests and notifications, `capabilities.extensions` | [custom-methods.md](./custom-methods.md) |
| Extensions | `ServerExtension` / `ClientExtension`, `ctx.use` middleware, `ctx.require` (experimental) | [extensions.md](./extensions.md) |
| Schema libraries | ArkType, Valibot, `fromJsonSchema`, `jsonSchemaValidator`, AJV / cf-worker | [schema-libraries.md](./schema-libraries.md) |
| Custom transports | `Transport` interface, `ReadBuffer`, `InMemoryTransport`, `requestSignal` | [custom-transports.md](./custom-transports.md) |
| Wire schemas | `@modelcontextprotocol/core` Zod schemas, `JSONRPCMessageSchema`, OAuth metadata | [wire-schemas.md](./wire-schemas.md) |
| Gateways and worker fleets | `connect({ prior })`, `PriorDiscovery`, cached discovery verdicts | [gateway.md](./gateway.md) |
| OpenTelemetry | `openTelemetry: true`, spans, `params._meta` trace context, duration metrics | [opentelemetry.md](./opentelemetry.md) |
| Testing | In-process `handler.fetch`, `InMemoryTransport.createLinkedPair`, stdio spawn | [testing.md](./testing.md) |
| Troubleshooting | Verbatim error messages: `ERA_NEGOTIATION_FAILED`, `TS2589`, `crypto is not defined`, SSE | [troubleshooting.md](./troubleshooting.md) |
