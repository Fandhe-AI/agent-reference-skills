---
source: https://docs.grok.com/cookbook/examples/prompt-caching
---

# Prompt Caching

Cookbook app that plays the same 30-message chat three ways and charts what each turn costs, to show what prompt caching needs and what silently breaks it.

## Signature / Usage

Run the web app (Node.js 22.13 or later; `XAI_API_KEY` in `.env` at the repo root or exported):

```bash
cd examples/prompt-caching/typescript
npm install
npm run web
```

Run it from the terminal instead:

```bash
npm start
```

## Notes

- Paths are relative to the root of the official cookbook repository, xai-cookbook (https://github.com/xai-org/xai-cookbook); `cd examples/prompt-caching/typescript` assumes you start there.
- Caching needs a prompt that starts the way the previous one did. Putting the current time at the top of the system prompt made the same chat cost 2.2 to 2.9 times as much in the source's runs; put it at the top of the latest message instead.
- `sendMessage()` streams from `grok-4.7`, sets `prompt_cache_key` to `chat:` plus the chat ID, uses a low reasoning effort, and adds `response.toInput()` to the chat so Grok's encrypted reasoning items carry over between turns.
- Cached tokens are reported in `usage.input_tokens_details.cached_tokens`; `usage.cost_usd` reports the billed total. `client.models.language.get()` returns the per-token rates used to price each part.
- `client.responses.compact()` returns a single encrypted item that must come first in the next input (anything before it, `instructions` included, is dropped by the API). The turn after a compaction misses the cache, and the source found compaction cost more than it saved on a short chat.
- Cached counts were multiples of 128 tokens. `prompt_cache_key` makes a cache hit likelier, not certain.
- The SDK's `onRequest` hook records when each attempt starts, so a rate-limit retry does not count as a slow first token.
- Source: https://docs.grok.com/cookbook/examples/prompt-caching (retrieved 2026-12-07)

## Related

- [Prompt caching](../references/advanced/prompt-caching.md)
- [Prompt caching: how it works](../references/advanced/prompt-caching-how-it-works.md)
- [Context compaction](../references/advanced/context-compaction.md)
- [Encrypted reasoning](../references/text/encrypted-reasoning.md)
