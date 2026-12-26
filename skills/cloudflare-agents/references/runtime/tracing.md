---
source: https://developers.cloudflare.com/agents/runtime/observability/tracing/
---

# Tracing

Agent tracing shows what an agent did on every turn, including its model calls and tool calls, in the Agents dashboard of the Cloudflare dashboard. Traces are sent through an `otlp` binding.

## Signature / Usage

Three steps: turn on agent tracing for your account, add an `otlp` binding to your Worker, and pass the binding to your framework.

1. In the Cloudflare dashboard, go to Observability settings and turn on agent tracing for your account, or run `cf o11y config datasets update`.
2. Add an `otlp` binding to your Worker configuration using the Cloudflare CLI (`cf`) or Wrangler 4.172.0 or later:

```jsonc
{
  "$schema": "./node_modules/wrangler/config-schema.json",
  "name": "my-agent",
  "main": "src/index.ts",
  // Set this to today's date
  "compatibility_date": "2026-12-23",
  "otlp": {
    "binding": "OTLP"
  }
}
```

3. Pass the `otlp` binding as `exporter` in your framework's `tracing` configuration:

| Framework | Where to configure tracing | Minimum version |
| --- | --- | --- |
| Pi | `tracing` on `PiHarness`, or `piTracing()` for a harness you open | `agents` 0.37.0+ |
| AI SDK v6 or v7 | `wrapAISDK()`, or `cloudflareTelemetry()` for v7 text calls | `agents` 0.37.0+ |
| Flue | `piHarness` export in `src/cloudflare.ts` | Flue v3 |
| Think | `tracing` property on your agent class | `@cloudflare/think` 0.26.0+, `agents` 0.37.0+ |
| Custom harnesses | Call `env.OTLP.ingest()` with OpenTelemetry GenAI spans | — |

**Content is recorded by default.** When `tracing` is set, agent tracing records messages, system instructions, tool definitions, tool arguments and results, and error text. This content can contain personal or sensitive data. To record metadata only, add `content: false` next to `exporter` before you deploy (see "Content recording" below).

### Pi

Set `tracing` on `PiHarness` and pass the factory's options through `instrument`:

```ts
import { DurableObject } from "cloudflare:workers";
import { createRegistry, Harness } from "@earendil-works/pi-durable";
import { PiHarness } from "agents/harness/pi";
import { Lifecycle } from "agents/lifecycle";

export class Assistant extends DurableObject<Env> {
	registry = createRegistry();

	harness = new PiHarness({
		harness: ({ storage, context, instrument }) =>
			Harness.open(
				storage,
				instrument({ models, registry: this.registry }),
				context,
			),
		defaults: { model },
		tracing: { exporter: this.env.OTLP },
	});

	lifecycle = Lifecycle.install(this).use(this.harness);
}
```

`PiHarness` fills in identity, continues traces across evictions, and flushes spans automatically. For all options, see "Trace runs" in [Pi harness](../harnesses/pi.md).

To trace a Pi `Harness` that you open yourself, use `piTracing()` from `agents/observability/pi`, call `observe()` on each harness, and flush after Pi finishes its work:

```ts
import { piTracing } from "agents/observability/pi";

const tracing = piTracing({ exporter: this.env.OTLP });
const harness = await Harness.open(
	storage,
	tracing.instrument({ models, registry }),
	context,
);
tracing.observe(harness);

// After the request or alarm that ran Pi's work:
this.ctx.waitUntil(tracing.flush());
```

### AI SDK

For direct AI SDK calls, wrap the namespace with `wrapAISDK()`. It supports AI SDK v6 and v7, and instruments `generateText`, `streamText`, `generateObject`, and `streamObject`.

Inside an `Agent`, define a `tracing` property on the class and pass `this.tracing` (not a copy) to `wrapAISDK()`. The agent flushes traces automatically:

```ts
import * as ai from "ai";
import { Agent } from "agents";
import { wrapAISDK } from "agents/observability/ai";

export class BookingAgent extends Agent<Env> {
	tracing = { exporter: this.env.OTLP, agentName: "booking-agent" };

	async book(prompt: string) {
		const { generateText } = wrapAISDK(ai, { tracing: this.tracing });
		const result = await generateText({ model, prompt });
		return result.text;
	}
}
```

In a plain Worker, create a tracing instance with `otlpTracing()` and flush it after the call finishes:

```ts
import * as ai from "ai";
import { otlpTracing } from "agents/observability";
import { wrapAISDK } from "agents/observability/ai";

export default {
	async fetch(request, env, ctx): Promise<Response> {
		const tracing = otlpTracing({
			exporter: env.OTLP,
			agentName: "booking-agent",
			conversationId: request.headers.get("x-conversation-id") ?? undefined,
		});
		const { generateText } = wrapAISDK(ai, { tracing });

		try {
			const result = await generateText({
				model,
				prompt: "Find an available appointment",
			});
			return new Response(result.text);
		} finally {
			ctx.waitUntil(tracing.flush());
		}
	},
} satisfies ExportedHandler<Env>;
```

For streaming responses, flush after the stream finishes rather than when `streamText()` returns, for example `ctx.waitUntil(Promise.resolve(result.finishReason).finally(() => tracing.flush()))`. Omit `conversationId` for stateless requests, and do not share one conversation ID across unrelated requests.

#### Per-call identity

Identity set on `tracing` applies to every call; override it for a single call with AI SDK telemetry fields. With AI SDK v7, pass identity in `runtimeContext` and select those keys in `telemetry.includeRuntimeContext`:

```ts
await generateText({
	model,
	prompt: "Find an available appointment",
	runtimeContext: {
		agentId: "booking-agent-production",
		conversationId: "conversation-123",
		tenantId: "tenant-42",
	},
	telemetry: {
		functionId: "booking-agent",
		includeRuntimeContext: {
			agentId: true,
			conversationId: true,
			tenantId: true,
		},
	},
});
```

With AI SDK v6, use `experimental_telemetry.metadata`:

```ts
await generateText({
	model,
	prompt: "Find an available appointment",
	experimental_telemetry: {
		functionId: "booking-agent",
		metadata: {
			agentId: "booking-agent-production",
			conversationId: "conversation-123",
			tenantId: "tenant-42",
		},
	},
});
```

`functionId`, `agentId`, and `conversationId` map to `gen_ai.agent.name`, `gen_ai.agent.id`, and `gen_ai.conversation.id`. Other included scalar values appear under `cloudflare.agents.runtime_context.*` (v7) or `cloudflare.agents.metadata.*` (v6). Do not include credentials, tokens, user input, or other secrets.

#### AI SDK v7 telemetry integration

For AI SDK v7 text calls, you can pass `cloudflareTelemetry()` in `telemetry.integrations` instead of wrapping the namespace:

```ts
import { generateText } from "ai";
import { otlpTracing } from "agents/observability";
import { cloudflareTelemetry } from "agents/observability/ai";

// Inside an Agent, pass `this.tracing` instead. In a plain Worker, flush when done.
const tracing = otlpTracing({ exporter: env.OTLP, agentName: "booking-agent" });

await generateText({
	model,
	prompt: "Hello",
	telemetry: { integrations: [cloudflareTelemetry({ tracing })] },
});
ctx.waitUntil(tracing.flush());
```

Use either `wrapAISDK()` or `cloudflareTelemetry()` on a given call to avoid duplicate spans. Keep `wrapAISDK()` for `generateObject` and `streamObject`.

### Flue

Flue v3 runs each agent on `PiHarness`. To trace its runs, export `piHarness` with a `tracing` option from `src/cloudflare.ts`:

```ts
import { env } from "cloudflare:workers";

export const piHarness = {
	tracing: { exporter: env.OTLP },
};
```

Declare the binding in `cloudflare.config.ts`:

```ts
import { bindings, defineConfig } from "cf/config";

export default defineConfig({
	worker: {
		name: "my-flue-worker",
		compatibilityDate: "<COMPATIBILITY_DATE>",
		env: { OTLP: bindings.otlp() },
	},
});
```

Set `content: false` to record metadata only, or `content: true` to record messages and tool payloads. Each agent is named after its exported function or its `agentName` static. Without a `piHarness` export, Flue records nothing. Flue v2 does not send traces to the Agents view; upgrade to Flue v3 to use the `otlp` binding.

### Think

Add `tracing` to your Think class. Think instruments its own model calls and tool calls, and flushes traces automatically:

```ts
import { Think } from "@cloudflare/think";

export class MyAgent extends Think<Env> {
	tracing = { exporter: this.env.OTLP };
}
```

By default, the agent name is the class name, the agent ID is the instance name, and the conversation ID is the Durable Object ID. To override any field, set `agentName`, `agentId`, or `conversationId` next to `exporter`:

```ts
import { Think } from "@cloudflare/think";

export class MyAgent extends Think<Env> {
	tracing = { exporter: this.env.OTLP, agentName: "support" };
}
```

Identity set in `beforeTurn` takes precedence.

### Custom harnesses

If your agent does not use a supported framework, send OpenTelemetry GenAI spans to the `otlp` binding with `env.OTLP.ingest()`. `ingest()` accepts an OTLP `ExportTraceServiceRequest` as an object or string (OTLP/JSON), or a `Uint8Array` or `ArrayBuffer` (protobuf); you can pass `{ contentType: "application/json" | "application/x-protobuf" }` as a second argument.

Every span must set `gen_ai.operation.name` to `invoke_agent`, `chat`, or `execute_tool`. Create one `invoke_agent` span for each run, named `invoke_agent` or `invoke_agent {agent name}`, with `chat` spans for model requests and `execute_tool` spans for tool calls. To record an approval, add a span named `tool_approval {tool}` under the tool call with `gen_ai.operation.name` set to `execute_tool`.

This example sends a run with one model request:

```ts
const hex = (bytes: number) =>
	[...crypto.getRandomValues(new Uint8Array(bytes))]
		.map((byte) => byte.toString(16).padStart(2, "0"))
		.join("");

const nanos = (ms: number) => `${ms}000000`;

const attributes = (values: Record<string, string | number>) =>
	Object.entries(values).map(([key, value]) => ({
		key,
		value:
			typeof value === "number"
				? { intValue: String(value) }
				: { stringValue: value },
	}));

export default {
	async fetch(request, env, ctx): Promise<Response> {
		const traceId = hex(16);
		const runSpanId = hex(8);
		const identity = {
			"gen_ai.agent.name": "booking-agent",
			"gen_ai.agent.id": "booking-agent-production",
			"gen_ai.conversation.id": "conversation-123",
		};

		const runStart = Date.now();
		const chatStart = Date.now();
		const answer = await callModel(); // Your model call.
		const end = Date.now();

		const payload = {
			resourceSpans: [
				{
					resource: { attributes: [] },
					scopeSpans: [
						{
							scope: { name: "my-harness" },
							spans: [
								{
									traceId,
									spanId: runSpanId,
									name: "invoke_agent booking-agent",
									kind: 1,
									startTimeUnixNano: nanos(runStart),
									endTimeUnixNano: nanos(end),
									attributes: attributes({
										"gen_ai.operation.name": "invoke_agent",
										...identity,
									}),
								},
								{
									traceId,
									spanId: hex(8),
									parentSpanId: runSpanId,
									name: `chat ${answer.model}`,
									kind: 3,
									startTimeUnixNano: nanos(chatStart),
									endTimeUnixNano: nanos(end),
									attributes: attributes({
										"gen_ai.operation.name": "chat",
										...identity,
										"gen_ai.request.model": answer.model,
										"gen_ai.usage.input_tokens": answer.inputTokens,
										"gen_ai.usage.output_tokens": answer.outputTokens,
									}),
								},
							],
						},
					],
				},
			],
		};

		ctx.waitUntil(
			env.OTLP.ingest(payload)
				.then((response) => {
					if (!response.ok)
						console.warn(`OTLP ingest failed: ${response.status}`);
				})
				.catch((error) => console.warn(error.message)),
		);
		return new Response(answer.text);
	},
} satisfies ExportedHandler<Env>;
```

`ingest()` rejects the call if any span is not an agent span or if agent tracing is not turned on for your account.

### MCP tool calls

Agent traces can show a product logo or the MCP icon on a tool call, along with the MCP server's host and why the call failed.

With `agents` 0.38.1 or later, tools that call a server through [`MCPClientManager`](https://developers.cloudflare.com/agents/runtime/capabilities/mcp-client-manager/) record this automatically when you use the AI SDK, Think, or Pi.

For a custom harness, add these [OpenTelemetry MCP attributes](https://github.com/open-telemetry/semantic-conventions-genai/blob/main/docs/mcp/README.md) to the `execute_tool` span. Do not create a separate span for the MCP request, because it appears as a second tool call.

| Attribute         | Value                                           |
| ----------------- | ----------------------------------------------- |
| `mcp.method.name` | `tools/call`                                    |
| `server.address`  | The MCP server's host, such as `mcp.linear.app` |

Set both. Without an MCP attribute such as `mcp.method.name`, the dashboard ignores `server.address`. Hosts it does not recognize show the MCP icon.

If the call fails, set the span status to error and add `error.type`:

| Failure                              | Attributes                                                           |
| ------------------------------------ | -------------------------------------------------------------------- |
| The tool returned `isError: true`    | `error.type` set to `tool_error`                                     |
| The server returned a JSON-RPC error | `error.type` and `rpc.status_code` set to the code, such as `-32602` |
| The call was cancelled               | `error.type` set to `cancelled`                                      |
| Authentication failed                | `error.type`, and `cloudflare.mcp.outcome` set to `auth_failed`      |

If your harness renames tools before giving them to the model, keep the renamed tool in `gen_ai.tool.name` and set `cloudflare.mcp.tool.name` to the server's own name for it. The dashboard shows the server's name.

### View, sample, and export

- Open the Agents tab in the Cloudflare dashboard. The overview shows each agent's model, session count, runs, and total token usage. A trace can be inspected as Activity (session replay; what appears depends on content recording settings) or Timeline (trace waterfall). Session replay does not display images.
- If a trace is missing, allow a few minutes for indexing, and confirm that agent tracing is turned on in Observability settings, that the deployed Worker has the `otlp` binding, and that model calls go through the integration you configured.
- To query traces from your terminal or coding agent, use `cf sql query` or `cf o11y agents traces` in the Cloudflare CLI (`cf`), or call the SQL API:

```sh
cf o11y agents traces list
cf o11y agents traces events <TRACE_ID>
```

- Sampling: set the sample rate for agent traces in your account's Observability settings. By default, every run is traced. Cloudflare samples by trace ID so each run is kept or dropped as a whole. The sampling rate for Workers traces in your Worker configuration does not apply to agent traces.
- Export: spans follow the OpenTelemetry GenAI semantic conventions. To send agent traces to an external destination, create an OpenTelemetry destination for traces and select it in your agent tracing settings. You can store them in Cloudflare, export them, or both. Exported spans include the content you record.

## Options / Props

### Content recording

With `tracing` set, agent tracing records every content category by default. Set any of these options next to `exporter` to control what is stored:

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| `content` | boolean or function | recorded | Every category that is not set on its own. |
| `messages` | boolean or function | follows `content` | Model input and output messages on `chat` spans. |
| `systemInstructions` | boolean or function | follows `content` | Per-request system instructions on `chat` spans. |
| `tools` | boolean or function | follows `content` | Full tool definitions on `chat` spans, including descriptions and parameter schemas. |
| `toolCalls` | boolean or function | follows `content` | Tool arguments and results on `execute_tool` spans. |
| `errors` | boolean or function | follows `content` | Error descriptions in failed span statuses, up to 500 characters, without stack trace. |

A function is evaluated at runtime. A category option overrides `content`. Tool names, token usage, timings, and status are always recorded. For example, to record only messages:

```ts
harness = new PiHarness({
	harness: ({ storage, context, instrument }) =>
		Harness.open(
			storage,
			instrument({ models, registry: this.registry }),
			context,
		),
	defaults: { model },
	tracing: {
		exporter: this.env.OTLP,
		content: false,
		messages: true,
	},
});
```

These options cannot remove sensitive text that the model repeats in another recorded field, such as a reply that quotes a tool result. Only record content that is safe to store.

### Trace structure

Each run produces one trace made of spans for each timed operation. With Pi and Flue, a run keeps the same trace even when it continues across invocations or after an eviction:

```txt
invoke_agent {agent name}
├── chat {model}
├── execute_tool {tool}
│   └── tool_approval {tool}
└── chat {model}
```

The `invoke_agent` span covers the run. Each model request is a `chat` span, and each tool call is an `execute_tool` span. When a tool call waits for approval, the AI SDK integration records a `tool_approval` span under it. A subagent's run nests under the tool call that started it. Approval spans represent lifecycle events within a Worker invocation; they do not measure the time a person waits before responding across invocations.

### Identity

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| Agent name | `gen_ai.agent.name` | framework default | The logical agent implementation. Use a shared name, such as `booking-agent`. |
| Agent ID | `gen_ai.agent.id` | framework default | The stable agent instance or resource, such as `booking-agent-production` or a Durable Object. |
| Conversation ID | `gen_ai.conversation.id` | framework default | The current conversation or session. |

For Think, `wrapAISDK()`, and `piTracing()`, override a field by setting `agentName`, `agentId`, or `conversationId` next to `exporter`. On `PiHarness`, set `agentName` as a top-level option on `new PiHarness({ ... })` instead of inside `tracing` (and in Flue, set the agent's `agentName` static). Do not derive the agent name from a request, conversation, or user identifier: the dashboard groups runs by agent name.

### Custom harness span attributes

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| `gen_ai.operation.name` | string | — | `invoke_agent` on the `invoke_agent` span, `chat` on the `chat` span. |
| `gen_ai.agent.name` | string | — | A shared agent name, such as `booking-agent`. Runs whose `invoke_agent` span has none still appear under the Worker, but not under a named agent. |
| `gen_ai.agent.id` | string | — | A stable identifier for the agent instance. |
| `gen_ai.conversation.id` | string | — | The conversation, session, or thread identifier. |

Add these to the `invoke_agent` and `chat` spans. Add `gen_ai.request.model`, `gen_ai.response.model`, `gen_ai.provider.name`, `gen_ai.usage.input_tokens`, and `gen_ai.usage.output_tokens` to `chat` spans to display the model and token usage. To record content, add `gen_ai.input.messages`, `gen_ai.output.messages`, `gen_ai.system_instructions`, and `gen_ai.tool.definitions` to `chat` spans, and `gen_ai.tool.call.arguments` and `gen_ai.tool.call.result` to `execute_tool` spans. Only record content that is safe to store.

## Notes

- Placeholders: in the official snippets, `model`, `models`, `storage`, `context`, `registry` and `callModel()` are your own code.
- Not in the official docs: the plain Worker `otlpTracing()` example and the custom harness `fetch` example do not check the caller. Authenticate the caller before the model call, and derive the conversation ID from the authenticated identity, not from a client-supplied value such as the `x-conversation-id` header.
- **Migrating from Workers-traces-only tracing.** If you previously used agent traces through Workers traces alone, your agents no longer appear in the Agents dashboard until you update your setup: upgrade your packages, add the `otlp` binding, remove any `observability.agents` setting from your Wrangler configuration, and pass the binding to your framework's `tracing` option.
- `storeMessages` and `storeTools` still work but do not limit what OTLP records (Agents SDK v0.37.0 release notes): with `tracing` set, the kinds of content they do not cover are recorded by default. Use the content options above.
- Link with Workers traces: agent traces are stored separately. When Workers traces are turned on (`observability.traces`), each agent trace links to the Worker trace that ran it (provider `fetch` calls, KV reads, D1 queries); message and tool content stays out of Worker traces. The two are sampled independently, so a linked Worker trace may not be present.
- Pricing: agent traces are billed under Cloudflare Observability pricing and count toward your account's shared ingestion and storage allowances. Traces have seven-day retention.
- Limitations: use agent traces for debugging and observability; they are not a complete or lossless record of a conversation. Payload data is subject to span size limits (long messages, reasoning, tool definitions, arguments, and results may be truncated; limits may change). The `otlp` binding accepts agent spans only; send other custom spans with the Workers custom spans API.
- Workers traces and observability configuration themselves: cloudflare-workers / cloudflare-wrangler.
- Source: https://developers.cloudflare.com/agents/runtime/observability/tracing/ (cloudflare-docs production 548ef49a0, fetched 2026-12-23); changed passages follow cloudflare-docs production f49b5fc50, fetched 2026-12-26
- Source: https://developers.cloudflare.com/changelog/post/2026-12-17-agent-tracing/ (cloudflare-docs production 548ef49a0, fetched 2026-12-23)
- Source: https://github.com/cloudflare/agents/releases/tag/agents%400.37.0 (release notes, fetched 2026-12-23)

## Related

- [Pi harness](../harnesses/pi.md)
- [Think overview](../harnesses/think-overview.md)
- [Diagnostics channels](./diagnostics-channels.md)
- [Lifecycle](./lifecycle.md)
