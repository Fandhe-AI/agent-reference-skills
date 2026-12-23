# py-handlers

Python SDK v2 (`mcp`). This is not the TypeScript SDK (`@modelcontextprotocol/*`), and the MCP specification itself is covered by a separate skill.

| Name | Description | Path |
| --- | --- | --- |
| The Context | `Context`: request, headers, progress, change notifications, reading resources | [context.md](./context.md) |
| Dependencies | `Resolve`, `Elicit`, `Sample`, `ListRoots` parameters the SDK fills in | [dependencies.md](./dependencies.md) |
| Lifespan | Startup and shutdown resources, `ctx.request_context.lifespan_context` | [lifespan.md](./lifespan.md) |
| Elicitation | Ask the user with a resolver, `ctx.elicit`, or `ctx.elicit_url` | [elicitation.md](./elicitation.md) |
| Multi-round-trip requests | `InputRequiredResult`, `request_state`, `RequestStateSecurity` | [multi-round-trip.md](./multi-round-trip.md) |
| Sampling and roots | Borrow the client model and workspace folders (deprecated capabilities) | [sampling-and-roots.md](./sampling-and-roots.md) |
| Progress | `ctx.report_progress` and `progress_callback=` | [progress.md](./progress.md) |
| Cancellation | What happens to handlers when the client cancels or disconnects | [cancellation.md](./cancellation.md) |
| Logging | Standard library logging, stderr, `log_level=` | [logging.md](./logging.md) |
| Subscriptions | `subscriptions/listen` streams, publish methods, `SubscriptionBus` across replicas | [subscriptions.md](./subscriptions.md) |
