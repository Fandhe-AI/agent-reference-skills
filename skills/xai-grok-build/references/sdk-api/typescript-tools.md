---
source: https://docs.grok.com/build/agents-window/sdk/typescript
---

# TypeScript SDK: Restricting the Toolset and Custom Tools

`tools` / `disallowedTools` restrict built-in tools; `local.customTools` exposes your own functions to the agent as an MCP server named `custom-user-tools`.

## Signature / Usage

```typescript
// Read-only agent: only these tools are offered.
const reader = await Agent.create({
  apiKey: process.env.CURSOR_API_KEY!,
  model: { id: "composer-2.5" },
  tools: ["read", "grep", "glob", "ls"],
  local: { cwd: process.cwd() },
});

// Everything except shell access.
const noShell = await Agent.create({
  apiKey: process.env.CURSOR_API_KEY!,
  model: { id: "composer-2.5" },
  disallowedTools: ["shell"],
  local: { cwd: process.cwd() },
});
```

### Custom tools

```typescript
const agent = await Agent.create({
  apiKey: process.env.CURSOR_API_KEY!,
  model: { id: "composer-2.5" },
  local: {
    cwd: process.cwd(),
    customTools: {
      get_deployment_status: {
        description: "Look up the current deployment status for a service.",
        inputSchema: {
          type: "object",
          properties: {
            service: { type: "string", description: "Service name" },
          },
          required: ["service"],
        },
        async execute({ service }) {
          const res = await fetch(`https://deploys.internal/api/${service}`);
          const body = await res.json();
          return `Service ${service} is ${body.status} (build ${body.build}).`;
        },
      },
    },
  },
});

await agent.send("Is the checkout service deployed yet?").then((r) => r.wait());
```

```typescript
await agent.send("Roll forward if the canary is healthy", {
  local: {
    customTools: {
      promote_canary: {
        description: "Promote the current canary build to production.",
        async execute() {
          await promoteCanary();
          return { content: [{ type: "text", text: "Promoted." }] };
        },
      },
    },
  },
});
```

### Tool definition

```typescript
interface SDKCustomTool {
  description?: string;
  inputSchema?: Record<string, SDKJsonValue>;
  outputSchema?: Record<string, SDKJsonValue>;
  annotations?: SDKToolAnnotations;
  execute: (
    args: Record<string, SDKJsonValue>,
    context: SDKCustomToolContext
  ) => SDKCustomToolResult | Promise<SDKCustomToolResult>;
}

interface SDKToolAnnotations {
  title?: string;
  readOnlyHint?: boolean;
  destructiveHint?: boolean;
  idempotentHint?: boolean;
  openWorldHint?: boolean;
}

interface SDKCustomToolContext {
  toolCallId?: string;
  sessionId?: string;
}
```

### Tool results

```typescript
type SDKCustomToolResult =
  | string
  | SDKJsonValue
  | {
      content: SDKCustomToolContent[];
      isError?: boolean;
      structuredContent?: Record<string, SDKJsonValue>;
    };

type SDKCustomToolContent =
  | { type: "text"; text: string }
  | { type: "image"; data: string; mimeType?: string };
```

## Options / Props

| Field | Description |
| :--- | :--- |
| `description` | Shown to the model so it knows when to call the tool. Defaults to an empty string. |
| `inputSchema` | JSON Schema for the arguments. Defaults to an open object that accepts any properties. |
| `outputSchema` | JSON Schema for the tool's structured result, advertised to the model as the MCP `Tool.outputSchema`. Results are not validated against it. |
| `annotations` | MCP tool annotations (`title`, `readOnlyHint`, `destructiveHint`, `idempotentHint`, `openWorldHint`) passed through to the model. Descriptive hints only; nothing in the SDK enforces them. |
| `execute` | Your callback. Receives the parsed `args` and a `context` with the `toolCallId` and the `sessionId` of the local session that called the tool. Each subagent gets its own `sessionId`. Runs in your process, so it can reach anything your code can. |

## Notes

- `tools` allowlists the built-in tools offered to the model; `disallowedTools` removes tools and keeps the rest, including tools added to the platform after your SDK version was released. Both are local agents only for now, and neither persists on the agent: pass them again on `Agent.resume()`.
- `tools: undefined` (default) offers the standard toolset for the selected model; `tools: []` offers no built-in tools, so the model can only respond with text.
- Both fields accept the `ToolName` union: public names (`"read"`, `"edit"`, `"task"`, `"webSearch"`, ...), the capability groups `"shell"` and `"mcp"`, and raw proto tool names. Unknown names throw a `ConfigurationError` at `Agent.create()` / `Agent.resume()`.
- Deny wins: a tool must be in `tools` (when set) and not in `disallowedTools` to be offered. Disallowing `"mcp"` also removes custom tools. Disallowing `"task"` prevents subagents.
- Custom tools are registered as an MCP server named `custom-user-tools`. Deny rules and sandbox limits still apply, but custom tools skip interactive approval, so sandboxed and auto-review runs call them without prompting. They reach subagents (including nested ones) too.
- Custom tools are local agents only. Cloud agents ignore `local.customTools` at creation and throw a `ConfigurationError` when you pass it on `send()`.
- Set custom tools once on `Agent.create()` for every run, or pass `local.customTools` on a single `agent.send()` to replace them for that run. The map key is the tool name the model calls.
- `execute` can return a plain string, any JSON value (objects also populate `structuredContent`), or the envelope (mix text and base64 image `content`, `isError: true` to report a failure). Throwing from `execute` is reported back to the agent as a tool error.
- Source: https://docs.grok.com/build/agents-window/sdk/typescript (retrieved 2026-12-07)

## Related

- [MCP servers and subagents](./typescript-mcp-subagents.md)
- [Sandbox, auto-review and hooks](./typescript-safety.md)
