---
source: https://docs.grok.com/developers/sdk/typescript/responses
---

# Multi-turn conversations and compaction

Responses are not stored on SpaceXSI servers by default. Use `response.toInput()` to carry model output, including encrypted reasoning content, into the next turn.

## Signature / Usage

```typescript
import { randomUUID } from 'node:crypto';
import { type InputItem, Grok } from '@grok/sdk';

const client = new Grok();
const promptCacheKey = `conversation:${randomUUID()}`;
const input: Array<InputItem> = [
  { role: 'user', content: 'My name is Ada. Remember it.' },
];

const first = await client.responses.create({
  model: 'grok-4.7',
  input,
  prompt_cache_key: promptCacheKey,
});

const second = await client.responses.create({
  model: 'grok-4.7',
  input: [
    ...input,
    ...first.toInput(),
    { role: 'user', content: 'What is my name?' },
  ],
  prompt_cache_key: promptCacheKey,
});

console.log(second.toText());
```

```typescript
const first = await client.responses.create({
  model: 'grok-4.7',
  input: 'My name is Ada. Remember it.',
  store: true,
});

const second = await client.responses.create({
  model: 'grok-4.7',
  input: 'What is my name?',
  previous_response_id: first.id,
  store: true,
});
```

```typescript
const compacted = await client.responses.compact({
  model: 'grok-4.7',
  input: [
    ...input,
    ...first.toInput(),
    { role: 'user', content: 'What is my name?' },
    ...second.toInput(),
  ],
});

const third = await client.responses.create({
  model: 'grok-4.7',
  input: [
    ...compacted.output,
    { role: 'user', content: 'Spell my name backwards.' },
  ],
  prompt_cache_key: promptCacheKey,
});

console.log(third.toText());
```

## Notes

- Reuse a single `prompt_cache_key` across turns in the same conversation to improve prompt cache routing; use a distinct key for each unrelated conversation.
- To continue a server-stored response by ID instead, opt in to storage with `store: true` and pass `previous_response_id`.
- Compaction: every stateless turn resends history. `client.responses.compact()` compacts a conversation into an encrypted item; start the next input with `compacted.output`. Pass `compacted.output` unchanged and append new turns after it. The conversation must still fit within the model's context window when compacted. `compacted.usage` reports the tokens used by compaction, and `dropped_message_count` reports how many messages it replaced.
- The compaction example continues the `toInput()` example above. See https://docs.grok.com/developers/advanced-api-usage/context-compaction.
- Source: https://docs.grok.com/developers/sdk/typescript/responses (retrieved 2026-12-07)

## Related

- [Response storage](./response-storage.md)
- [Working with responses](./working-with-responses.md)
