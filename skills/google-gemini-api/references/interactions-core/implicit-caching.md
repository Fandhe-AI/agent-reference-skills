---
source: https://aistudio.google.com/docs/caching
---

# Context caching (implicit)

Implicit caching is enabled by default for Gemini 2.5 and newer models. It reuses matching prompt prefixes with no setup calls or storage fees; cached input tokens cost 95% less on Gemini 4 models and up to 90% less on Gemini 3 and 2.5 models.

## Signature / Usage

Two requests that share a prefix above the minimum; the second reports the cache hit:

```python
from google import genai

client = genai.Client()

# Build a shared prefix above the 4,096-token minimum for Gemini 4.
shared_manual = "\n".join(
    f"Policy {i}: Standard SLA response time is 4 hours for tier {i % 3 + 1} "
    "accounts. Escalate billing disputes above $5,000 to regional finance."
    for i in range(1, 351)
)

system_instruction = "Answer policy questions concisely using only the manual."

# First call populates the implicit cache.
client.interactions.create(
    model="gemini-4-neon",
    system_instruction=system_instruction,
    input=f"{shared_manual}\n\nQuestion: What is the SLA response time?",
)

# Second call reuses the identical prefix.
second = client.interactions.create(
    model="gemini-4-neon",
    system_instruction=system_instruction,
    input=f"{shared_manual}\n\nQuestion: Where do billing disputes above $5,000 go?",
)

cached = second.usage.total_cached_tokens or 0
total_in = second.usage.total_input_tokens or 1
print(f"Answer: {second.output_text}")
print(f"Cached tokens: {cached} / {total_in} ({cached / total_in:.1%})")
```

Disable new cache writes on a request (takes effect when paid cache writes begin on January 12, 2027):

```python
from google import genai

client = genai.Client()

# Disable new cache writes for this turn.
interaction = client.interactions.create(
    model="gemini-4-neon",
    input="Summarize this unique document: ...",
    cache_control={"mode": "off"},
)

print(interaction.output_text)
```

```bash
curl -s -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gemini-4-neon",
    "input": "Summarize this unique document: ...",
    "cache_control": { "mode": "off" }
  }'
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `usage.total_cached_tokens` | integer | Number of input tokens that were cache hits |
| `cache_control` | object | `{"mode": "off"}` disables new cache writes for that turn; cached reads of existing prefixes still apply. Input-only and not inherited across `previous_interaction_id` turns |

| Model | Minimum input tokens | Cache discount | Storage fee |
| --- | --- | --- | --- |
| `gemini-4-neon`, `gemini-4-carbon`, `gemini-helium`, `gemini-4-hydrogen` | 4,096 | 95% (all tiers) | None |
| `gemini-live-1` | Automatic (session prefix) | 95% (Standard; implicit only) | None |
| `gemini-live-duplex-1` | Automatic (thinking tokens) | 95% (Standard; implicit only) | None |
| `gemini-3.8-flash`, `gemini-3.6-flash` | 4,096 | 90% (all tiers) | None |
| `gemini-3.1-pro-preview` | 4,096 | 90% (Standard, Priority), 80% (Flex, Batch) | None |

Gemini 2.5 models need at least 2,048 input tokens.

## Notes

- Availability: the Interactions API and Gemini 4 models support implicit caching only. Explicit caching is available on `generateContent` with Gemini 3 and 2.5 models (see the explicit-caching page in the generate-content category).
- Retention is best-effort: up to 24 hours in memory. Gemini 4 models may also keep evicted prefixes in encrypted durable storage (SSD) for up to 12 hours at no storage fee; projects with an approved zero data retention exception stay on in-memory caching.
- From January 12, 2027 on all Gemini 4 models: cache writes are billed at 1.25x the service tier's base input rate, and written context stays eligible for the 95% read discount for a default minimum TTL of 5 minutes. Gemini 3 and earlier models and the Batch API are not part of this change.
- On Gemini 4, order requests from static to volatile (`thinking_level`, non-deferred `tools`, `system_instruction`, shared files first). Changing `thinking_level` or mutating tools / `system_instruction` breaks the cached prefix, and every request recomputes at least a trailing 2,050-token window at standard rates.
- A follow-up turn on Gemini 4 reuses the full previous request only when it adds at least 2,050 tokens (output, thinking, tool results, and the new message all count); a shorter turn reprocesses the last 2,050 tokens of the previous turn at the standard rate.
- Toggling `response_format` JSON mode also breaks the prefix; changing only the JSON schema keeps tools, `system_instruction` and earlier turns cached.
- Cached tokens count 1:1 toward TPM limits and context window size.
- On `previous_interaction_id` turns, resend the same `tools`, `system_instruction` and `generation_config`.
- Distinct from prompt caching in the OpenAI and Anthropic APIs (`openai-api-core`, `anthropic-api-core`).
- Source: https://aistudio.google.com/docs/caching (fetched 2026-12-23).

## Related

- [Optimization and inference](./optimization.md)
- [Long decode](./long-decode.md)
