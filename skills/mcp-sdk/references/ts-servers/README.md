# ts-servers

TypeScript SDK v2 (`@modelcontextprotocol/*`). This is not the Python SDK (`mcp`), and the MCP specification itself is covered by a separate skill.

| Name | Description | Path |
| --- | --- | --- |
| Tools | `registerTool`, input and output schemas, structured content, annotations | [tools.md](./tools.md) |
| Resources | `registerResource`, resource templates, path safety, subscriptions | [resources.md](./resources.md) |
| Skills | Serve skills with `loadSkills`, `SkillsExtension`, `SkillSource` | [skills.md](./skills.md) |
| Events | `EventsExtension`, `registerEvent`, emit, serve, end subscriptions, limits | [events.md](./events.md) |
| Events over webhooks | Webhook delivery, sharing subscriptions across replicas, serverless hosts | [events-webhooks.md](./events-webhooks.md) |
| Prompts | `registerPrompt`, arguments, messages with images and embedded resources | [prompts.md](./prompts.md) |
| Completion | `completable` arguments and resource template variable completion | [completion.md](./completion.md) |
| Logging, progress, and cancellation | Progress notifications, MCP logging (deprecated), `ctx.mcpReq.signal` | [logging-progress-cancellation.md](./logging-progress-cancellation.md) |
| Elicitation | Form and URL mode user input with `ctx.mcpReq.elicitInput` | [elicitation.md](./elicitation.md) |
| Sampling | `ctx.mcpReq.requestSampling` (deprecated) and the direct provider replacement | [sampling.md](./sampling.md) |
| input_required | Multi-round-trip input with `inputRequired` and signed `requestState` | [input-required.md](./input-required.md) |
| Tasks (extension) | `TasksExtension`, `TaskStore`, long-running tool calls (experimental) | [tasks.md](./tasks.md) |
| Notifications | List-changed and resource-updated notifications, event bus | [notifications.md](./notifications.md) |
| Errors | Tool errors vs `ProtocolError`, `ProtocolErrorCode` | [errors.md](./errors.md) |
