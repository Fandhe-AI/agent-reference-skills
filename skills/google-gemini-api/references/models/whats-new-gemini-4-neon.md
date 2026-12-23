---
source: https://aistudio.google.com/docs/whats-new-gemini-4-neon
---

# What's new in Gemini Neon

Gemini Neon (`gemini-4-neon`) brings frontier-level intelligence with fast end-to-end task completion across complex software engineering, knowledge work, and science workflows. It sits between Gemini Hydrogen and Gemini Carbon for high-frequency complex tasks. It is available on the paid tier of the Gemini API (across both `generateContent` and the Interactions API) and with Google AI Pro and Ultra plans in Google AI Studio, with a unified 1M-token context window, long decode up to 1M tokens, and four thinking levels (`low`, `medium`, `high` default, `xhigh`).

## Signature / Usage

Quickstart (default `thinking_level` is `high`; 64K synchronous output token limit):

```python
from google import genai

client = genai.Client()

interaction = client.interactions.create(
    model="gemini-4-neon",
    input="Build an interactive single-file HTML token bucket rate-limiter simulator with live sliders for burst size and request traffic."
)

print(interaction.output_text)
```

```javascript
import { GoogleGenAI } from "@google/genai";

const client = new GoogleGenAI({});

const interaction = await client.interactions.create({
  model: "gemini-4-neon",
  input: "Build an interactive single-file HTML token bucket rate-limiter simulator with live sliders for burst size and request traffic.",
});

console.log(interaction.output_text);
```

```bash
curl "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H 'Content-Type: application/json' \
  -X POST \
  -d '{
    "model": "gemini-4-neon",
    "input": "Build an interactive single-file HTML token bucket rate-limiter simulator with live sliders for burst size and request traffic."
  }'
```

Thinking level `xhigh` (Python):

```python
from google import genai

client = genai.Client()

interaction = client.interactions.create(
    model="gemini-4-neon",
    input="Audit this payment retry queue for race conditions and rewrite the lock acquisition logic.",
    generation_config={
        "thinking_level": "xhigh"
    }
)

print(interaction.output_text)
```

Thinking level `xhigh` (JavaScript):

```javascript
import { GoogleGenAI } from "@google/genai";

const client = new GoogleGenAI({});

const interaction = await client.interactions.create({
  model: "gemini-4-neon",
  input: "Audit this payment retry queue for race conditions and rewrite the lock acquisition logic.",
  generation_config: {
    thinking_level: "xhigh",
  },
});

console.log(interaction.output_text);
```

Long decode via background execution (Python):

```python
import time
from google import genai

client = genai.Client()

interaction = client.interactions.create(
    model="gemini-4-neon",
    input="Generate a complete multi-module migration specification and test suite for this service.",
    background=True,
    generation_config={
        "max_output_tokens": 262144,
        "thinking_level": "high",
    },
)

while interaction.status in ("in_progress", "queued"):
    time.sleep(5)
    interaction = client.interactions.get(id=interaction.id)

# Join text across all 64K continuation hops.
text = "".join(
    content.text
    for step in interaction.steps
    if step.type == "model_output"
    for content in step.content
    if content.type == "text"
)
print(text)
print("Status:", interaction.status)
print("Usage:", interaction.usage)
```

## Options / Props

| Model | Model ID | Thinking levels |
| --- | --- | --- |
| Gemini Neon | `gemini-4-neon` | `low`, `medium`, `high` (default), `xhigh` |

Pricing (paid tier only, USD per 1M tokens):

| Inference tier | Input | Output (including thinking tokens) | Cached input (implicit only) |
| --- | --- | --- | --- |
| Standard | $3.00 | $15.00 | $0.15 |
| Batch, Flex, Contributor | $1.50 | $7.50 | $0.075 |
| Priority | $5.40 | $27.00 | $0.27 |

| Thinking level | Token use | When to use |
| --- | --- | --- |
| `low` | Fewest tokens, lowest latency | Cost- and latency-sensitive workloads, such as fast chat and high-throughput processing. Still capable on agentic tasks. |
| `medium` | Lower token use, faster responses | Interactive coding, live UI prototyping, responsive chat, and latency-sensitive tool calls. |
| `high` (default) | Balanced intelligence and speed | Recommended default for most tasks, including complex coding, agentic execution, tool calling, and multimodal knowledge work. |
| `xhigh` | Most tokens, deepest reasoning | Reserve for hard, multi-step engineering, analytical, and scientific problems where `high` falls short, when you can trade higher latency and token use. |

Output token limit guidance (`max_output_tokens` caps combined thinking and output tokens):

| Case | Recommendation |
| --- | --- |
| Standard tasks | Keep the 65,536 default or omit `max_output_tokens` |
| Existing apps with a low cap | Remove hardcoded low caps (such as 8,192) or raise to 65,536; lower the thinking level to use fewer tokens |
| Long outputs and multi-step tasks | `background: true` and 131,072 or 262,144, up to 1,048,576 minus your input tokens |

## Notes

- Source: https://aistudio.google.com/docs/whats-new-gemini-4-neon (fetched 2026-12-23; the whole page was compared).
- GA on November 18, 2026 (changelog).
- Every token processed is billed, including thinking tokens and internal tool system instructions and function declarations when using grounding. Grounding with Google Search is billed per query. The Contributor tier is invite-only.
- What's new (source): repository-level debugging and multi-file refactoring in fewer steps; fewer redundant file reads across long tool-call sessions; stronger knowledge work, science, and analytical reasoning over the 1M-token window; cybersecurity improvements (dual-use offensive cyberdefense capabilities are available to defenders through the Fairwind Program); supported by the Antigravity agent in Managed Agents, standalone or paired with Hydrogen.
- Choosing (source): Neon for complex software engineering, knowledge work, and science where you want frontier-level intelligence with fast completion; Carbon for the hardest architecture, debugging, science, and security problems; Hydrogen as the default for everyday coding and agentic workflows (the newer Helium page positions `gemini-helium` as its successor); `gemini-3.5-flash-lite` for high-volume, low-latency tasks.
- `xhigh` increases latency and token use. Synchronous responses are capped at 65,536 tokens per hop, streaming and non-streaming. If `background` is `true` without `max_output_tokens`, the server stops after 65,536 tokens.
- Migrate from Carbon, Argon, or Hydrogen (source): no request schema changes; set `model` to `gemini-4-neon`; Neon defaults to `high` and supports `xhigh` like Hydrogen (Carbon and Argon default to `medium` and cap at `high`); use a paid-tier project.
- Migrate from Gemini 3 and earlier (source): one unified 1,048,576-token window across input, thinking, and output (65,536 single-request default and cap); `high` default, `xhigh` added, `minimal` rejected with an error; no explicit context caching (`cachedContents` / `caches.create`), implicit caching on by default for prompts of at least 4,096 tokens with a 95% discount on cache hits; remove `temperature`, `top_p`, `top_k` (in-range custom values ignored; out-of-range values return `400`); declare tools natively with function calling or constrain JSON with structured outputs (otherwise `MALFORMED_FUNCTION_CALL`); use `previous_interaction_id`, and in client-managed `generateContent` histories return prior model turns and thought signatures unchanged (do not copy a thought signature across parallel `functionCall` parts); use background execution or client-side continuation past 64K; set client timeouts to at least 15 minutes for hard prompts.
- Mid-conversation system instructions (Public Preview, `v1beta`, changelog December 3, 2026) are supported on `gemini-4-carbon`, `gemini-4-neon`, `gemini-helium`, and `gemini-4-hydrogen` (guide fetched 2026-12-23): see [Mid-conversation system instructions](../interactions-core/mid-conversation-instructions.md).
- API surface: Interactions API (examples) and GenerateContent.
- Distance: Managed Agents with Antigravity are distinct from anthropic-managed-agents, anthropic-agent-sdk, openai-agents and hermes-agent.

## Related

- [What's new in Gemini Helium](./whats-new-gemini-helium.md)
- [What's new in Gemini Hydrogen](./whats-new-gemini-4-hydrogen.md)
- [What's new in Gemini Carbon](./whats-new-gemini-4-carbon.md)
- [Gemini 4 / 3.x model cards](./gemini-4-3-models.md)
