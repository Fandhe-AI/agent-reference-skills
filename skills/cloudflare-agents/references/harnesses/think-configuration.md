---
source: https://developers.cloudflare.com/agents/harnesses/think/configuration/
---

# Think configuration

Think is configured by overriding methods and properties on your `Think` subclass. Most agents only override `getModel()`.

## Signature / Usage

Adapted (not in the official docs): the tier lookup falls back to `"fast"` for any stored value that is not a known tier, instead of indexing the model map with it. See Notes.

```ts
type MyConfig = { modelTier: "fast" | "capable"; theme: string };

const MODELS = {
	fast: "@cf/qwen/qwen3.8-27b",
	capable: "@cf/deepseek-ai/deepseek-v4.1-flash-1214",
} as const;

export class MyAgent extends Think<Env> {
	getModel() {
		const stored = this.getConfig<MyConfig>()?.modelTier;
		const tier = stored === "capable" ? "capable" : "fast";
		return createAI({ binding: this.env.AI })(MODELS[tier]);
	}
}
```

Expose configuration to the client with `@callable`:

Adapted (not in the official docs): the callable validates the client-supplied object and stores only the known fields. See Notes.

```ts
import { callable } from "agents";

export class MyAgent extends Think<Env> {
	@callable()
	updateConfig(config: unknown) {
		const { modelTier, theme } = (config ?? {}) as Record<string, unknown>;
		if (
			(modelTier !== "fast" && modelTier !== "capable") ||
			typeof theme !== "string" ||
			theme.length > 64
		) {
			throw new Error("Invalid configuration");
		}
		this.configure<MyConfig>({ modelTier, theme });
	}
}
```

## Options / Props

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `getModel()` | `string \| LanguageModel` | throws | Return a model id string or a `LanguageModel`. A Workers AI id such as `@cf/...` runs on Workers AI. A `"provider/model"` slug routes through AI Gateway. Both resolve through the bundled `workers-ai-provider` and the binding from `getAIBinding()`. |
| `getGateway(model)` | options | `undefined` | AI Gateway options (`id`, `metadata`, cache settings) for a string model. Called each time Think resolves a string model. Must return synchronously. |
| `getAIBinding()` | binding | `this.env.AI` | Workers AI binding used to resolve string models from `getModel()`. |
| `getSystemPrompt()` | `string` | `"You are a helpful assistant."` | Top of the system prompt, above context blocks. Default used only with no context blocks. |
| `getTools()` | `ToolSet` | `{}` | AI SDK tool set for the agentic loop. |
| `getScheduledTasks()` | map | `{}` | Code-declared recurring prompts or handlers. |
| `getScheduledTasksScope()` | `"root" \| "all"` | `"root"` | Which instances arm the declared tasks: `"root"` (the top-level agent only) or `"all"` (sub-agents too). |
| `getDefaultTimezone()` | `string` | `undefined` | Default timezone for wall-clock scheduled tasks. |
| `getMessengers()` | map | `{}` | Messenger ingress and delivery declarations. |
| `getActions()` | map | `{}` | Server actions with idempotency, approvals, and authorization (think-actions.md). |
| `configureChannels()` | map | `{}` | Per-channel policy beyond the implicit `web` channel (think-channels-messengers.md). |
| `messengerConcurrency` | strategy | Burst, 600 ms | Chat SDK concurrency strategy for every messenger on the agent. Set it as a class field. |
| `maxSteps` | `number` | `10` | Max tool-call rounds per turn. |
| `sendReasoning` | `boolean` | `true` | Send reasoning chunks to chat clients. |
| `configureSession()` | `Session` | identity | Configure compaction and search on the conversation (think-sessions.md). |
| `configureContext()` | `ContextConfig[]` | `[]` | Declare context blocks for the system prompt (think-context.md). |
| `hydrationByteBudget` | `number` | 32 MiB | Byte budget for loading the transcript at startup. |
| `mediaEviction` | `boolean \| object` | `true` | Move aged media out of the conversation and into a workspace file. `false` keeps it in the conversation. |
| `truncationStep` | `number` | `8` | Move the read-time truncation cutoff once every this many messages. `1` cuts every turn. |
| `getSkills()` | sources | `[]` | Agent Skills sources for on-demand activation. |
| `getSkillScriptRunner()` | runner | `null` | Enables the experimental `run_skill_script` tool. |
| `fetchTools` | `false \| object` | `false` | Turn on the allowlisted, read-only fetch tools (think-tools.md). |
| `messageConcurrency` | strategy | `"queue"` | How overlapping submits behave. |
| `includeMcpTools` | `boolean` | `true` | Convert connected MCP tools to AI SDK tools and add them to model turns. |
| `waitForMcpConnections` | `boolean \| { timeout }` | `false` | Wait for MCP servers before inference. |
| `chatRecovery` | object | always on | Durable recovery configuration. |
| `chatStreamStallTimeoutMs` | `number` | `0` (off) | Abort a turn whose model stream produces no chunk for this long (gap between chunks, including tool execution); routes into bounded recovery. |
| `contextOverflow` | object | `undefined` | Opt-in mid-turn context-overflow handling (`reactive`, `maxRetries`, `proactive`). Needs a session compaction function set in `configureSession()`. |
| `configure<T>(config)` | method | — | Persist a typed configuration object (SQLite; survives hibernation and restarts). |
| `getConfig<T>()` | `T \| null` | — | Read persisted configuration; `null` if never configured. |

### Package exports

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `@cloudflare/think` | module | — | `Think`, `Session`, `skills` namespace. |
| `@cloudflare/think/react` | module | — | `useAgentChat` for Think agents. |
| `@cloudflare/think/tools/fetch` | module | — | `createFetchTools()` (allowlisted, read-only HTTP fetches). |
| `@cloudflare/think/messengers` | module | — | Messenger contracts, Chat SDK bridge, state agent, delivery. |
| `@cloudflare/think/messengers/telegram` | module | — | Telegram messenger provider and delivery helpers. |
| `@cloudflare/think/workflows` | module | — | `ThinkWorkflow`, `step.prompt()`. |
| `@cloudflare/think/tools/execute` | module | — | `createExecuteTool()` (deprecated Code Mode execution tool). |
| `@cloudflare/think/tools/browser` | module | — | `createBrowserTools()` (deprecated browser tools). |
| `@cloudflare/think/tools/extensions` | module | — | `createExtensionTools()` (LLM-driven extension loading). |
| `@cloudflare/think/extensions` | module | — | `ExtensionManager`, `HostBridgeLoopback`. |

### Peer dependencies

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `agents` | required | — | Cloudflare Agents SDK. |
| `ai` | required | — | AI SDK v7. |
| `zod` | required | — | Schema validation (v4). |
| `@cloudflare/computer` | required | — | Workspace and workspace tools (0.10). |
| `@chat-adapter/telegram` | optional | — | Required for Telegram messengers. |
| `react`, `@ai-sdk/react` | optional | — | Required for `@cloudflare/think/react`. |

## Notes

- Class generics match `Agent<Env, State, Props>`; persisted configuration is typed at the `configure<T>()` and `getConfig<T>()` call sites.
- Think stores the conversation and builds the system prompt for you. `configureSession()` sets compaction and search, and `configureContext()` declares the context blocks of the system prompt, such as a `memory` block the model can write to (think-sessions.md, think-context.md). Think's `this.messages` getter reads directly from the session's tree-structured storage.
- `@cloudflare/codemode` is bundled with `@cloudflare/think`. The Agent Skills parser, sources, and script runner live in `agents/skills` (the script runner pulls `just-bash` through `agents`).
- Adapted from the official docs: `@callable()` methods are reachable by every connected client and receive untyped JSON at runtime, whatever the TypeScript parameter type says. The source persisted the client object as-is and indexed the model map with the stored `modelTier`, so a value such as `"constructor"` would select an inherited `Object` property instead of a model id. The fences validate the fields before `configure()` and choose the tier with an explicit comparison. Authenticate connections before exposing configuration (routing-authentication reference).
- Adapted from the official docs: the source shows `@callable()` in both JS and TS variants; decorators require a TypeScript/bundler transform, so only the TS form is shown. A `getModel()` body is shown in full instead of `/* ... */` placeholders. `createAI` is imported from `agents/models/ai-sdk`.
- Source inconsistency: the `contextOverflow` row above does not mention `classifyChatError`, while think-recovery.md (official recovery page) states that both overflow layers require `classifyChatError` because Think ships no provider-specific matching in core. `@cloudflare/think` 0.25.1 types (`ContextOverflowConfig`) say the same: the app maps the error through `classifyChatError()`, with `defaultContextOverflowClassifier` as the opt-in default. Treat `classifyChatError` as required for overflow recovery.
- Source inconsistency: `fetchTools` is typed `false | Omit<CreateFetchToolsOptions, "workspace" | "onEvent">` in `@cloudflare/think` 0.25.1, so the row above shows `false \| object`; the official table lists only the `false` default, and think-tools.md passes `{ allowlist, bindings }`.
- Source inconsistency: this page lists `getScheduledTasksScope()` as `"root"` by default (top-level agent only), while the official scheduled-tasks page (think-scheduled-tasks-workflows.md) says a declaring sub-agent arms its own tasks. Both are kept verbatim; a sub-agent arms its own tasks only when `getScheduledTasksScope()` returns `"all"`, per this page.
- Source: https://developers.cloudflare.com/agents/harnesses/think/configuration/ (cloudflare-docs production 9849621, fetched 2026-12-09); changed passages follow cloudflare-docs production f49b5fc50, fetched 2026-12-26
- Distinction: `Agent` state and `@callable` are documented in the sibling agent-class category; model selection for Workers AI is in the cloudflare-ai skill (workers-ai; https://developers.cloudflare.com/workers-ai/).

## Related

- [think-overview.md](./think-overview.md)
- [think-lifecycle-hooks.md](./think-lifecycle-hooks.md)
- [think-recovery.md](./think-recovery.md)
- [think-client-tools.md](./think-client-tools.md)
