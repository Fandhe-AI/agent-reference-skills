---
source: https://aistudio.google.com/docs/whats-new-gemini-4-argon
---

# What's new in Gemini 4 Argon

Gemini 4 Argon (`gemini-4-argon`) is a deprecated Gemini 4 frontier reasoning model. It supports a unified 1M-token context window, long decode up to 1M tokens, and tunable thinking levels (`low`, `medium`, `high`). The official page is preserved for reference.

> Deprecated: since December 15, 2026, API requests to `gemini-4-argon` from existing projects automatically route to `gemini-4-carbon` at Gemini Carbon rates, new projects cannot call it, and it is no longer selectable in Google AI Studio. Use `gemini-4-carbon`, or `gemini-4-neon` for faster responses. The examples below keep the original model string.

## Signature / Usage

```python
from google import genai

client = genai.Client()

interaction = client.interactions.create(
    model="gemini-4-argon",
    input="Write a three.js script that renders a realistic 3D black hole with gravitational lensing."
)

print(interaction.output_text)
```

```javascript
import { GoogleGenAI } from "@google/genai";

const client = new GoogleGenAI({});

const interaction = await client.interactions.create({
  model: "gemini-4-argon",
  input: "Write a three.js script that renders a realistic 3D black hole with gravitational lensing.",
});

console.log(interaction.output_text);
```

```bash
curl "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H 'Content-Type: application/json' \
  -X POST \
  -d '{
    "model": "gemini-4-argon",
    "input": "Write a three.js script that renders a realistic 3D black hole with gravitational lensing."
  }'
```

Long decode via background execution (Python):

```python
import time
from google import genai

client = genai.Client()

interaction = client.interactions.create(
    model="gemini-4-argon",
    input="Write a complete, rigorous proof of the prime number theorem.",
    background=True,
    generation_config={
        "max_output_tokens": 262144,
        "thinking_level": "high",
    },
)

while interaction.status in ("in_progress", "queued"):
    time.sleep(5)
    interaction = client.interactions.get(id=interaction.id)

# Each hop adds a model_output step, so join the text of all of them.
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

Managed Agents with the Antigravity agent (Python):

```python
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})

interaction = client.interactions.create(
    agent="antigravity-preview-09-2026",
    input=(
        "Audit https://web.dev for performance, Core Web Vitals, and SEO. "
        "Query Google's PageSpeed Insights API for both Mobile and Desktop strategies. "
        "Check search indexing with Google Search for site:web.dev. "
        "Format the output as a side-by-side scorecard table with prioritized fixes."
    ),
    environment="remote",
    agent_config={
        "type": "antigravity",
        "model": "gemini-4-argon",
    },
)

print(interaction.output_text)
```

## Options / Props

| Model | Model ID | Default thinking level | Pricing |
| --- | --- | --- | --- |
| Gemini 4 Argon (Deprecated) | `gemini-4-argon` | `medium` | Gemini Carbon rates (Standard $4.00 input / $20.00 output per 1M tokens) |

| Thinking level | Token use | When to use |
| --- | --- | --- |
| `low` | Fewest tokens, lowest latency | Simpler tasks and cost-sensitive work; light thinking analysis and writing. Quality can drop on hard tasks. |
| `medium` (default) | Balanced | Recommended for most tasks, including complex code and agentic use cases. |
| `high` | Most tokens, slowest first token | Complex reasoning, hard math and science, hardest code or agent tasks. Pairs well with long decode. |

Output token limit guidance (`max_output_tokens`, total thinking + output):

| Case | Recommendation |
| --- | --- |
| Standard tasks | Keep the default of 65,536 or set no value |
| Existing apps with a limit lower than 32K | Raise to at least 32,768 |
| Complex reasoning and coding | `background: true` and 131,072 or 262,144, up to 1,048,576 minus input tokens |

## Notes

- Source: https://aistudio.google.com/docs/whats-new-gemini-4-argon (fetched 2026-12-23; the whole page was compared).
- GA on October 13, 2026; deprecation announced December 1, 2026 (changelog).
- What's new (source): unified 1M input-output limit (input, thinking, and output share one window of 1,048,576 tokens); long decode (a single response can go past 64K tokens, up to 1M minus input); agentic video understanding is generally available; the Antigravity agent in Gemini Managed Agents supports it.
- A single foreground hop is capped at 65,536 tokens for streaming and 32,768 tokens for non-streaming. If `background: true` is set without `max_output_tokens`, the server stops after 64K tokens. Each continuation hop adds a `model_output` step to `interaction.steps`; join text across all of them. Client-side continuation is available in the Interactions API and the GenerateContent API (see the long decode guide).
- Migrating away: the official page no longer lists steps for moving to Argon. Change the model string to `gemini-4-carbon` (no request schema changes, but it can spend more thinking tokens, so review `thinking_level`, `max_output_tokens` and client timeouts); see the migration notes in `whats-new-gemini-4-carbon.md` and `whats-new-gemini-4-neon.md`.
- API surface: Interactions API (examples use `client.interactions.create`). Managed Agents are `v1beta` only, so that example pins the API version.
- Distance: Core text-generation call shape resembles Responses API in openai-api-core and Messages API in anthropic-api-core but is a different API. Managed Agents with Antigravity are distinct from anthropic-managed-agents, anthropic-agent-sdk, openai-agents and hermes-agent.

## Related

- [What's new in Gemini Carbon](./whats-new-gemini-4-carbon.md)
- [What's new in Gemini Neon](./whats-new-gemini-4-neon.md)
- [What's new in Gemini Hydrogen](./whats-new-gemini-4-hydrogen.md)
- [Gemini 4 / 3.x model cards](./gemini-4-3-models.md)
- [Models](./models-catalog.md)
