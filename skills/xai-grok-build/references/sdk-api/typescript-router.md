---
source: https://docs.grok.com/build/agents-window/sdk/typescript
---

# TypeScript SDK: Grok Build Router

Grok Build Router selects a model for each Auto request. In the SDK, Router is the `auto-smart` model with an `optimize_for` parameter.

## Signature / Usage

```typescript
import { Agent } from "@cursor/sdk";

await using agent = await Agent.create({
  apiKey: process.env.CURSOR_API_KEY!,
  model: {
    id: "auto-smart",
    params: [{ id: "optimize_for", value: "balanced" }],
  },
  local: { cwd: process.cwd() },
});

const run = await agent.send("Find and fix the failing authentication test");
const result = await run.wait();

console.log(result.status);
console.log(result.requestId);
```

### Discover Router in the model catalog

```typescript
import { Cursor, type ModelSelection } from "@cursor/sdk";

const models = await Cursor.models.list();
const router = models.find((model) => model.id === "auto-smart");
const optimizeFor = router?.parameters?.find(
  (parameter) => parameter.id === "optimize_for",
);

if (!router || !optimizeFor) {
  throw new Error(
    "Cursor Router is not available for this API key. Verify that Router is enabled for the key's team.",
  );
}

const requestedMode = "balanced";
const allowedValues = new Set(
  optimizeFor.values.map(({ value }) => value),
);

if (!allowedValues.has(requestedMode)) {
  throw new Error(
    `Router mode "${requestedMode}" is not enabled for this team.`,
  );
}

const model: ModelSelection = {
  id: router.id,
  params: [{ id: optimizeFor.id, value: requestedMode }],
};
```

### Switch modes per run

```typescript
const run = await agent.send("Handle this complex migration", {
  model: {
    id: "auto-smart",
    params: [{ id: "optimize_for", value: "intelligence" }],
  },
});
```

## Options / Props

| Product label | SDK value |
| :--- | :--- |
| Cost | `cost` |
| Balance | `balanced` |
| Intelligence | `intelligence` |

| Selection | Meaning |
| :--- | :--- |
| `auto-smart` with `optimize_for` | Grok Build Router. Use this when you want Cost, Balance, or Intelligence. |
| `{ id: "auto" }` | Server-selected Auto fallback when a specific model is missing from the catalog. Prefer `auto-smart` when you need an explicit Router mode. |
| Omitting `optimize_for`, or sending `default` | Not a supported Router contract. Always discover allowed values and pass `cost`, `balanced`, or `intelligence`. |

## Notes

- Router is available on Teams and Enterprise. Enterprise admins must enable Router for the team before `auto-smart` appears in the catalog.
- The Grok Build SDK is an agent SDK, not a standalone model-inference or chat-completions API. Grok Build does not currently document a raw Router endpoint for arbitrary model calls.
- Use **Balance** in product copy. Use `balanced` only as the SDK wire value. Always pass `optimize_for`.
- Per-run model overrides are sticky. Later sends without an override keep using the new selection.
- Billing: all Auto modes bill at the list price of the model each request is routed to; the underlying model can change between requests (prefer a fixed model id for reproducible comparisons); Enterprise model allowlists shape the routing pool. Blocking every model a mode routes to sends requests back to classic Auto routing.
- Troubleshooting a missing Router: call `Cursor.models.list()`; confirm `auto-smart` is present and `optimize_for` includes the value you want; confirm Router is enabled for the team tied to the API key (and the key is in the intended team context for multi-team users); check team model-access policy.
- Source: https://docs.grok.com/build/agents-window/sdk/typescript (retrieved 2026-12-24)

## Related

- [Creating agents](./typescript-create-agent.md)
- [Cursor namespace](./typescript-cursor-namespace.md)
- [Python SDK](./python-sdk.md)
