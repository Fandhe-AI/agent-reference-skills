---
source: https://developers.cloudflare.com/agents/harnesses/think/tools/
---

# Think tools

Think provides workspace file tools on every turn plus integration points for custom tools, approvals, MCP tools, web fetches, code execution, the browser tool, and dynamic extensions. Every Think agent is connected to a workspace (see "Connect a workspace" in Notes).

## Signature / Usage

Adapted (not in the official docs): the city is URL-encoded via `URL.searchParams`, the API key must be configured, and errors are surfaced; the original interpolated the raw model-supplied city into the URL. See Notes.

```ts
import { Think } from "@cloudflare/think";
import { tool } from "ai";
import type { ToolSet } from "ai";
import { z } from "zod";

export class MyAgent extends Think<Env> {
	getTools(): ToolSet {
		return {
			getWeather: tool({
				description: "Get the current weather for a city",
				inputSchema: z.object({
					city: z.string().describe("City name"),
				}),
				execute: async ({ city }) => {
					if (!this.env.WEATHER_KEY) throw new Error("WEATHER_KEY is not set");
					const url = new URL("https://api.weather.com/v1/current");
					url.searchParams.set("q", city);
					url.searchParams.set("key", this.env.WEATHER_KEY);
					const res = await fetch(url);
					if (!res.ok) throw new Error(`Weather API error: ${res.status}`);
					return res.json();
				},
			}),
		};
	}
}
```

## Options / Props

### Tool merge order (later sources override earlier on name collision)

| Name | Type | Default | Description |
|------|------|---------|-------------|
| 1. Workspace tools | built-in | — | `read`, `ls`, `find`, `grep`, `write`, `edit`, `delete`, plus `exec` and `publish` when configured. |
| 2. `getTools()` | custom | — | Your server-side tools. |
| 3. Extension tools | dynamic | — | Prefixed by extension name (`math` + `add` = `math_add`). |
| 4. Context tools | from `configureContext()` and `configureSession()` | — | `set_context`, `search_context` (think-context.md). |
| 5. Skill tools | from `getSkills()` | — | `activate_skill`, `read_skill_resource`, `run_skill_script`. |
| 6. MCP tools | from MCP servers | `includeMcpTools: true` | Connected MCP server tools. |
| 7. Client tools | from the browser | — | See think-client-tools.md. |
| 8. `beforeTurn` tools | `tools` returned from `beforeTurn` | — | For that turn, from `@cloudflare/think` 0.25.1 (not advised, see Notes). |

### Built-in workspace tools (`this.workspace`, a `Workspace` from `@cloudflare/computer` in DO SQLite)

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `read` | tool | — | Read text with line and byte paging; pass images and PDFs to multimodal models. |
| `ls` | tool | — | List files/directories with pagination. |
| `find` | tool | — | Find files matching a glob. |
| `grep` | tool | — | Search contents by regex or fixed string. |
| `write` | tool | — | Write a file (creates parent directories). |
| `edit` | tool | — | Exact text replacements, falling back to whitespace-tolerant search. |
| `delete` | tool | — | Delete a file or directory. |
| `exec` | tool | — | Run a command or module on one of the Workspace's execution backends. |
| `publish` | tool | — | Share a workspace file through a presigned URL, when the Workspace has assets. |

### Fetch tool (`fetchTools`, off by default)

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `fetch_url` | tool | — | Added when you set a public `allowlist`; read-only `GET`. |
| `fetch_<name>` | tool | — | One per entry in `bindings` (for example `fetch_docsApi` for a service binding), each with its own path `allowlist` and fixed `headers` the model cannot see or change. |
| `maxBytes` / `maxModelChars` | numbers | — | `maxBytes` caps the download; `maxModelChars` truncates the text the model sees. |
| `response: "workspace"` / `spillToWorkspace: true` | — | — | Write large or binary bodies to a workspace file under `/workspace/fetched/` instead of the transcript. |
| `modelHeaderAllowlist` | `string[]` | `accept`, `accept-language`, `range` | Headers the model may set. |

### Browser tool (`browserTool` from `agents/browser/ai-sdk`, experimental)

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `browserTool({ browser, loader })` | tool | — | A persistent browser the model drives with the Chrome DevTools Protocol (CDP); tabs, cookies, and logins carry over between turns. |
| `new Browser({ provider })` | `Browser` | — | Install on the agent's Lifecycle with `this.lifecycle.use(this.browser)`; `provider` such as `browserRun(this.env.BROWSER)`. |

## Notes

- Computer 0.10: Think 0.24 and later need `@cloudflare/computer` 0.10; upgrade both together. The JavaScript backend is `CodemodeBackend` from `@cloudflare/computer/backends/codemode` (replacing `WorkerJavaScriptBackend` from `@cloudflare/computer/backends/worker-javascript`), and host modules use the `codemode:` prefix instead of `ws:` (for example `codemode:tools` and `codemode:git`). The `filesystem.md` page in the tools category of this skill uses the same names.
- Connect a workspace: every Think agent is connected to a workspace. `this.workspace` is a `Workspace` from Cloudflare Computer (`@cloudflare/computer`), stored in the Durable Object's SQLite database. The default workspace is a filesystem with no execution backend; override `workspace` to add a backend for `exec`, git, or read-only mounts. Think gives the model the built-in workspace tools on every turn, stores media that has aged out of the conversation under `/workspace/attachments/evicted/` (think-sessions.md), and stores large fetch-tool responses under `/workspace/fetched/`.
- Fetch tool: read-only (`GET` only; for changes use an action with approval), allowlisted (every request must match the allowlist after URL normalization; `fetch_url` blocks private, loopback, link-local, and `*.internal` targets even if the allowlist allows them), bounded, header-safe (the model sets only `modelHeaderAllowlist` headers), and redirect-safe (a redirect is followed only when the final URL is still allowlisted; binding targets never follow cross-origin redirects). In an allowlist a bare origin such as `https://example.com` matches that origin and every path under it; `**` matches any characters including `/`, `*` matches any character except `/`; matching ignores the query string and fragment. Results are values, not exceptions: a failed request returns `{ ok: false, code, message }` with `code` one of `disallowed_url`, `disallowed_redirect`, `timeout`, `aborted`, `non_2xx`, `unsupported_content_type`, `invalid_json`, `too_large`, or `request_failed`. For an allowlist that changes per tenant or per turn, call `createFetchTools()` from `@cloudflare/think/tools/fetch` in `getTools()` (same options, runs every turn). To block or replace a fetch for one call use `beforeToolCall`; for a stateless fetch tool that works with any AI SDK agent see the web-fetch page in the tools category.
- Per-turn tool overrides: tools returned in `tools` from `beforeTurn` reach the model in `@cloudflare/think` 0.25.1 and later (Agents SDK v0.35.1; 0.25.1 requires `agents` `>=0.35.1`); in 0.25.0 they are listed in the system prompt but not offered to the model. Not advised: keep the model's tools the same on every turn, because providers cache a prompt by its prefix and the tool definitions are part of that prefix, so a changing tool list misses the cache. To reach tools that change, give the model one fixed tool-search tool and have `beforeTurn` supply the catalog it searches, or let the model call the tools from code with `exec` on a codemode backend. For the tool-search pattern see the `think-tool-search` example (https://github.com/cloudflare/agents/tree/main/examples/think-tool-search): the model always receives the same two tools (`search_tools`, `call_tool`) while `beforeTurn` replaces the catalog they search and returns `{ activeTools: ["search_tools", "call_tool"] }`; because it uses only `activeTools`, it does not depend on the 0.25.1 fix.
- Browser tool (experimental): built on the `Browser` capability from `agents/browser`, whose API may change in any release. It needs a Browser Run binding, a Worker Loader binding, and `@cloudflare/codemode` installed. `createBrowserTools()` and `createQuickActionTools()` from `@cloudflare/think/tools/browser` are deprecated: they keep working but will not change. To read a page without a browser, use the fetch tool. For browser behavior, internal hostnames, Live View, and recording see the "Browse the web" page in the tools category.
- Extension network permissions: `permissions.network` lists the hosts an extension may fetch (`api.example.com` matches that host only, `*.example.com` its subdomains; an empty list, or none, means no network access). To enforce the list, re-export `HostBridgeLoopback` from your Worker entry with `export { HostBridgeLoopback } from "@cloudflare/think/extensions";`; every request the extension makes then goes through it, and a request to an unlisted host or a private or local address gets a `403`. Without the re-export, the list is not enforced: an extension with any host listed can reach every host, and Think logs a warning.
- Source: https://developers.cloudflare.com/agents/harnesses/think/tools/ (cloudflare-docs production 548ef49a0, fetched 2026-12-23); changed passages follow cloudflare-docs production f49b5fc50, fetched 2026-12-26
- Paths are absolute; Computer's tools treat `/workspace` as working root. Return a tool with the same name from `getTools()` to replace a built-in; hide tools for a turn with `activeTools` from `beforeTurn`.
- Adapted from the official docs: the weather example interpolated `city` directly into the URL query string, allowing a model-supplied value to inject query parameters; it now uses `URL.searchParams` and throws when `WEATHER_KEY` is unset instead of sending `key=undefined` (matching think-getting-started.md). Placeholder `getModel() { /* ... */ }` bodies are omitted in the snippets below and assume the model is defined as in the quick start.
- Upgrade from `@cloudflare/shell` (deprecated on npm, last release 0.5.0, and removed from the `cloudflare/agents` repository): `list` is now `ls`; the in-process `bash` tool is gone (add a backend to get `exec`); `workspaceBash`, `createWorkspaceTools`, and `@cloudflare/think/tools/workspace` are removed. Think does not move your data: copy files with the script at https://github.com/cloudflare/agents/blob/main/docs/shell/migrating-to-computer.md.
- `codemode:tools` does not export tools that need approval or run in the browser; calls from code do not go through `beforeToolCall`.
- Code run via `exec` on the codemode backend executes in a Dynamic Worker isolate (needs a `worker_loaders` binding), not on the host. Two experimental backends also exist: a `just-bash` shell backend and a container backend with a full Linux userland (see https://github.com/cloudflare/computer/tree/main/packages/computer#choosing-a-backend). For container/sandbox isolation products, see the cloudflare-sandbox-containers skill (sandbox; https://developers.cloudflare.com/sandbox/).
- Corrected from the official docs: `deleteFile` used `needsApproval: async ({ path }) => path.startsWith("/important/")`, which lets the model delete any other file without approval and is bypassable with `..` segments; it is `needsApproval: true`. Because a tool returned from `getTools()` only adds a name and does not replace a differently named built-in, a separate `deleteFile` would leave the built-in `delete` callable without approval; the example therefore returns the approval-gated tool under the built-in name `delete` and lists `delete` in the `beforeTurn` `activeTools`. A predicate is still fine for non-destructive tools, but compare normalized paths.
- Approval: when `needsApproval` returns `true` the call goes to the client and the conversation pauses until the client responds with `CF_AGENT_TOOL_APPROVAL`. Inside the deprecated code-execution sandbox, `needsApproval` maps to Code Mode's durable pause/approve/resume and a function-valued `needsApproval` always requires approval. The `pending` array in a paused tool output is a truncated preview (~2 KB per arg); render approval cards from `pendingExecutions()` (full args up to 1 MB), not the transcript. Callables: `approveExecution(executionId)`, `rejectExecution(executionId, reason?)`, `pendingExecutions()`.
- Adapted from the official docs: the `addServer` callable in the MCP snippet forwarded any client-supplied URL to `addMcpServer()`; the fence adds an origin allowlist (`https://mcp.example.com` is a placeholder). Callables are reachable by every connected client, so also authenticate connections (routing-authentication reference).
- `beforeTurn` can return `activeTools` (limits callable tools) and `tools` (extra tools for this turn only).
- MCP: Think inherits MCP client support. `includeMcpTools = false` turns off only the automatic tool merge (connections still register, restore, discover, wait). Use it instead of removing MCP names via `activeTools`, which cannot avoid schema conversion. `waitForMcpConnections = true` uses a 10s default timeout. MCP servers added with `addMcpServer(name, url)` expose their tools to the model: only add servers you trust, and do not accept arbitrary URLs from unauthenticated callers.
- Deprecated: `createExecuteTool` / `createExecuteRuntime` (use `exec` on a codemode backend with a `codemode:tools` module). It needs `@cloudflare/codemode`, a `worker_loaders` binding, and optional `browser` binding; the worker entry must export `CodemodeRuntime` from `@cloudflare/codemode`. Inside it, `tools.*`, `cdp.*`, and `codemode.search/describe/step/run` are available; only tools with an `execute` function are exposed. The runtime handle (`this.codemode`) offers `executions()`, `expirePaused()` (call from a scheduled task), and `saveSnippet(name, { executionId })`.
- Extensions are dynamically loaded sandboxed Workers (`extensionLoader = this.env.LOADER`). With `createExtensionTools`, the LLM can write and load extension source (`load_extension`, `list_extensions`): treat that as untrusted, model-generated code, keep `permissions: { network: false }` unless needed, and restrict who can drive the agent. Extension context blocks are registered as `<extension>_<label>` (e.g. `notes_scratchpad`).
- Distinction: browser tooling API is in the "Browse the web" tools documentation; Browser Run itself and Dynamic Workers are separate Cloudflare products: https://developers.cloudflare.com/dynamic-workers/.

### Run code with exec (Workspace backend)

The codemode backend runs model-written code in a Dynamic Worker isolate, not on the host.

```ts
import { Think } from "@cloudflare/think";
import { Workspace } from "@cloudflare/computer";
import { CodemodeBackend } from "@cloudflare/computer/backends/codemode";
import { createGitClient } from "@cloudflare/computer/git";
import { createGitModule } from "@cloudflare/computer/modules/git";

export class MyAgent extends Think<Env> {
	override workspace = new Workspace({
		storage: this.ctx.storage,
		git: createGitClient(),
		backends: [
			new CodemodeBackend({
				loader: this.env.LOADER,
				access: "read-write",
				modules: { "codemode:git": createGitModule() },
			}),
		],
	});
}
```

```jsonc
{
  "$schema": "./node_modules/wrangler/config-schema.json",
  "worker_loaders": [
    {
      "binding": "LOADER"
    }
  ]
}
```

Expose the agent's tools to that code with a `codemode:tools` module:

```ts
import { createToolBindings } from "@cloudflare/computer/modules/tools";
import { forAISDKTools } from "@cloudflare/computer/tools/ai-sdk";

new CodemodeBackend({
	loader: this.env.LOADER,
	modules: {
		"codemode:tools": createToolBindings(forAISDKTools(() => this.getTools())),
	},
});
```

Code the model runs with `exec`:

```js
import { readFile } from "node:fs/promises";
import { getWeather } from "codemode:tools";

export default async function () {
	const cities = JSON.parse(await readFile("/workspace/cities.json", "utf8"));
	const reports = [];
	for (const city of cities) reports.push((await getWeather({ city })).text);
	return reports;
}
```

### Tool approval and per-turn overrides

Adapted (not in the official docs): the official `deleteFile` asks for approval only when `path.startsWith("/important/")`, so every other deletion (and a path such as `/x/../important/y` that resolves inside `/important/`) runs without approval; deletion now always requires approval. The tool is named `delete` so it replaces the built-in workspace `delete` (otherwise the model could still delete files without approval), and `beforeTurn` keeps `delete` in `activeTools`. See Notes.

```ts
getTools(): ToolSet {
	return {
		// Same name as the built-in workspace tool, so this replaces it.
		delete: tool({
			description: "Delete a file or directory",
			inputSchema: z.object({ path: z.string() }),
			// Destructive: always require approval (a prefix check on an
			// unnormalized path can be bypassed with "..").
			needsApproval: true,
			execute: async ({ path }) => {
				await this.workspace.fs.rm(path);
				return { deleted: path };
			},
		}),
	};
}

beforeTurn(ctx: TurnContext) {
	return {
		activeTools: ["read", "write", "delete", "getWeather"],
		tools: { emergencyTool: this.createEmergencyTool() },
	};
}
```

`createEmergencyTool()` is a user-defined helper.

### MCP tools

```ts
export class MyAgent extends Think<Env> {
	includeMcpTools = false;
	waitForMcpConnections = true; // or: { timeout: 5000 }
}
```

Adapted (not in the official docs): the callable accepted any client-supplied URL; an origin allowlist is added so connected clients cannot make the agent connect to arbitrary hosts. See Notes.

```ts
import { callable } from "agents";

const ALLOWED_MCP_ORIGINS = new Set(["https://mcp.example.com"]);

export class MyAgent extends Think<Env> {
	@callable()
	async addServer(name: string, url: string) {
		if (!ALLOWED_MCP_ORIGINS.has(new URL(url).origin)) {
			throw new Error("MCP server not allowed");
		}
		return await this.addMcpServer(name, url);
	}

	@callable()
	async removeServer(serverId: string) {
		await this.removeMcpServer(serverId);
	}
}
```

### Deprecated: execute tool (Code Mode)

```ts
import { createAITools } from "@cloudflare/computer/tools/ai-sdk";
import { createExecuteTool } from "@cloudflare/think/tools/execute";

export class MyAgent extends Think<Env> {
	getTools() {
		return {
			execute: createExecuteTool(this, {
				tools: createAITools({ workspace: this.workspace }),
			}),
		};
	}
}
```

```jsonc
{
  "$schema": "./node_modules/wrangler/config-schema.json",
  "worker_loaders": [
    {
      "binding": "LOADER"
    }
  ],
  "browser": {
    "binding": "BROWSER"
  }
}
```

### Fetch tool

```ts
import { Think } from "@cloudflare/think";
import { createAI } from "agents/models/ai-sdk";

export class DocsAgent extends Think<Env> {
	getModel() {
		return createAI({ binding: this.env.AI })(
			"@cf/deepseek-ai/deepseek-v4.1-flash-1214",
		);
	}

	fetchTools = {
		allowlist: ["https://developers.cloudflare.com/**"],
		bindings: {
			docsApi: {
				binding: this.env.DOCS_API,
				description: "Internal docs search API.",
				allowlist: ["/v1/docs/**"],
				headers: { "x-agent": "think" },
			},
		},
	};
}
```

```ts
import { Think } from "@cloudflare/think";
import { createFetchTools } from "@cloudflare/think/tools/fetch";

export class MyAgent extends Think<Env> {
	getTools() {
		const tenant = this.getConfig<{ docsOrigin: string }>();
		return {
			...createFetchTools({
				allowlist: tenant ? [`${tenant.docsOrigin}/**`] : [],
				workspace: this.workspace,
			}),
		};
	}
}
```

### Browser tool

```ts
import { Think } from "@cloudflare/think";
import { Browser, browserRun } from "agents/browser";
import { browserTool } from "agents/browser/ai-sdk";
import { createAI } from "agents/models/ai-sdk";

export class MyAgent extends Think<Env> {
	readonly browser = new Browser({ provider: browserRun(this.env.BROWSER) });

	constructor(ctx: DurableObjectState, env: Env) {
		super(ctx, env);
		this.lifecycle.use(this.browser);
	}

	getModel() {
		return createAI({ binding: this.env.AI })(
			"@cf/deepseek-ai/deepseek-v4.1-flash-1214",
		);
	}

	getTools() {
		return {
			browser: browserTool({ browser: this.browser, loader: this.env.LOADER }),
		};
	}
}
```

```toml
[browser]
binding = "BROWSER"

[[worker_loaders]]
binding = "LOADER"
```

### Extensions

```ts
export class MyAgent extends Think<Env> {
	extensionLoader = this.env.LOADER;

	getExtensions() {
		return [
			{
				manifest: {
					name: "math",
					version: "1.0.0",
					permissions: { network: false },
				},
				source: `({
					tools: {
						add: {
							description: "Add two numbers",
							parameters: { a: { type: "number" }, b: { type: "number" } },
							execute: async ({ a, b }) => ({ result: a + b })
						}
					}
				})`,
			},
		];
	}
}
```

LLM-driven loading:

```ts
import { createExtensionTools } from "@cloudflare/think/tools/extensions";

getTools() {
	return {
		...createExtensionTools({ manager: this.extensionManager! }),
		...this.extensionManager!.getTools(),
	};
}
```

## Related

- [think-actions.md](./think-actions.md)
- [think-client-tools.md](./think-client-tools.md)
- [think-lifecycle-hooks.md](./think-lifecycle-hooks.md)
- [think-configuration.md](./think-configuration.md)
