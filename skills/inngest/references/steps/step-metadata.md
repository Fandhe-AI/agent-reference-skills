# step.metadata

Step tool that attaches custom key-value metadata to a function run. Like every step tool it takes a memoization ID, executes exactly once, and appears as its own step in the trace. Shown in the Inngest dashboard trace view.

## Signature / Usage

Setup: add `metadataMiddleware()` to the Inngest client. This makes `step.metadata()` available in function handlers and `inngest.metadata` on the client.

```ts
import { Inngest } from "inngest";
import { metadataMiddleware } from "inngest/experimental";

const inngest = new Inngest({
  id: "my-app",
  middleware: [metadataMiddleware()],
});
```

```ts
await step.metadata("record-payment-info").set({
  paymentId: charge.id,
  processor: "stripe",
  amount: event.data.amount,
});
```

Add metadata without creating an extra step, from inside `step.run()` (batched with the step output):

```ts
const user = await step.run("fetch-user", async () => {
  const user = await fetchUser(event.data.userId);
  // Batched with the step output, no additional step created
  await inngest.metadata.set({ company: user.company });
  return user;
});
```

Batch several writes in one memoized step with `.do()`:

```ts
await step.metadata("update-all-statuses").do(async (builder) => {
  await builder.set({ phase: "started", initiator: "system" }, "workflow");
  await builder.set({ estimatedDuration: 30 }, "timing");
  await builder.set({ region: "us-east-1" }, "infra");
});
```

Scope to a run, step, or extended trace span, or write to a different run:

```ts
// Explicitly scope to the current run (same as default)
await step.metadata("run-status").run().set({
  priority: "high",
});

// Scope to a specific step by its ID
await step.metadata("step-annotation").step("process-data").set({
  recordsProcessed: 1500,
});

// Scope to an extended trace span
await step.metadata("span-details").span(spanId).set({
  externalCallDuration: 230,
});
```

Write to a different run from a separate function:

```ts
await step.metadata("record-score")
  .run(event.data.runId)
  .set({
    qualityScore: score.quality,
    relevanceScore: score.relevance,
    evaluatedAt: Date.now(),
  });
```

From outside a function:

```ts
await inngest.metadata.run(runId).set({
  approvedBy: "admin@example.com",
  approvalTimestamp: Date.now(),
});
```

### Writes replace values by kind

Each write replaces all of the values for its kind on its target (a run, step, or span). The latest write for a kind wins. Keys from earlier writes to the same kind are not kept.

```ts
await step.metadata("status-1").set({ status: "processing", attempt: 1 });
await step.metadata("status-2").set({ status: "done" });
// The run's "default" metadata is now { status: "done" }
```

To keep values together, send everything for a kind in a single `.set()` call. To write values independently, give each group its own kind:

```ts
await step.metadata("status").set({ status: "done" }, "status");
await step.metadata("attempts").set({ attempt: 1 }, "attempts");
// Both kinds are kept
```

## Options / Props

| Name (`MetadataBuilder` returned by `step.metadata(memoId)`) | Type | Description |
|------|------|-------------|
| `.run(id?)` | `(id?: string) => MetadataBuilder` | Scope to a run. Omit `id` for the current run. |
| `.step(id?)` | `(id?: string) => MetadataBuilder` | Scope to a step. Omit `id` for the current step. Defaults to the current or latest attempt. |
| `.span(id)` | `(id: string) => MetadataBuilder` | Scope to an extended trace span. |
| `.set(values, kind?)` | `(values: Record<string, unknown>, kind?: string) => Promise<void>` | Set the metadata for `kind` on the target, replacing any values previously written for that kind. `kind` defaults to `"default"`. |
| `.update(values, kind?)` | `(values: Record<string, unknown>, kind?: string) => Promise<void>` | **Deprecated.** Use `.set()`. See `.update()` (deprecated) under Notes. |
| `.do(fn)` | `(fn: (builder: MetadataBuilder) => Promise<void>) => Promise<void>` | Send multiple writes in a single memoized step. |

`inngest.metadata` is the client-level builder with the same scoping methods, `.set()`, and the deprecated `.update()`, but without `.do()`. It can be called inside `step.run()`, in the function body, or from external contexts.

Scopes:

| Scope | Builder method | Default when... |
|-------|----------------|-----------------|
| `run` | `.run(id?)` | Outside `step.run()` |
| `step` | `.step(id?)` | Inside `step.run()` |
| `extended_trace` | `.span(id)` | Never (must be explicit) |

Kinds (second argument of `.set()`):

| Kind string | Stored as | Dashboard label |
|-------------|-----------|-----------------|
| omitted or `"default"` | `userland.default` | User Metadata |
| `"billing"` | `userland.billing` | User Metadata (billing) |
| `"analytics"` | `userland.analytics` | User Metadata (analytics) |

Built-in (read-only, platform-managed) kinds:

| Kind | Label in dashboard | Description |
|------|--------------------|-------------|
| `inngest.ai` | AI Metadata | LLM/AI metadata, including input/output tokens, model, latency, and cost when available |
| `inngest.http` | HTTP Metadata | HTTP request details: method, status code, request/response sizes |
| `inngest.http.timing` | HTTP Timing | Timing breakdown: DNS, TCP, TLS, TTFB, transfer |
| `inngest.response_headers` | Response Headers | HTTP response header key-value pairs |
| `inngest.warnings` | Warnings | Warning messages from the execution engine |

Size limits (enforced server-side):

| Limit | Maximum | Description |
|-------|---------|-------------|
| Per write | 64 KB | Maximum size of a single metadata write (span) |
| Per run | 1 MB | Cumulative size of all metadata across the run |

## Notes

- Builder methods are chainable and self-removing: after `.run()` you cannot also call `.step()` on the same builder.
- Without an explicit scope, `.set()` auto-detects: inside `step.run()` it targets the current step's attempt; outside it targets the `run` scope.
- Metadata is always attached at the step attempt level. Each retry attempt gets its own metadata; previous attempts' metadata is preserved.
- Replace-only: each write replaces all of the values for its kind on its target. You cannot update or delete individual metadata keys, so send the full set of values for a kind each time.
- The `inngest.*` kind namespace is reserved for system use; custom kinds must not use this prefix.
- Size is the sum of `len(key) + len(JSON.stringify(value))` per entry. Exceeding a limit returns HTTP `413` (`"Metadata span exceeds maximum size of 64KB"` / `"Cumulative metadata size exceeds limit"`) which surfaces as an exception in the function. For large payloads, store the data externally and attach only a reference ID or URL.
- `inngest.metadata.set()` in the function body outside `step.run()` is not durable: it re-fires on every re-execution. Use `step.metadata()` or call it inside `step.run()`.
- When targeting a different run, the write is sent via REST API (not batched).
- TypeScript SDK only; Python and Go support is planned but not yet available.
- Automatic extraction of AI metadata from OpenTelemetry spans is on by default; set `aiMetadata: false` on the Inngest client to opt out.
- Imported from `inngest/experimental` (v4 reference).
- Source: https://www.inngest.com/docs-markdown/durable-execution/primitives/metadata and https://www.inngest.com/docs-markdown/reference/typescript/v4/functions/metadata (retrieved 2026-12-24).

### `.update()` (deprecated)

> Warning: `.update()` is deprecated. Use `.set()` instead.

`.update(values, kind?)` takes the same arguments as `.set()` and its writes also replace the values for that kind on the target. The only difference is that calls to `.update()` for the same kind and target within a single step are merged into one write before they are sent:

```ts
await step.metadata("progress").do(async (builder) => {
  await builder.update({ phase: "started" });
  await builder.update({ initiator: "system" });
  // Sent as one write: { phase: "started", initiator: "system" }
});
```

Calls in different steps, and calls sent through the Inngest API (for example, targeting another run, another step, or a span, or calling `inngest.metadata` from outside a function), are not merged. Each one replaces the values written by the previous one.

To migrate, replace `.update()` with `.set()`. If you relied on separate `.update()` calls adding keys to the same kind, combine the values into a single `.set()` call, or split them into separate kinds.

## Related

- [step.run](./step-run.md)
- [step.sleep](./step-sleep.md)
- [step.waitForEvent](./step-wait-for-event.md)
