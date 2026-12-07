---
source: https://docs.grok.com/developers/model-capabilities/text/best-practices
---

# Best practices guide

Practices for Grok text and reasoning models: which API to use, carrying encrypted reasoning across turns, prompt caching, and starting settings.

## Signature / Usage

Multi-turn loop that carries encrypted reasoning forward and reuses one `prompt_cache_key` (OpenAI SDK, `store=False`):

```python
for turn in turns:
    history.append({"role": "user", "content": turn})
    stream = client.responses.create(
        model="grok-4.7",
        input=history,
        reasoning={"effort": "high"},
        temperature=0.7,
        top_p=0.95,
        include=["reasoning.encrypted_content"],
        store=False,
        stream=True,
        extra_body={"prompt_cache_key": conversation_id},
    )
    response = None
    for event in stream:
        if event.type == "response.output_text.delta":
            print(event.delta, end="", flush=True)
        elif event.type in ("response.completed", "response.incomplete"):
            response = event.response
    print()
    # Append every output item, including reasoning items with encrypted_content.
    history.extend(response.output)
    print(f"Cached tokens: {response.usage.input_tokens_details.cached_tokens}")
```

Agent loop: append the whole `output` array, then `function_call_output` items:

```python
    input_items.extend(response.output)
```

xAI SDK cache routing:

```python
    metadata=(("x-grok-conv-id", conversation_id),),
```

## Options / Props

| Setting | Recommendation |
|---|---|
| API | Use the Responses API. Chat Completions is deprecated. |
| Multi-turn history | Send the encrypted reasoning content back to the API with every turn. |
| Prompt caching | Give each conversation its own `prompt_cache_key`, and only append to the conversation. |
| Reasoning effort | Set it explicitly on every request, and record it with every result. |
| Streaming and timeouts | Prefer streaming. Allow at least 900 seconds per request, and 1800 seconds or more for long-running evals. |
| Output length | Set `max_output_tokens` above your longest expected answer, or leave it at its 128,000-token default. |
| Sampling | Set `temperature` to 0.7 and `top_p` to 0.95, and don't stray far from them. |

## Notes

- Chat Completions has no field for encrypted reasoning, so multi-turn or tool-calling conversations through it discard earlier thinking; new capabilities arrive on the Responses API first.
- Two ways to keep reasoning: chain with `previous_response_id` while `store` is on (reasoning is stored and restored), or manage history yourself with `store: false`, `include: ["reasoning.encrypted_content"]`, and append every output item to the next `input`.
- Reasoning is most often dropped when code appends only `output_text` as a plain assistant message, edits/reorders/filters output items, or rebuilds the conversation in a Chat Completions `messages` format. Pass output items back exactly as received.
- Prompt caching is automatic; cached input tokens are billed at a lower rate. The cache matches the input from the start (prefix). Reuse one `prompt_cache_key` (for example a UUID or session ID) per conversation; with the xAI SDK send it as `x-grok-conv-id` gRPC metadata. Only append to the conversation, send encrypted reasoning back unchanged (leaving it out is the most common cause of cache misses), and put static content first. Check `usage.input_tokens_details.cached_tokens`; cache hits are not guaranteed.
- For long agent loops, WebSocket mode reduces per-turn latency and context compaction keeps long conversations within the context window (see the advanced API usage docs).
- The Vercel AI SDK carries encrypted reasoning automatically when you chain with `previousResponseId`.
- This is the xAI Grok API, which is OpenAI-compatible; the OpenAI API itself is covered by the openai-api-core skill.
- Source: https://docs.grok.com/developers/model-capabilities/text/best-practices (retrieved 2026-12-07)

## Related

- [Request configuration for reasoning models](./request-configuration.md)
- [Evaluating Grok models](./evaluation.md)
- [Encrypted reasoning content](./encrypted-reasoning.md)
- [Migrating from Chat Completions](./comparison.md)
