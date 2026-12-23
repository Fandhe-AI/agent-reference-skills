---
source: https://developers.cloudflare.com/agents/harnesses/pi/, https://developers.cloudflare.com/agents/harnesses/pi/extensions/
---

# Pi harness (PiHarness) and extensions

`PiHarness` runs Pi Durable in a Durable Object. Pi owns the transcript, inbox of follow-ups and steers, model calls, tools, retries, and crash recovery; `PiHarness` gives Pi SQLite storage (tables prefixed `pi_`) and wakes the object when Pi has work to finish. It does not choose how clients reach a session; it gives you a watch of each session's state.

## Signature / Usage

Adapted (not in the official docs): `ask()` calls `await this.lifecycle.start()` before using the harness, because the Worker calls it over RPC, which does not start the Lifecycle. See Notes.

```ts
import { DurableObject } from "cloudflare:workers";
import { createModels } from "@earendil-works/pi-ai/models";
import { createRegistry, Harness } from "@earendil-works/pi-durable";
import { PiHarness } from "agents/harness/pi";
import { Lifecycle } from "agents/lifecycle";
import { createAI } from "agents/models/pi-ai";

export class Assistant extends DurableObject<Env> {
	ai = createAI({ binding: this.env.AI });
	registry = createRegistry();

	harness = new PiHarness({
		harness: ({ storage, context, instrument }) => {
			const models = createModels();
			models.setProvider(this.ai.provider);
			return Harness.open(
				storage,
				instrument({ models, registry: this.registry }),
				context,
			);
		},
		defaults: { model: this.ai("@cf/deepseek-ai/deepseek-v4.1-flash-1017") },
	});

	lifecycle = Lifecycle.install(this).use(this.harness);

	async ask(prompt: string) {
		// Native RPC does not go through fetch() and does not start the Lifecycle.
		await this.lifecycle.start();
		const { text } = await this.harness.prompt(prompt);
		return text;
	}
}

export default {
	async fetch(request: Request, env: Env) {
		const agent = env.Assistant.getByName("demo");
		return Response.json({ text: await agent.ask("What is 47 × 19?") });
	},
};
```

Install and Wrangler configuration:

```sh
npm i agents @earendil-works/pi-durable @earendil-works/pi-ai @earendil-works/pi-schema @earendil-works/chord
```

```jsonc
{
	"name": "pi-agent",
	"main": "src/index.ts",
	"upload_source_maps": true,
	// Set this to today's date
	"compatibility_date": "2026-11-03",
	"compatibility_flags": ["nodejs_compat"],
	"ai": {
		"binding": "AI",
	},
	"durable_objects": {
		"bindings": [{ "name": "Assistant", "class_name": "Assistant" }],
	},
	"migrations": [{ "tag": "v1", "new_sqlite_classes": ["Assistant"] }],
}
```

## Options / Props

### PiHarness options

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `harness` | `({ storage, context, instrument, onWake }) => Harness` | — (required) | Returns Pi's `Harness`, usually from `Harness.open()`. Pass the options through `instrument`, which adds `onWake` and tracing when `tracing` is set. Passing `onWake` yourself works without `tracing`. |
| `defaults` | `{ model, thinkingLevel, maxTurns }` | — | What a new session starts with: `model` (a Pi AI `Model` such as `ai("@cf/...")`), `thinkingLevel`, and `maxTurns`, the most tool rounds one run takes. Change one session's model later with `session.setModel()`. |
| `tracing` | `{ exporter, ... }` | — | Sends Pi's runs to the Agents view as OpenTelemetry spans (see "Trace runs" below). |
| `agentName` | `string` | object's class name | The agent name in traces. |

Without a model, a session's prompts end unanswered until you set one. A run that reaches `maxTurns` runs that round's tools, then ends unanswered with reason `turn_limit`. Like the other defaults, `maxTurns` applies to new sessions only; changing it does not change sessions that already exist. Without it, a run takes as many tool rounds as the model asks for.

### Pi settings (passed to `Harness.open()`)

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `settings.retry` | `{ maxRetries, baseDelayMs }` | 3 retries | Pi retries a failed model request 3 times by default; e.g. `{ maxRetries: 2, baseDelayMs: 500 }` changes that. |
| `settings.compaction` | — | — | How Pi compacts long transcripts. |
| `settings.toolExecution` | — | — | How Pi runs a round's tools. |
| `settings.afterFailedRun` | `"keep" \| "continue" \| "withdraw"` | `"keep"` | Fate of submissions queued behind a failed run (`model_error` / `no_model` / `turn_limit`). `keep`: stay `queued`, `wait()` keeps waiting, next `submit()`/`reset()` runs them first. `continue`: next run starts with them. `withdraw`: `wait()` returns `{ status: "unanswered", reason: "run_failed" }`. |
| `settings.restartLimit` | `number` | `5` | Times in a row a crash/eviction may cut off a task without progress before Pi ends it with reason `restart_limit` (tool call: error result; model request: run ends `unanswered`). |

### Harness / session methods

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `submit(input, options)` | `Promise<receipt>` | — | Durably submit input; options include `operationId`, `whenBusy`, `whenIdle`, `onAbort`, `entry`, `notify`. Returns once input is stored, before the model runs. |
| `prompt(input, options)` | — | — | Submit to the root session and wait; returns final `text`, `status`, and `messages`. |
| `continue(options)` | — | — | Start a run on the transcript as it is, without a new message. Only an idle session takes one: a busy session rejects it with `ConversationBusy`, and a transcript that already ends in an answer settles `unanswered` with reason `nothing_to_answer`. Takes an `operationId` and returns a receipt for `wait()`. |
| `steer(input)` | — | — | Submit with `whenBusy: "steer"` (joins running work after its current tool round). |
| `wait(operationId, signal)` | — | — | Result `{ operationId, session, status: "done" \| "unanswered", text?, reason? }`. Aborting `signal` stops the wait, not the work. |
| `abort(operationId)` | — | — | Withdraw a queued operation or abort the run it joined; with no id, abort the session and return the inputs it withdrew (see "Abort a session" below). |
| `pending()` | — | — | Unsettled operations: `queued` or `running`. |
| `reset(handoff)` | — | — | Start a new context, optionally from a handoff note. Inputs kept behind a failed run or an abort start a run in it. |
| `setModel(model)` | — | — | Change this session's model. |
| `messages()` | — | — | Active transcript as Pi `EntryRecord`s since the newest reset. |
| `watch(window)` | — | — | Pi's view of the session: the newest transcript entries and the session's live state in `pi.live` (`watch.value`, `watch.start(cb)`, `watch.stop()`). |
| `entries(query, limit)` | — | — | A page of the session's transcript, including entries before its resets. |
| `busy()` | `boolean` | — | Whether the session is running. |
| `sessions.create()` / `sessions.fork(id)` / `sessions.list()` | — | — | Create a top-level session, fork one's history, list sessions (includes subagent-created ones). `harness.session(id)` returns a handle. `create()` and `fork()` take `{ agent, init }` to seed a session (see Notes). |
| `root(options)` | `Promise<{ session, created }>` | — | Create the root session with `agent` / `init` before anything else uses it; returns the root and whether it was created. |
| `signal(taskId, signal, key, value)` | — | — | Deliver a signal to a parked tool call (see Notes, "Tools that wait"). Returns `delivered`, `duplicate`, `invalid`, `closed`, or `not_found`. |
| `pi()` | `Promise<Harness>` | — | The opened Pi `Harness`, for anything `PiHarness` does not cover. |

### Extension (registry) shape

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `name` | `string` | — | Extension name; `registry.install()` replaces an installed extension with the same name. |
| `tools` | `ToolRegistration[]` | — | Tools: `name`, `description`, `parameters` (schema), `replay`, `execute(args, api, context)`, optional `executionMode: "sequential"`. |
| `sections` | `{ key, render, tag? }[]` | — | System prompt sections; `render` runs before each model request; output is wrapped in `<key>` tags unless `tag` is `false`. |

## Notes

- Adapted from the official docs: `fetch_page` read the whole response with `response.text()`, so a large page could exhaust Worker memory and flood the model context; it now stops after 256 KiB (example value) and cancels the rest.
- Corrected from the official docs: the Worker calls `ask()` on the stub over native Durable Object RPC, which bypasses `fetch()` and does not start the Lifecycle, so after a cold start or eviction the harness could be used before its `onStart()` ran; `ask()` now begins with `await this.lifecycle.start()` (see the runtime lifecycle reference).
- Corrected from the official docs: the Skills extension example's `async` factory installs the extension and then ends with the comment `// ...models, then Harness.open() with onWake`, so it resolves to `undefined` instead of a `Harness`. The fence fills in the same model setup and `Harness.open()` call as the main example (`createModels`, `Harness`, and `this.ai` come from that example).
- Pi packages are optional peer dependencies of `agents` at `~1.11.0`; install all of them at the same version. Pi Durable is experimental and its API can change in minor releases, so each `agents` release supports at most two Pi minor versions. Agents SDK 0.38 uses Pi 1.11 and does not support Pi 1.10 or earlier. Do not roll back to an earlier version after you upgrade, because an earlier Pi cannot always read what a later Pi stored; fix a bad deploy by deploying a fix on your current version. `agents/models/pi-ai` supports AI Gateway and Workers AI models.
- The `harness` factory receives `storage`, `context`, `onWake`, and `instrument`. Pass `Harness.open()`'s options through `instrument`: it adds `onWake`, so the object can hibernate while Pi's tasks sleep, and tracing when `tracing` is set (passing `onWake` yourself works without `tracing`). Every `PiHarness` operation waits for startup, so a call that arrives over RPC before startup does not open Pi on its own. Without `onWake`, Pi's timer keeps the object in memory, and billed, while a task sleeps, and the harness logs a warning.
- The `harness` factory runs inside object startup, before any session is used, and again whenever the harness reopens Pi after a storage error; keep it safe to run more than once. If it throws, the operation that started it fails and the next retries.
- Wake-up: one Lifecycle job per object, heartbeat alarm every 30 seconds while Pi works; due when Pi's next sleeping task wakes (reported via `onWake`), so the object can hibernate. A tool parked on a signal with no deadline leaves nothing due: the job completes, no alarm is set, and the object can hibernate until your code delivers the signal; `harness.signal()` opens Pi again, schedules the wake-up job, and resumes the call. A restart while a call is parked runs no tool code, even for a tool that is not replay-safe.
- `operationId` makes a submission idempotent: resubmitting returns the same operation with `accepted: false`. A submission made while the session runs is queued as its own run unless `whenBusy: "steer"`.
- Session ids are Pi's conversation ids and cannot be chosen. For one agent per user or chat, use one Durable Object per conversation and the root session (id `"1"`).
- The `"demo"` object name and unauthenticated `fetch` are for illustration; in an application choose the object name from an authenticated user or conversation.
- Recovery: eviction/crash/memory-or-CPU limit restarts via the job alarm and continues from the last checkpoint; a deploy gives in-flight work 30 seconds then restarts like a crash; a streaming model call keeps the stored partial answer and calls the model again; a tool with `replay: "safe"` is run again, any other tool is not (the model gets an interrupted result).
- Tasks that keep crashing: Pi ends a task that a crash or eviction cuts off `settings.restartLimit` times in a row (default 5). A tool call ends with an error result that the model sees and the run goes on; a model request ends its run and the run's operations settle `unanswered` with reason `restart_limit`. The job completes so the object can hibernate, and Pi reports `task_interrupted` to `onReport`. To run the work again once the cause is fixed, call `session.continue()` or submit it again.
- `operationId`: Pi refuses an `operationId` that is empty, or that contains a lone surrogate or a NUL character, with a `StorageRequestError`.
- `onAbort: "keep"`: aborting a session withdraws the inputs queued in it. Set `onAbort: "keep"` on input that its sender cannot send again, such as another agent's message, and the input stays queued through an abort; the next input, `continue()`, or `reset()` runs it first, a kept steer waits for the next input or `continue()`, and `abort(operationId)` still withdraws it. With `settings.afterFailedRun: "keep"`, `session.abort()` with no id withdraws every kept submission too, apart from those submitted with `onAbort: "keep"`.
- Root session: the harness creates the root (id `"1"`, with `defaults`) the first time a call works with it, such as `prompt()`, `submit()`, `messages()`, or `watch()`. `pending()`, `busy()`, and `sessions.list()` do not create it, and `sessions.list()` does not include the root until it exists. Call `harness.root()` before reaching the root through `harness.pi()`: until then `pi.conversation(ROOT_CONVERSATION_ID)` returns `undefined`, and Pi's own `pi.root()` would create the root without the harness `defaults`.
- Failed runs: a run fails with `model_error`, `no_model`, or `turn_limit` (reaching `defaults.maxTurns`); call `session.continue()` once the cause is fixed to answer the transcript as it is. Setting `whenIdle: "reject"` on `submit()` makes an idle session refuse the input with Pi's `ConversationIdle` instead of starting a run; combined with `whenBusy: "steer"` the input joins the running work or is refused, without racing the end of the run.
- Streaming progress is stored in batches (with the next dependent change, and at the latest after `settings.progress.persistWithinMs`, default 1,000 ms), so a crash mid-stream loses up to that much of the stream; `settings: { progress: { persistWithinMs: 0 } }` stores every update at the cost of one storage write each. If the factory passes `onReport` to `Harness.open()`, Pi reports failures there tagged by `kind`, such as `storage_failed`. When a model stream was interrupted, the request counts as a failed attempt under `settings.retry` and Pi calls the model again after the backoff; with no retry left, the run ends unanswered with reason `interrupted`.
- Watching: the view holds the newest 50 entries and grows to 100 before its oldest entries leave; unlike `messages()`, its entries include those before a reset or compaction. `live.run` is set while the session runs; `live.runFailure` stays after a failed run until the next run starts, so check `live.run === undefined` to tell whether it is idle. To send a session over a socket, send `watch.value` once, then each change's `call.ops`; the client applies them with `applyImmutable()` from `@earendil-works/chord/delta`. To render a longer transcript, merge each value into Pi's `ConversationTranscript`, which pages older entries with `session.entries()`; after a client reconnects, pass the transcript's `resume` window to `session.watch()` to get only the entries missed. A watch lives in memory: after the object restarts, open a new watch and send its first value again.
- Input labelled via `entry: { kind, data }` is recorded instead of `pi.user`; the model still sees it as a user message. The kind is only a label, nothing checks it; reserve `pi.` prefixes (use e.g. `app.`). Do not put anything in it you would not let the user send.
- Limitations: no built-in approval step for tool calls (park one with a `beforeTool` hook and deliver the answer with `harness.signal()`, see "Tools that wait"); `abort()` waits for the session to be idle, so a tool ignoring its abort signal keeps it busy; one model request streaming over 15 minutes can be cut off (alarm invocation limit; handoff every 10 minutes); background work is noticed up to 30 seconds late; a running session keeps work in flight, so the object does not drain while Pi runs; Pi Durable cannot delete a conversation yet.
- Deliver signals with `harness.signal()`, not through `harness.pi()`; it schedules the wake-up job before it hands Pi the value.
- Create the registry per object as a class field, not at module scope: Pi keeps every `Harness` subscribed until it closes and an evicted object never closes it.
- Tools: build `parameters` with the schema builders from `@earendil-works/pi-schema` (`obj()`, `str()`, `num()`); type as `ToolRegistration<typeof Parameters>` so `execute` args are typed (Pi validates first). `obj()` rejects properties it does not list unless you pass `{ open: true }`. `api.output()` streams output, `api.details()` sends UI data, `api.memo()` stores values that survive eviction; honor `context.abortSignal`. Calls in one model round run in parallel unless a tool sets `executionMode: "sequential"` (one sequential call makes the round sequential). `replay: "safe"` only when running twice is harmless (read, search, whole-file write).
- Adapted from the official docs: the `fetch_page` example below fetches a model-chosen URL, which is an SSRF risk. The original fetched any `url`; this version restricts to `https:` and an explicit host allowlist (`example.com` is a placeholder).
- Skills: `skills(sources)` from `agents/harness/pi` turns Agent Skills sources from `agents/skills` (Computer Workspace, R2, or manifest) into a Pi extension named `agents.skills` with `activate_skill`, `read_skill_resource`, and a `skills` section. It reads sources once when the factory builds it, so install it in an `async` factory. Tools match Think's, so a skill works in both, and in code mode a script's calls to them record the skill and file they read (see "Read what a code mode script called"). To run skill scripts give the model a shell or Workspace tool.
- Waiting: a tool that waits for a person, a webhook, or another session can park instead of returning a result, and the Durable Object can hibernate while it waits (see "Tools that wait" below). A `beforeTool` hook can park a call until it is approved; an extension can group its tools in Pi's code mode with `namespace: { name, description, instructions }`.
- More of Pi Durable (hooks like `hook(ToolTask, { beforeTool })`, durable custom tasks, wrapping extensions, per-conversation extensions, typed-document state): see the Pi Durable README at https://github.com/earendil-works/pi/tree/main/packages/durable.
- Source: https://developers.cloudflare.com/agents/harnesses/pi/ and https://developers.cloudflare.com/agents/harnesses/pi/extensions/ (cloudflare-docs production 548ef49a0, fetched 2026-12-23)
- Placeholders: in the official "Trace runs" snippets, `models`, `model`, `sessionIdFor()` and `userId` are your own code.
- Upgrading to Agents SDK 0.38: `ai()` throws a `TypeError` for model ids Pi AI 1.11 no longer lists (see [pi-ai.md](../models/pi-ai.md)). If you name a dropped model in a class field, the Durable Object fails to start. A Pi session keeps its model: a session set to a dropped model ends its next run with the reason `no_model` and its inputs settle `unanswered`, so call `session.setModel()` with a listed model.
- Source: https://developers.cloudflare.com/changelog/post/2026-12-22-pi-harness-pi-1-11/ (cloudflare-docs production 548ef49a0, fetched 2026-12-23)
- Distinction: the `Agent` base class is in the sibling agent-class category; Workers AI models come from the cloudflare-ai skill (workers-ai; https://developers.cloudflare.com/workers-ai/).

### Abort a session

`session.abort()` stops the running work, withdraws the inputs queued in the session, and resolves once the session is idle. `harness.abort({ session })` does the same.

From Agents SDK v0.38.0, an abort with no operation id resolves to `{ withdrawn }` instead of `true`, so a check such as `if ((await session.abort()) === true)` stops matching. `withdrawn` lists the queued inputs that the abort withdrew. Use it to give messages back to their senders, or to submit them again:

```ts
const { withdrawn } = await this.harness.session().abort();

for (const { operationId, input } of withdrawn) {
	// returnToSender() is your code.
	await returnToSender(operationId, input);
}
```

Each item in `withdrawn` has these fields:

| Field | Description |
| --- | --- |
| `session` | The session the input was queued on: the aborted session, or a subagent session that its run owned. |
| `operationId` | Its operation, which settles `unanswered` with reason `aborted`. Absent when a tool submitted the input without an id. |
| `input` | What the sender submitted, as Pi's `UserInput`. |
| `whenBusy` | `"followUp"` or `"steer"`. |
| `entry` | The input's own entry kind and data. Absent for plain user input. |

Items from one session are in the order they were submitted. Inputs with `onAbort: "keep"` are not listed. Pi decides the list in the same commit that stops the run, so it includes a message submitted while the abort was on its way.

`abort(operationId)` still resolves to a boolean, which is `false` if the operation had already settled. If the operation had already joined the running work, Pi aborts the whole run; the call resolves to `true` and does not list the other inputs that the abort withdrew.

### Trace runs

Set `tracing` to send Pi's runs to the Agents view in the Cloudflare dashboard as OpenTelemetry GenAI spans (see [tracing.md](../runtime/tracing.md)). Requires `agents` 0.37.0 or later and the Cloudflare CLI (`cf`) (or Wrangler 4.172.0 or later). Before you set `tracing`, turn on agent tracing in your account's Observability settings. Then add an `otlp` binding to your Worker configuration:

```jsonc
{
  "$schema": "./node_modules/wrangler/config-schema.json",
  "otlp": {
    "binding": "OTLP"
  }
}
```

Pass the binding as `exporter`, and pass the factory's options through `instrument`:

```ts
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
```

`exporter` is required. Pass the `otlp` binding, or anything with its `ingest()` method, such as `memoryExporter()` from `agents/observability/pi` in tests. If you set `tracing` but the factory does not use `instrument`, nothing is traced, and the harness logs a warning.

**Content is recorded by default.** Pi records messages, system instructions, tool definitions, tool arguments and results, and error text. This content can contain personal or sensitive data. To record metadata only, set `tracing: { exporter: this.env.OTLP, content: false }`.

Each run is one `invoke_agent` span, with a `chat` span for each model request and an `execute_tool` span for each tool call. Token usage and cost are on the `chat` spans, and subagent runs nest under the tool call that started them. A run interrupted by eviction or a crash keeps its trace when the object resumes. The harness flushes spans automatically. With Workers traces turned on, agent traces also link to the Worker traces that ran them.

The harness fills in identity from the object:

| Field | Attribute | Default | Override |
| --- | --- | --- | --- |
| Agent name | `gen_ai.agent.name` | The object's class name. A subagent is named after the tool that started it. | `agentName` on `PiHarness` |
| Agent ID | `gen_ai.agent.id` | The object's name | `tracing.agentId` |
| Conversation ID | `gen_ai.conversation.id` | Pi's session ID for each conversation, so each session has its own | `tracing.conversationId` |

Name a kind of agent, such as `agentName: "support"`. Do not use an ID or a title your customers choose, because the dashboard groups runs by agent name. Pi's session ID is a UUID that Pi creates with each conversation; every run of a conversation reports the same ID across restarts, a forked conversation gets a new one, and a subagent's runs report their root run's ID.

To use your own ID, set `conversationId` to a string, or to a function that maps the run's Pi conversation number to your session ID:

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
		conversationId: (run) => sessionIdFor(run.conversationId),
	},
});
```

To group usage and cost by user, put the user's ID in `attributes` rather than `conversationId`, because one user has many conversations:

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
		attributes: () => ({ "user.id": userId }),
	},
});
```

`tracing` options:

| Option | Description |
| --- | --- |
| `exporter` | Required. The `otlp` binding, or anything with its `ingest()` method. |
| `agentId`, `conversationId` | Override `gen_ai.agent.id` and `gen_ai.conversation.id`. |
| `attributes` | More attributes on every span of a run, such as a tenant ID. Called once per run, and again if the object restarts mid-run. Return IDs, not content. |
| `content` | All content on or off: messages, system instructions, full tool definitions, tool arguments and results, and error text. On by default. Tool names are always recorded. |
| `messages`, `systemInstructions`, `tools`, `toolCalls`, `errors` | One kind of content each, overriding `content`. For example, `{ errors: false }` records everything except error text. Each takes `true`, `false`, or a function called as spans are written. |
| `onError` | Receives tracing's own warnings, such as a failed export. Defaults to a line on `console.warn`. |

Tracing errors do not fail Pi runs. If a conversation selects its own extensions, include `agents.tracing` to record content, and do not reuse that name for your own extensions. To trace a Pi `Harness` that you open without `PiHarness`, use `piTracing()` from `agents/observability/pi` (see [tracing.md](../runtime/tracing.md)).

### Read what a code mode script called

In Pi's code mode, the model calls the `codemode` tool with a script, and the script calls your tools. The result of the `codemode` tool lists those calls in `details.calls`. Each call has a `name`, a `status`, and its `args` as JSON, cut to 200 characters. From Agents SDK v0.38.0, calls to some of the SDK's tools also have a `subject`, which says what the call acted on and is not cut.

| Tool | `subject` |
| --- | --- |
| `web_fetch` | `{ url }`, plus `finalUrl` when a completed fetch was redirected |
| `web_search` | `{ query }` |
| `activate_skill` | `{ name }` |
| `read_skill_resource` | `{ name?, path }` |

Read it from the tool result in the session's transcript:

```ts
import type { CodemodeToolDetails } from "@earendil-works/pi-durable/codemode";

for (const entry of await this.harness.session().messages()) {
	for (const message of entry.model ?? []) {
		if (message.role !== "toolResult" || message.toolName !== "codemode") {
			continue;
		}
		const details = message.details as CodemodeToolDetails | undefined;
		for (const call of details?.calls ?? []) {
			console.log(call.name, call.subject);
		}
	}
}
```

Pi keeps a `subject` of up to 1,024 characters of JSON. A longer one is dropped, so a `web_fetch` call with a URL of more than about 1,000 characters has none. `finalUrl` is left out if it would exceed the limit. A cancelled call has no `subject`. The `browser` tool has none, because its only argument is the whole script.

### Add a tool and a prompt section

```ts
import type { ToolRegistration } from "@earendil-works/pi-durable";
import { obj, str } from "@earendil-works/pi-schema";

const WordCount = obj({ text: str() });

const wordCount: ToolRegistration<typeof WordCount> = {
	name: "word_count",
	description: "Count the words in a text.",
	parameters: WordCount,
	replay: "safe",
	async execute({ text }) {
		const words = text.split(/\s+/).filter(Boolean).length;
		return { output: [{ type: "text", text: String(words) }] };
	},
};

this.registry.install({
	name: "editor",
	sections: [
		{ key: "preamble", render: () => "You are an editor.", tag: false },
	],
	tools: [wordCount],
});
```

Install in the `harness` factory, before `Harness.open()` (safe to repeat).

### Tool using abort signal and streamed output

Adapted (not in the official docs): restricts the model-chosen URL to https and an allowlist to avoid SSRF, returns non-2xx statuses as text, and reads at most 256 KiB of the page (an example cap) instead of `await response.text()` on an unbounded body; see Notes.

```ts
const FetchPage = obj({ url: str() });
const ALLOWED_HOSTS = new Set(["example.com"]);

const fetchPage: ToolRegistration<typeof FetchPage> = {
	name: "fetch_page",
	description: "Fetch a web page as text.",
	parameters: FetchPage,
	replay: "safe",
	async execute({ url }, api, context) {
		const target = new URL(url);
		if (target.protocol !== "https:" || !ALLOWED_HOSTS.has(target.hostname)) {
			return { output: [{ type: "text", text: "URL not allowed" }] };
		}
		api.output(`fetching ${target.hostname}\n`);
		const response = await fetch(target, {
			signal: context.abortSignal,
			redirect: "manual",
		});
		if (!response.ok || !response.body) {
			return { output: [{ type: "text", text: `HTTP ${response.status}` }] };
		}
		// Read at most 256 KiB of the page into the model context.
		const limit = 256 * 1024;
		const reader = response.body.getReader();
		const chunks: Uint8Array[] = [];
		let total = 0;
		while (total < limit) {
			const { done, value } = await reader.read();
			if (done) break;
			chunks.push(value);
			total += value.byteLength;
		}
		await reader.cancel();
		const bytes = new Uint8Array(total);
		let offset = 0;
		for (const chunk of chunks) {
			bytes.set(chunk, offset);
			offset += chunk.byteLength;
		}
		const text = new TextDecoder().decode(bytes.subarray(0, limit));
		return { output: [{ type: "text", text }] };
	},
};
```

### Submit, wait, and label input

```ts
const receipt = await this.harness.submit("Summarize the latest report", {
	operationId: "report-summary-42",
});

// Later, possibly from another request:
const result = await this.harness.wait(receipt.operationId);
// { operationId, session, status: "done" | "unanswered", text?, reason? }

await this.harness.submit("The deploy was approved. Run the migration.", {
	entry: { kind: "app.approval", data: { approved: true, by: "ben" } },
});
```

### Sessions and watching state

```ts
const session = await this.harness.sessions.create();
await session.submit("Draft a release note");

const fork = await this.harness.sessions.fork(session.id);
const all = await this.harness.sessions.list();
```

```ts
import type { ConversationView, LiveState } from "@earendil-works/pi-durable";

const watch = await this.harness.session().watch();
render(watch.value);

watch.start(async (call) => {
	if (call.kind === "value") render(call.value);
});

function render(view: ConversationView) {
	// A session that has never run has no pi.live yet.
	const live = (view.docs["pi.live"] ?? {}) as LiveState;
	drawEntries(view.entries);
	if (live.generation?.message) drawStreaming(live.generation.message);
	if (live.runFailure) drawFailure(live.runFailure);
}

// When the client goes away:
await watch.stop();
```

`render`, `drawEntries`, `drawStreaming`, and `drawFailure` are your own functions (WebSocket, HTTP, or RPC transport).

### Seed a session with an existing history

To start a session from a chat history your application already has, write the history into the session's transcript in the commit that creates the session. `harness.root()`, `sessions.create()`, and `sessions.fork()` take two options: `agent` (Pi's `AgentChange`, such as `instructions` or `thinkingLevel`; applied over `defaults` for the root and `create()`, over the forked session's configuration for a fork; `undefined` keeps the value underneath, `null` clears it) and `init` (Pi's `ConversationInit`, `(tx, conversationId) => ...`; runs inside the creating commit after `agent`; append one entry per message with `tx.appendEntry()`; if it throws, the commit fails and the session is not created). Use Pi's own entry kinds (`UserEntry`, `AssistantEntry`, `ToolResultEntry`, with an empty `diagnostics` list); an assistant message needs `usage`, so give an imported message zeros. `harness.root()` returns the root session and `created`: when the root already exists, nothing is written, `init` does not run, and `created` is `false`. A fork's `init` appends after the history that the fork copies.

```ts
import type {
	Api,
	AssistantMessage,
	Model,
	Usage,
} from "@earendil-works/pi-ai";
import {
	AssistantEntry,
	ToolResultEntry,
	UserEntry,
	type ConversationInit,
} from "@earendil-works/pi-durable";

const NO_USAGE: Usage = {
	input: 0,
	output: 0,
	cacheRead: 0,
	cacheWrite: 0,
	totalTokens: 0,
	cost: { input: 0, output: 0, cacheRead: 0, cacheWrite: 0, total: 0 },
};

// The history, one entry per message, as `model` wrote it.
function history(model: Model<Api>): ConversationInit {
	const answer = (
		content: AssistantMessage["content"],
		stopReason: AssistantMessage["stopReason"],
	): AssistantMessage => ({
		role: "assistant",
		content,
		api: model.api,
		provider: model.provider,
		model: model.id,
		usage: NO_USAGE,
		stopReason,
		timestamp: Date.now(),
	});
	return async (tx, conversationId) => {
		const timestamp = Date.now();
		await tx.appendEntry(UserEntry, conversationId, {
			model: [
				{ role: "user", content: "How many words is the draft?", timestamp },
			],
		});
		await tx.appendEntry(AssistantEntry, conversationId, {
			model: [
				answer(
					[
						{
							type: "toolCall",
							id: "call-1",
							name: "word_count",
							arguments: { text: "The quick brown fox" },
						},
					],
					"toolUse",
				),
			],
		});
		await tx.appendEntry(ToolResultEntry, conversationId, {
			model: [
				{
					role: "toolResult",
					toolCallId: "call-1",
					toolName: "word_count",
					content: [{ type: "text", text: "4" }],
					isError: false,
					timestamp,
				},
			],
			data: { diagnostics: [] },
		});
		await tx.appendEntry(AssistantEntry, conversationId, {
			model: [
				answer([{ type: "text", text: "The draft is 4 words long." }], "stop"),
			],
		});
	};
}

// In the Durable Object:
const { session, created } = await this.harness.root({
	agent: { instructions: "You are an editor." },
	init: history(this.ai("@cf/deepseek-ai/deepseek-v4.1-flash-1017")),
});
if (!created) {
	// The root already existed, so the history was not written.
}
await session.prompt("Make it longer.");
```

### Tools that wait

A Pi tool can return a "tool park" (Pi's `ToolPark` type) instead of a result, saying what the call is waiting for: a signal, a deadline, or both. Pi stores it with the call, and when the signal arrives or the deadline passes, Pi runs `execute()` again with the same arguments. While parked, the call holds no invocation, so the Durable Object can hibernate or be evicted. A tool that waits for a person's answer, in this order on each run: (1) check for the answer with `api.readSignal()`, (2) if none, show the question with `api.taskId`, (3) return a tool park that names the signal key.

```ts
import { defineSignal } from "@earendil-works/pi-durable";
import { obj, str } from "@earendil-works/pi-schema";

const Answer = defineSignal({
	name: "app.answer",
	version: 1,
	schema: obj({ text: str() }),
});

// In the tool's execute(args, api, context):
// 1. Check for the answer. After the wake, it is there.
const answer = await api.readSignal(Answer, "answer", context);
if (answer?.kind === "value") {
	return { output: [{ type: "text", text: answer.value.text }] };
}
// 2. No answer yet: show the question, with the task id to answer it with.
// showQuestion() is your code, for example a message to the user's client.
await showQuestion(api.taskId, args.question);
// 3. Park until a value arrives for the "answer" key.
return { kind: "sleep", signals: [Answer.key("answer")] };

// Later, in your agent, with the task id the question was shown with:
await this.harness.signal(taskId, Answer, "answer", { text: "Yes" });
```

The signal key (`"answer"` here) must be the same in `readSignal()`, `Answer.key()`, and `harness.signal()`. A tool park can also set `until` (a time on Pi's clock such as `api.now()` plus two hours); after the deadline `readSignal()` returns `{ kind: "expired" }`, so handle that case before showing the question again. `harness.signal()` returns `delivered`, or `duplicate`, `invalid`, `closed`, or `not_found`; it schedules the wake-up job before it hands Pi the value. Deliver signals through `harness.signal()`, not `harness.pi()`. A tool park is `{ kind: "sleep", signals, until }` or `{ kind: "wait", on, policy }` (wait for tasks the call owns), and either can carry a `checkpoint` that the next run reads as `api.checkpoint`; a result has no `kind`.

- Cancelling: a tool can have a `cancel()` function, which Pi runs when a parked call is aborted.
- Gates: a `beforeTool` hook can return `{ sleep: { signals, until } }` to park a call before it runs, for example until a person approves it. A hook's result nests `signals` and `until` under `sleep`, unlike a tool park. Pi runs the hook again on every wake and whenever the harness reopens, so keep it idempotent.
- Waiting on nested calls: start them with `api.executeTool(name, args, context, { key, wait: false })`, park with `{ kind: "wait", on: [taskId], policy: "any" }`, and read `api.wake.ended` after the wake.
- A parked call's slot in `pi.live` is `sleeping` or `waiting`; its operation stays `running` in `pending()` and `busy()` is `true`.
- A tool park that breaks a rule ends the call with an `invalid_park` error (a `kind` that is not `sleep` or `wait`, a `sleep` with no `signals` and no `until`, a signal key that already woke the call or expired, a `wait` on a task the call does not own).
- This is not the `parked` status that `pending()` showed in Agents SDK 0.31.0 and 0.32.0 (a task stopped by Pi's restart limit, removed in 0.33.0).

#### Wait for a subagent

To have a tool wait for another session's answer, create a session owned by the call, submit to it with `notify`, and park on Pi's `SubmissionSettled` signal under the same key (Pi's own subagent pattern). The child is owned by the call, so aborting the parent stops the child too, and a rerun finds the same child and submission (`requestId`). `session.submit()` and `session.continue()` take the same `notify` option.

```ts
import type { AssistantMessage } from "@earendil-works/pi-ai";
import { SubmissionSettled } from "@earendil-works/pi-durable";

// Inside a tool's execute({ task }, api, context):
const state = await api.readSignal(SubmissionSettled, "answered", context);
if (state?.kind === "value") {
	const settled = state.value;
	if (settled.status !== "done" || settled.type === "write") {
		return {
			output: [{ type: "text", text: `Subagent ended: ${settled.status}` }],
			isError: true,
		};
	}
	const answer = await api.commit((tx) => tx.entry(settled.answer), context);
	const message = answer?.model?.[0] as AssistantMessage | undefined;
	if (message === undefined) {
		return {
			output: [{ type: "text", text: "Subagent gave no answer" }],
			isError: true,
		};
	}
	return { output: message.content.filter((part) => part.type === "text") };
}
// The call's own child: found again on a rerun, stopped with the call.
const child = await api.commit(async (tx) => {
	const existing = (await tx.scanConversations({ ownerTaskId: api.taskId }, 1))
		.items[0];
	if (existing !== undefined) return existing.id;
	const created = await tx.createConversation({
		ownership: { kind: "task", taskId: api.taskId },
	});
	return created.id;
}, context);
const conversation = await api.conversation(child, context);
await conversation?.submit(
	{
		type: "input",
		content: task,
		requestId: `subagent:${api.taskId}`,
		notify: { taskId: api.taskId, key: "answered" },
	},
	context,
);
return { kind: "sleep", signals: [SubmissionSettled.key("answered")] };
```

### Skills extension

Adapted (not in the official docs): the factory body is completed with the model setup and `return Harness.open(...)` from the main example; the source ends the factory with a comment and returns nothing. See Notes.

```ts
import { skills } from "agents/harness/pi";
import { manifest } from "agents/skills";

const handbook = manifest({
	id: "handbook",
	skills: [
		{
			name: "release-notes",
			description: "Write release notes.",
			body: "One line per change.",
		},
	],
});

harness = new PiHarness({
	harness: async ({ storage, context, onWake }) => {
		this.registry.install(await skills([handbook]));
		const models = createModels();
		models.setProvider(this.ai.provider);
		return Harness.open(
			storage,
			{ models, registry: this.registry, onWake },
			context,
		);
	},
	defaults: { model: this.ai("@cf/deepseek-ai/deepseek-v4.1-flash-1017") },
});
```

## Related

- [overview.md](./overview.md)
- [opencode.md](./opencode.md)
- [think-overview.md](./think-overview.md)
