---
source: https://docs.grok.com/developers/sdk/typescript/responses
---

# Response storage and priority processing

The SDK defaults to `store: false` on `responses.create()`. Pass `store: true` to retrieve, inspect, continue, or delete a response by ID. `service_tier` selects priority processing.

## Signature / Usage

```typescript
const stored = await client.responses.create({
  model: 'grok-4.7',
  input: 'Save this response.',
  store: true,
});

const fetched = await client.responses.get(stored.id);
const inputItems = await client.responses.inputItems.list(stored.id);
await client.responses.delete(stored.id);
```

```typescript
const response = await client.responses.create({
  model: 'grok-4.7',
  input: 'Explain the Riemann hypothesis in one paragraph.',
  service_tier: 'fast',
});

console.log(response.service_tier);
```

## Notes

- The `store: false` SDK default differs from the REST API wire default (`true`). With storage disabled, the SDK automatically requests `reasoning.encrypted_content` so `response.toInput()` preserves reasoning state across turns.
- Encrypted reasoning items can be large: `grok-4.20-multi-agent` sends the state of all its agents in one stream event. Each stream event, like a buffered JSON response, is bounded by `maxResponseBodyBytes` (32 MiB by default).
- Priority processing: set `service_tier` to `'priority'` or `'fast'` for lower latency at priority rates. Both values behave identically: models with a fast deployment use that deployment and its rates, and other models prioritize the request ahead of standard traffic. Check `response.service_tier` to confirm the tier. See https://docs.grok.com/developers/advanced-api-usage/priority-processing.
- Source: https://docs.grok.com/developers/sdk/typescript/responses (retrieved 2026-12-07)

## Related

- [Multi-turn conversations](./multi-turn-conversations.md)
- [Client configuration](./client-configuration.md)
