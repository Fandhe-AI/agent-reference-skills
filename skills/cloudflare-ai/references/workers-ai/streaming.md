---
source: https://developers.cloudflare.com/workers-ai/configuration/bindings/
---

# Streaming

Pass `stream: true` to `env.AI.run()` to receive results as they are generated.

## Signature / Usage

`@cf/meta/llama-3.1-8b-instruct` was deprecated on 2026-05-30 and is not in the model catalog (see Notes).

```javascript
const answer = await env.AI.run('@cf/meta/llama-3.1-8b-instruct', {
    prompt: "What is the origin of the phrase 'Hello, World'",
    stream: true
});

return new Response(answer, {
    headers: { "content-type": "text/event-stream" }
});
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| stream | boolean | — | Returns a stream of results as they are available. |

## Notes

- JSON Mode currently does not support streaming.
- OpenAI-compatible Responses requests (GPT-OSS) must use `stream: false`.
- Embedded function calling can stream only the final response (`streamFinalResponse`).
- Tool-using Vercel AI SDK `streamText` usage lives in the ai-sdk page; the `ai` package API itself belongs to vercel-ai-sdk.
- `@cf/meta/llama-3.1-8b-instruct` is kept as the official docs publish it, but it was deprecated on 2026-05-30 and is not in the model catalog (pin 41582ade); use a listed model instead. Of the replacements the announcement recommends, `@cf/zai-org/glm-4.7-flash` and `@cf/google/gemma-4-26b-a4b-it` are still listed. Source: https://developers.cloudflare.com/changelog/post/2026-05-08-planned-model-deprecations/ (fetched 2026-12-24).

## Related

- [Binding and env.AI.run()](./bindings-and-run.md)
- [JSON Mode](./json-mode.md)
- [Embedded function calling](./embedded-function-calling.md)
- [OpenAI compatibility](./openai-compatibility.md)
- [AI SDK](./ai-sdk.md)
