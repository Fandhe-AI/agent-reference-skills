---
source: https://ai.google.dev/gemini-api/docs/long-decode
---

# Long decode

Long decode lets Gemini 4 models (`gemini-helium`, `gemini-4-carbon`, `gemini-4-neon`, and `gemini-4-hydrogen`) generate past the default 64K tokens, up to the unified 1M-token context window (1,048,576 tokens shared across input, thinking, and output). On the Interactions API, run it with background execution or in the foreground with client-side continuation.

## Signature / Usage

Background execution:

```python
import time
from google import genai

client = genai.Client()

interaction = client.interactions.create(
    model="gemini-4-carbon",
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

```javascript
import { GoogleGenAI } from "@google/genai";

const client = new GoogleGenAI({});

let interaction = await client.interactions.create({
  model: "gemini-4-carbon",
  input: "Write a complete, rigorous proof of the prime number theorem.",
  background: true,
  generation_config: {
    max_output_tokens: 262144,
    thinking_level: "high",
  },
});

while (interaction.status === "in_progress" || interaction.status === "queued") {
  await new Promise((resolve) => setTimeout(resolve, 5000));
  interaction = await client.interactions.get(interaction.id);
}

// Each hop adds a model_output step, so join the text of all of them.
const text = interaction.steps
  .filter((step) => step.type === "model_output")
  .flatMap((step) => step.content ?? [])
  .filter((content) => content.type === "text")
  .map((content) => content.text)
  .join("");
console.log(text);
console.log("Status:", interaction.status);
console.log("Usage:", interaction.usage);
```

```bash
# 1. Create the background interaction. It returns an ID right away.
ID=$(curl -s -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gemini-4-carbon",
    "input": "Write a complete, rigorous proof of the prime number theorem.",
    "background": true,
    "generation_config": {"max_output_tokens": 262144, "thinking_level": "high"}
  }' | jq -r '.id')

# 2. Poll until the status is no longer in_progress or queued.
#    The REST response has no output_text field, so join the text of every model_output step.
while true; do
  RESP=$(curl -s "https://generativelanguage.googleapis.com/v1beta/interactions/$ID" \
    -H "x-goog-api-key: $GEMINI_API_KEY")
  STATUS=$(echo "$RESP" | jq -r '.status')
  if [[ "$STATUS" != "in_progress" && "$STATUS" != "queued" ]]; then
    echo "$RESP" | jq -r '[.steps[]? | select(.type == "model_output") | .content[]? | select(.type == "text") | .text] | join("")'
    echo "$RESP" | jq '{status, usage}'
    break
  fi
  sleep 5
done
```

Client-side continuation with the SDK (foreground; the SDK merges all hops):

```python
from google import genai

client = genai.Client()

interaction = client.interactions.create(
    model="gemini-4-carbon",
    input="Write a complete, rigorous proof of the prime number theorem.",
    generation_config={
        "max_output_tokens": 262144,
        "thinking_level": "high",
    },
)

print(interaction.output_text)
print("Status:", interaction.status)
print("Usage:", interaction.usage)
```

## Options / Props

Output limits:

| How you create the interaction | Output limit |
|--------------------------------|--------------|
| `background: false`, `max_output_tokens` not set | 65,536 tokens |
| `background: false`, `max_output_tokens` greater than 65,536, `automatic_continuation: true` (SDK default) | Your `max_output_tokens`, up to 1,048,576 minus your input |
| `background: false`, `max_output_tokens` greater than 65,536, `automatic_continuation: false` or REST | 65,536 tokens per streaming hop (or non-streaming hop on `gemini-4-neon`, `gemini-helium`, and `gemini-4-hydrogen`), or 32,768 per non-streaming hop on `gemini-4-carbon`. Loop with `continuation_token` to generate up to your `max_output_tokens`. |
| `background: true`, `max_output_tokens` not set | 65,536 tokens |
| `background: true`, `max_output_tokens` greater than 65,536 | Your `max_output_tokens`, up to 1,048,576 minus your input |

Recommended `max_output_tokens`:

| Your workload | Recommended `max_output_tokens` |
|---------------|--------------------------------|
| Existing apps with a limit lower than 32K | Raise to 32,768. Background execution isn't needed. |
| Long coding and agentic tasks | Start at 65,536 (the default). Background execution isn't needed. |
| Complex reasoning, hard math, science, and proofs | Set `background: true` (or use client-side continuation) and start at 262,144, up to 1,048,576 minus your input tokens. |

Interaction statuses:

| Status | Meaning | What to do |
|--------|---------|------------|
| completed | The model finished. | Join the `model_output` steps in `steps` and read `usage`. To continue, pass `id` as `previous_interaction_id`. |
| requires_continuation | A foreground hop reached its single-request cap with token budget left. | The SDK continues by default. In REST, send the next hop with `previous_interaction_id` and `continuation_token`. |
| requires_action | The model asked for a tool call. | Run the tool, then send the result with this interaction's `id`. |
| incomplete | The model used all of `max_output_tokens`. Text can be empty if still thinking. | Resume with `previous_interaction_id`, `continuation_token`, and a higher `max_output_tokens`, or resend with a higher `max_output_tokens`. |
| failed | The server couldn't finish, or ran longer than 24 hours. | Retry; if it fails again, share the interaction `id` with support. |
| cancelled | You cancelled the interaction. | Read `usage` to see the billed tokens. |

Background execution vs client-side continuation (both on the Interactions API):

| | Background execution | Client-side continuation |
|---|---|---|
| Who starts each hop | Our servers | The Google GenAI SDK (by default), or your own code |
| Tokens per request | Your `max_output_tokens`, in one interaction (up to 64K per internal hop) | 64K per stream (and non-streaming on `gemini-4-neon`, `gemini-helium`, and `gemini-4-hydrogen`); 32K per non-streaming request on `gemini-4-carbon` |
| Run time | Up to 24 hours | 20 minutes per streaming hop, 10 minutes per non-streaming hop |
| Storage | Requires `store: true` | Stored by default (`store: true`), or stateless with `store: false` |

## Notes

- Availability: Interactions API (background execution and client-side continuation). For the GenerateContent API, see the generate-content category.
- Client-side continuation requires Google GenAI SDK 2.34.0+ (Python), 2.32.0+ (JavaScript), 1.77.0+ (Go), 1.80.0+ (Java), or 1.28.0+ (.NET). `interactions.create` returns the merged result with the final hop's `id`; `interactions.get` returns only the last hop, so save the response. If a hop fails after earlier progress, the SDK raises `ContinuationInterruptedError`.
- In background mode the server generates in hops of up to 64K tokens; each hop adds a `model_output` step under the same interaction ID.
- `interaction.usage` reports totals across all hops. `total_input_tokens` is the sum of every hop's input, not context size; do not use it for context compaction. Estimate context as prompt size plus `total_output_tokens` plus `total_thought_tokens`.
- Billing: you pay for every token in every hop, including thinking-only hops. Implicit caching discounts repeated input in each hop by 95% (cached input costs 5% of the standard input price). Cancelled and failed interactions are billed for completed work.
- Streaming: add `stream: true` and `thinking_summaries: "auto"`; save the interaction ID from `interaction.created` and every `event_id` (also on `interaction.status_update`); reconnect with `last_event_id`; read to the end before checking status; set HTTP read timeouts to 15 to 20 minutes; after the first 32K tokens on `gemini-4-carbon` (64K on the other models), output arrives in chunks of about 5,000 tokens. In a foreground SDK stream each hop emits its own `interaction.created` and `interaction.completed`: keep reading while the status is `requires_continuation`, and sum the final `usage` of each hop.
- Troubleshooting: output that stops at 64K means set `max_output_tokens` above 65,536 and use background execution or a newer SDK; 400 "store=true is required for background interactions" means background needs `store: true`; `incomplete` with empty text means raise `max_output_tokens` or lower `thinking_level`.
- Limitations: SDK versions earlier than the minimums above don't continue foreground interactions; the model doesn't follow token-length or word-count targets.
- Source: https://aistudio.google.com/docs/long-decode (fetched 2026-12-23).

## Related

- [Background execution](./background-execution.md)
- [Thinking](./thinking.md)
- [Streaming interactions](./streaming.md)
