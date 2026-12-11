---
source: https://developers.cloudflare.com/agents/model-context-protocol/apis/client-api/
---

# MCP Client (addMcpServer / MCPClientManager)

Connect an Agent to external MCP servers to use their tools, resources, and prompts. The client uses `@modelcontextprotocol/client` and negotiates stateless or legacy behaviour automatically; it does not need `@modelcontextprotocol/sdk` or `@modelcontextprotocol/server`.

## Signature / Usage

```ts
import { Agent } from "agents";

export class MyAgent extends Agent {
	async onRequest(request: Request) {
		// Add an MCP server
		const result = await this.addMcpServer(
			"github",
			"https://mcp.github.com/mcp",
		);

		if (result.state === "authenticating") {
			// Server requires OAuth - redirect user to authorize
			return Response.redirect(result.authUrl);
		}

		// Server is ready - tools are now available
		const state = this.getMcpServers();
		console.log(`Connected! ${state.tools.length} tools available`);

		return new Response("MCP server connected");
	}
}
```

Connections persist in the Agent's SQL storage; all tools from a connected server become available automatically.

### addMcpServer

```ts
// HTTP transport (Streamable HTTP, SSE)
async addMcpServer(
  serverName: string,
  url: string,
  options?: {
    id?: string;
    callbackHost?: string;
    callbackPath?: string;
    agentsPrefix?: string;
    client?: McpClientOptions;
    transport?: {
      headers?: HeadersInit;
      type?: "sse" | "streamable-http" | "auto";
    };
    retry?: RetryOptions;
  }
): Promise<
  | { id: string; state: "authenticating"; authUrl: string }
  | { id: string; state: "ready" }
>

// RPC transport (Durable Object binding for an McpAgent)
async addMcpServer(
  serverName: string,
  binding: DurableObjectNamespace<McpAgent>,
  options?: { id?: string; props?: Record<string, unknown> }
): Promise<{ id: string; state: "ready" }>
```

### reconnectMcpServer

Connect a registered server again now, for example after it failed. It clears the recorded failure and any pending authorization link before it connects. Returns the same result as `addMcpServer()` (including a fresh `authUrl` when the user needs to authorize again); throws when the server is not registered or the attempt fails.

```ts
async reconnectMcpServer(id: string): Promise<
  | { id: string; state: "authenticating"; authUrl: string }
  | { id: string; state: "ready" }
>
```

Expose it to clients with a callable:

```ts
import { Agent, callable } from "agents";

export class MyAgent extends Agent<Env> {
	@callable()
	async reconnectServer(id: string) {
		return this.reconnectMcpServer(id);
	}
}
```

Handle authorization needed during a session (`callTool()`, `readResource()`, `getPrompt()`, and tools from `getAITools()` throw `MCPAuthorizationRequiredError`; import it and `MCPConnectionNotFoundError` from `agents/mcp/client`):

```ts
import { MCPAuthorizationRequiredError } from "agents/mcp/client";

try {
	return await this.mcp.callTool({ serverId, name: "deploy", arguments: {} });
} catch (error) {
	if (error instanceof MCPAuthorizationRequiredError) {
		return { needsAuthorization: true, authUrl: error.authUrl };
	}
	throw error;
}
```

### Other methods

```ts
async removeMcpServer(id: string): Promise<void>
getMcpServers(): MCPServersState
this.mcp.configureOAuthCallback(options: {
  successRedirect?: string;
  errorRedirect?: string;
  customHandler?: () => Response | Promise<Response>;
}): void
this.mcp.configureElicitationHandlers(handlers?: {
  form?: (request: ElicitRequest, serverId: string, signal?: AbortSignal) => Promise<ElicitResult>;
  url?: (request: ElicitRequest, serverId: string, signal?: AbortSignal) => Promise<ElicitResult>;
}): void
```

```ts
type MCPServersState = {
	servers: Record<
		string,
		{
			name: string;
			server_url: string;
			auth_url: string | null;
			state: "authenticating" | "connecting" | "connected" | "discovering" | "ready" | "failed";
			capabilities: ServerCapabilities | null;
			instructions: string | null;
			error: string | null;
		}
	>;
	tools: Array<Tool & { serverId: string }>;
	prompts: Array<Prompt & { serverId: string }>;
	resources: Array<Resource & { serverId: string }>;
	resourceTemplates: Array<ResourceTemplate & { serverId: string }>;
};
```

### MCPClientManager (`this.mcp`)

Step-by-step connection:

```ts
const id = "my-server";
await this.mcp.registerServer(id, {
	url: "https://mcp.example.com/mcp",
	name: "My Server",
	callbackUrl: "https://my-worker.workers.dev/agents/my-agent/default/callback",
	transport: { type: "auto" },
});

const connectResult = await this.mcp.connectToServer(id);
if (connectResult.state === "failed") {
	console.error("Connection failed:", connectResult.error);
	return;
}
if (connectResult.state === "authenticating") {
	console.log("OAuth required:", connectResult.authUrl);
	return;
}
if (connectResult.state === "connected") {
	const discoverResult = await this.mcp.discoverIfConnected(id);
	if (!discoverResult?.success) {
		console.error("Discovery failed:", discoverResult?.error);
	}
}
```

| Method | Signature | Purpose |
|--------|-----------|---------|
| `registerServer` | `(id, { url, name, callbackUrl, client?, transport? }) => Promise<string>` | Register without connecting |
| `connectToServer` | `(id) => Promise<MCPConnectionResult>` | `failed` / `authenticating` / `connected` |
| `discoverIfConnected` | `(serverId, { timeoutMs? }?) => Promise<MCPDiscoverResult \| undefined>` | Discover capabilities; moves `connected` to `ready` |
| `waitForConnections` | `({ timeout? }?) => Promise<void>` | Wait for in-flight connection and discovery after hibernation |
| `closeConnection` | `(id) => Promise<void>` | Close one connection, keep registration |
| `closeAllConnections` | `() => Promise<void>` | Close all, keep registrations |
| `listTools` | `(filter?) => Array<Tool & { serverId }>` | Raw catalog, no schema conversion |
| `getAITools` | `(filter?) => ToolSet` | AI SDK tools, namespaced by server ID |
| `onServerStateChanged` | `(listener) => disposable` | Subscribe to state changes |

`MCPServerFilter` (from `agents/mcp/client`) AND-combines `serverId`, `serverName`, `state`; it also applies to `listPrompts()`, `listResources()`, `listResourceTemplates()`:

```ts
const githubTools = this.mcp.getAITools({ serverId: "github" });
const readyTools = this.mcp.getAITools({ state: "ready" });
```

AI SDK use:

Adapted (not in the official docs): `stopWhen: stepCountIs(5)` is added; without it the AI SDK stops after one step, so the model never sees the tool results it requested. See Notes.

```ts
import { generateText, stepCountIs } from "ai";
import { createAI } from "agents/models/ai-sdk";

const ai = createAI({ binding: this.env.AI });
const response = await generateText({
	model: ai("@cf/zai-org/glm-4.7-flash"),
	prompt: "What's the weather in San Francisco?",
	tools: this.mcp.getAITools(),
	stopWhen: stepCountIs(5),
});
```

### Elicitation

Register handlers per mode in `onStart()`. Actions are `accept`, `decline`, `cancel`; include `content` only for accepted form responses.

```ts
this.mcp.configureElicitationHandlers({
	form: async (request) => {
		const content = await showFormToUser(request.params.requestedSchema);
		return content ? { action: "accept", content } : { action: "cancel" };
	},
});
```

To answer from a browser, broadcast the request and resolve a pending promise from a `@callable()` method with a timeout shorter than the 60 s MCP request default (the official example uses 55 s):

```ts
import { Agent, callable } from "agents";
import type { ElicitRequest, ElicitResult } from "agents/mcp/client";

type PendingResolver = {
	resolve: (result: ElicitResult) => void;
	timeout: ReturnType<typeof setTimeout>;
};

class MyAgent extends Agent<Env> {
	private pendingElicitations = new Map<string, PendingResolver>();

	onStart() {
		this.mcp.configureElicitationHandlers({
			form: (request, serverId) => this.forward(request, serverId),
			url: (request, serverId) => this.forward(request, serverId),
		});
	}

	private forward(request: ElicitRequest, serverId: string): Promise<ElicitResult> {
		const id = crypto.randomUUID();
		const result = new Promise<ElicitResult>((resolve) => {
			const timeout = setTimeout(() => {
				if (this.pendingElicitations.delete(id)) resolve({ action: "cancel" });
			}, 55_000);
			this.pendingElicitations.set(id, { resolve, timeout });
		});
		this.broadcast(
			JSON.stringify({ type: "mcp-elicitation", id, serverId, params: request.params }),
		);
		return result;
	}

	@callable()
	respondToElicitation(id: string, result: ElicitResult) {
		const pending = this.pendingElicitations.get(id);
		if (!pending) return;
		this.pendingElicitations.delete(id);
		clearTimeout(pending.timeout);
		pending.resolve(result);
	}
}
```

### Error handling

```ts
import { isUnauthorized, isTransportNotImplemented } from "agents";

try {
	await this.addMcpServer("Server", "https://mcp.example.com/mcp");
} catch (error) {
	if (isUnauthorized(error)) {
		return new Response("Authentication required", { status: 401 });
	} else if (isTransportNotImplemented(error)) {
		return new Response("Transport not supported", { status: 400 });
	}
	throw error;
}
```

## Options / Props

`addMcpServer` options (HTTP transport):

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `id` | `string` | generated `nanoid(8)` | Stable caller-supplied ID; normalized with `normalizeServerId` (`"GitHub MCP!"` becomes `"github-mcp"`); tools surface as `tool_<id>_<name>`; an existing auto-ID registration migrates transparently; throws only if the ID belongs to a different `(name, url)` |
| `callbackHost` | `string` | derived from the incoming request or WebSocket URI | Host for the OAuth callback; needed mainly for custom domains |
| `callbackPath` | `string` | `/agents/{class}/{name}/callback` | Custom callback path; required when `sendIdentityOnConnect` is `false`; you must route it to the instance with `getAgentByName` |
| `agentsPrefix` | `string` | `"agents"` | Callback path prefix; ignored with `callbackPath` |
| `client` | `McpClientOptions` | — | Supported subset from `@modelcontextprotocol/client`; `client.capabilities.elicitation` narrows advertised modes |
| `transport.headers` | `HeadersInit` | — | Custom HTTP headers (for example bearer tokens); sent with every request including the SSE stream, stored with the server (so a restored connection sends them too) as plain text in the Durable Object's SQLite storage |
| `transport.type` | `"auto" \| "streamable-http" \| "sse"` | `"auto"` | Transport (`sse` is legacy) |
| `retry` | `RetryOptions` | 3 attempts, 500 ms base delay, 5 s max delay | How many quick attempts a connection makes before the server counts as failed; persisted and used for every attempt: on add, on restore after hibernation, after OAuth completes, and on `reconnectMcpServer()` |

RPC transport options: `id` (as above) and `props` (`Record<string, unknown>`, default —; read as `this.props` in the `McpAgent`).

## Notes

- Source inconsistency: the official signature block for `registerServer()` lists `clientOptions?` / `transportOptions?`, while the examples on the same page and the `MCPClientManager` reference (runtime category) pass `client` / `transport`. The table follows the examples and the manager reference (`client?`, `transport?`).
- Corrected from the official docs: the example omitted `stopWhen`, and AI SDK `generateText` / `streamText` stop after a single step by default, so a tool call is executed but no answer is generated from its result; `stopWhen: stepCountIs(5)` (an example limit) lets the model continue after tool results.
- Idempotent when name and normalized URL both match an existing connection (safe in `onStart()`); a server that is `failed` throws its recorded error (naming `reconnectMcpServer()`) instead of retrying, `authenticating` returns the link it waits on, and one still connecting (for example being restored after wake) waits for that attempt. A link that expired is replaced. Pass a stable `id`. Same name with a different URL creates a second connection; call `removeMcpServer(oldId)` first to replace. The `authenticating` state also covers servers that accept the MCP handshake without a token but require one to list tools, prompts, or resources.
- Failures and reconnecting: each connection makes a few quick attempts with the server's `retry` options; if all fail the server is `failed` with the error recorded, nothing retries it on a timer, and later wakes show the same `failed` state without contacting the server until something calls `reconnectMcpServer(id)` or `this.mcp.connectToServer()`. A server that was not failed when the agent woke is reconnected in the background with the same quick attempts (HTTP and RPC connections are restored in the background, so startup never waits on an MCP server; call `waitForConnections()` for the restored tools). These refused-authorization failures skip the quick attempts and mark the server `failed` with `Authorization was refused: ...` (a callback where the user denied access, or whose code could not be exchanged, is recorded the same way): `401` when the agent cannot ask the user (for example a revoked static token in `transport.headers`, or no OAuth callback configured; when it can ask the server moves to `authenticating` with a new link); `403` (a `403` with `error="insufficient_scope"` still starts a step-up first); an authorization server OAuth error such as `invalid_target`, `invalid_scope`, `access_denied` (an expired or revoked refresh token, `invalid_grant`, starts a new authorization; `server_error` and `temporarily_unavailable` count as an outage); dynamic client registration rejected with a `4xx` other than `429`; and a `401` right after the user completed an authorization (that link is never shown again).
- A server waiting for authorization keeps its link across wakes until the user completes it or you call `reconnectMcpServer(id)`; the default OAuth provider accepts a callback for 10 minutes, and a callback for a link that no longer works reports the error while the server keeps waiting. If a callback already redeemed the link and the agent restarted before it finished, the agent reconnects with the saved tokens.
- Re-authorization during a session: a request can need authorization again after `ready` (`403 insufficient_scope`, or a `401` whose token refresh fails). `callTool()`, `readResource()`, `getPrompt()` (and `getAITools()` tool `execute`) throw `MCPAuthorizationRequiredError` (extends the MCP SDK's `UnauthorizedError`, so existing `instanceof UnauthorizedError` checks still match); the server moves to `authenticating` and its `auth_url` is saved, so clients see the link through `getMcpServers()`. Send the user to `error.authUrl`; the normal OAuth callback completes the flow, then retry. Scope step-up keeps the current grant (if the user declines the server goes back to `ready` on that grant); a refused refresh leaves no grant, every request throws with the same link, and a declined sign-in marks the server `failed`; a request to a server awaiting its first authorization throws with the link it waits on. If no usable link was produced (for example a custom OAuth provider does not put a fresh `state` in each authorization URL, or a callback for this server is already being processed) a plain `UnauthorizedError` is thrown. A call for a `serverId` with no connection (never registered, removed, or still being restored) throws `MCPConnectionNotFoundError`. Limited as the MCP authorization specification asks: after three completed authorizations for the same scopes within an hour the next challenge produces no link, the server moves to `failed` naming the scopes, the request throws `UnauthorizedError`, and it stays failed until `reconnectMcpServer(id)`.
- On a standalone `MCPClientManager`, `this.mcp.connectToServer()` is the explicit retry (clears a recorded failure and the step-up budget before it connects); on an `Agent` use `reconnectMcpServer(id)`. `waitForConnections()` applies to HTTP and RPC servers alike.
- Managing servers: add servers with a stable `id` from a callable the user triggers or from `onStart()`; render each from `getMcpServers()` or `onMcpUpdate` in `useAgent` (send the user to `auth_url` while `authenticating`, show `error` with a Reconnect button that calls your `reconnectMcpServer` callable while `failed`); catch `MCPAuthorizationRequiredError` and give the user `error.authUrl`.
- URL security (rewritten at the 2026-12-09 pin): the client checks every request it sends with the same rules (MCP messages, the SSE stream, OAuth discovery and token requests, and each redirect it follows, up to 20). It refuses URLs that are not `http` or `https` or that carry a username or password; private and reserved IPv4 ranges `0.0.0.0/8`, `10.0.0.0/8`, `100.64.0.0/10`, `169.254.0.0/16` (including cloud metadata), `172.16.0.0/12`, `192.0.0.0/24`, `192.168.0.0/16`, `198.18.0.0/15`, `224.0.0.0/3`; the same ranges written as IPv6 (IPv4-mapped, NAT64 `64:ff9b::/96`, 6to4 `2002::/16`; IPv4-compatible `::/96` always refused); IPv6 `::`, `fc00::/7`, `fe80::/10`, `fec0::/10`, `ff00::/8`; and names ending in `.internal`. Loopback is allowed for local development (`localhost`, names ending in `.localhost`, `127.0.0.0/8`, `[::1]`). A refused URL throws an error whose message starts with `Blocked URL:`. The check reads the URL only and does not resolve DNS; deployed Workers cannot reach private networks, so it matters most in local development and other runtimes.
- OAuth callback is matched by the `state` query parameter (`{serverId}:{stateValue}`), not the path. OAuth tokens are stored in SQLite. With `sendIdentityOnConnect: false` (`static options`) the default callback URL would leak the instance name, so set `callbackPath` and route it yourself.
- Custom headers: keep bearer tokens and `CF-Access-Client-Secret` values in Worker secrets (`this.env`), never hard-coded.
- RPC transport connects only to the deprecated `McpAgent`, has no OAuth flow, and is restored after hibernation; import `RPCClientTransport` and `RPC_DO_PREFIX` from `agents/mcp/client`, not `agents/mcp`.
- Custom OAuth: override `createMcpOAuthProvider(callbackUrl)` returning an `AgentMcpOAuthProvider` (for pre-registered client credentials; read `client_id`/`client_secret` from `this.env`), or pass your own storage adapter to `DurableObjectOAuthClientProvider(storage, this.name, callbackUrl)`. The default provider uses Dynamic Client Registration.
- Form-mode elicitation is for non-sensitive input only; never request passwords, API keys, tokens, or payment credentials. URL mode: show the server, host, and full URL, get consent, open outside the model's view, never prefetch, treat the URL as untrusted, expect HTTPS in production; `accept` means consent to open, not completion.
- `respondToElicitation` is `@callable()`, so any connected client can answer a pending elicitation. Authenticate connections (see the routing-authentication reference) and, if several users share an instance, record the connection that should answer and reject others. Likewise, `addMcpServer()` with a caller-supplied URL in a public `onRequest` handler is an SSRF/credential-forwarding risk: allowlist server URLs and never forward client credentials in `transport.headers`.
- Do not advertise a mode without a handler. `callTool(params, resultSchema, options)` is deprecated; prefer `callTool(params, options)`. `getAITools()` converts schemas to Zod; use `listTools()` for plain discovery.
- Fragments: the step-by-step and elicitation snippets are method-body fragments: they use `this.mcp` inside an Agent subclass method, `return` outside a function wrapper, and an undefined `showFormToUser` helper you must supply.
- Distance lines: this is a Cloudflare Agent acting as MCP client. Claude Code as client is anthropic-claude-code-extend; Claude API MCP connector is anthropic-api-tools-mcp; OpenAI Agents SDK MCP is openai-agents; the protocol is mcp-spec; ChatGPT MCP apps are openai-apps-sdk.
- Source: https://developers.cloudflare.com/agents/model-context-protocol/apis/client-api/ (cloudflare-docs commit 9849621, retrieved 2026-12-09)

## Related

- [Connect to an MCP server](./connect-mcp-client.md)
- [Handle OAuth with MCP servers](./oauth-mcp-client.md)
- [createMcpHandler API](./handler-api.md)
- [Migrate to MCP SDK v2](./migrate-to-mcp-sdk-v2.md)
- [McpAgent (deprecated)](./agent-api.md)
