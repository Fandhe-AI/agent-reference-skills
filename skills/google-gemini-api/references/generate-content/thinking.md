---
source: https://ai.google.dev/gemini-api/docs/generate-content/thinking
---

# Thinking (generateContent)

Gemini models use an internal "thinking process" that improves reasoning and multi-step planning. Control it with `thinkingLevel` (Gemini 4 / Gemini 3) or `thinkingBudget` (Gemini 2.5), and read thought summaries with `includeThoughts`.

## Signature / Usage

```python
from google import genai
from google.genai import types

client = genai.Client()

response = client.models.generate_content(
    model="gemini-helium",
    contents="Provide a list of 3 famous physicists and their key contributions",
    config=types.GenerateContentConfig(
        thinking_config=types.ThinkingConfig(thinking_level="low")
    ),
)

print(response.text)
```

```javascript
import { GoogleGenAI, ThinkingLevel } from "@google/genai";

const ai = new GoogleGenAI({});

const response = await ai.models.generateContent({
    model: "gemini-helium",
    contents: "Provide a list of 3 famous physicists and their key contributions",
    config: {
        thinkingConfig: {
            thinkingLevel: ThinkingLevel.LOW,
        },
    },
});

console.log(response.text);
```

```bash
curl "https://generativelanguage.googleapis.com/v1beta/models/gemini-helium:generateContent" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H 'Content-Type: application/json' \
  -X POST \
  -d '{
    "contents": [
      {
        "parts": [
          {
            "text": "Provide a list of 3 famous physicists and their key contributions"
          }
        ]
      }
    ],
    "generationConfig": {
      "thinkingConfig": {
        "thinkingLevel": "low"
      }
    }
  }'
```

Thought summaries:

```python
from google import genai
from google.genai import types

client = genai.Client()
prompt = "What is the sum of the first 50 prime numbers?"

response = client.models.generate_content(
    model="gemini-helium",
    contents=prompt,
    config=types.GenerateContentConfig(
        thinking_config=types.ThinkingConfig(
            include_thoughts=True
        )
    ),
)

for part in response.candidates[0].content.parts:
    if not part.text:
        continue
    if part.thought:
        print("Thought summary:")
        print(part.text)
        print()
    else:
        print("Answer:")
        print(part.text)
        print()
```

Thinking budget (Gemini 2.5):

```python
from google import genai
from google.genai import types

client = genai.Client()

response = client.models.generate_content(
    model="gemini-2.5-flash-lite",
    contents="Provide a list of 3 famous physicists and their key contributions",
    config=types.GenerateContentConfig(
        thinking_config=types.ThinkingConfig(thinking_budget=1024)
        # Turn off thinking:
        # thinking_config=types.ThinkingConfig(thinking_budget=0)
        # Turn on dynamic thinking:
        # thinking_config=types.ThinkingConfig(thinking_budget=-1)
    ),
)

print(response.text)
```

Thinking token usage:

```python
print("Thoughts tokens:", response.usage_metadata.thoughts_token_count)
print("Output tokens:", response.usage_metadata.candidates_token_count)
```

## Options / Props

Default thinking and supported `thinkingLevel` values (Gemini 4 and Gemini 3):

| Model | Default thinking | Levels supported |
| --- | --- | --- |
| gemini-4-carbon | On (medium) | low, medium, high |
| gemini-4-neon | On (high) | low, medium, high, xhigh |
| gemini-helium | On (high) | minimal, low, medium, high, xhigh |
| gemini-4-hydrogen | On (high) | low, medium, high, xhigh |
| gemini-3.8-flash | On (medium) | low, medium, high |
| gemini-3.6-flash | On (medium) | minimal, low, medium, high |
| gemini-3.5-flash-lite | On (minimal) | minimal, low, medium, high |
| gemini-3.1-pro-preview | On (high) | low, medium, high |
| gemini-3.1-flash-lite | On (minimal) | minimal, low, medium, high |
| gemini-nano-banana-3 | On (medium) | minimal, medium, high |
| gemini-nano-banana-2.1 | On (medium) | minimal, medium, high |
| gemini-3.1-flash-lite-image | On (minimal) | minimal, high |
| gemini-3-flash-preview | On (high) | minimal, low, medium, high |
| gemini-3-pro-preview | On (high) | low, high |
| gemini-robotics-er-2-preview | On (high) | minimal, low, medium, high |

`thinkingBudget` by model:

| Model | Default setting (Thinking budget is not set) | Range | Disable thinking | Turn on dynamic thinking |
| --- | --- | --- | --- | --- |
| 2.5 Flash Lite | Model does not think | `512` to `24576` | `thinkingBudget = 0` | `thinkingBudget = -1` |
| 2.5 Flash Lite Preview | Model does not think | `512` to `24576` | `thinkingBudget = 0` | `thinkingBudget = -1` |
| Robotics-ER 1.6 Preview | Dynamic thinking | `0` to `24576` | `thinkingBudget = 0` | `thinkingBudget = -1` (Default) |
| 2.5 Flash Live Native Audio Preview (09-2025) | Dynamic thinking | `0` to `24576` | `thinkingBudget = 0` | `thinkingBudget = -1` (Default) |

## Notes

- API surface: generateContent (REST `generationConfig.thinkingConfig`).
- You cannot disable thinking for Gemini 4 models (Carbon, Neon, Helium, or Hydrogen). Gemini 3 Flash and Flash-Lite also do not support full thinking-off, but `minimal` (also supported on `gemini-helium`) means the model likely will not think, though it still potentially can. Gemini 2.5 models do not support `thinkingLevel`; use `thinkingBudget`.
- `thinkingLevel` is "required for Gemini 4 and recommended for Gemini 3 models". If it is omitted, the model's default level applies.
- `xhigh` is supported on `gemini-4-neon`, `gemini-helium`, and `gemini-4-hydrogen`. Reserve it for hard, multi-step coding and agentic problems where `high` falls short; it increases latency and token use and can cause overthinking or exhaust `max_output_tokens` on simpler prompts. The REST `thinkingLevel` enum lists `MINIMAL`, `LOW`, `MEDIUM`, `HIGH`, `XHIGH`.
- Deprecated (Gemini 4 models): `thinkingBudget` / `thinking_budget`. If passed alone it maps to the nearest `thinkingLevel` with a warning; sending `thinkingBudget` and `thinkingLevel` together returns a `400` error.
- Thought summaries: set `includeThoughts` to `true`, iterate `parts` and check the `thought` boolean. Levels and budgets apply to raw thoughts, not summaries. Pricing is based on the full thought tokens (`thoughtsTokenCount`), not only the summary; summaries are available in free and paid tiers; thought signatures sent back increase billed input tokens.
- `max_output_tokens` includes thought tokens and is a hard cutoff; hitting it while reasoning stops with `finish_reason: MAX_TOKENS` and may return truncated or empty output (thinking tokens still billed). Lower `thinking_level` instead of setting a small `max_output_tokens`.
- Gemini 4 limits (`gemini-helium`, `gemini-4-carbon`, `gemini-4-neon`, `gemini-4-hydrogen`): shared 1M context window (`1,048,576` tokens). A single request returns up to `65,536` tokens on `gemini-4-neon`, `gemini-helium`, and `gemini-4-hydrogen` (streaming and non-streaming) and on streaming or SDK calls for `gemini-4-carbon`; direct non-streaming REST calls on Carbon return up to `32,768`. Set `max_output_tokens` above the cap for long decode (SDK `automatic_continuation=True` by default, or loop with the returned `continuation_token` when `finish_reason: "CONTINUATION"`). See the inference-options page (long decode section).
- Thought signatures: the Google GenAI SDK returns them automatically; manage manually only when modifying history or using REST. Do not concatenate parts with signatures or merge a signed part with an unsigned one.
- Thinking is supported on all 4, 3, and 2.5 series models and works with all tools.
- Distinct from Claude extended thinking (anthropic-api-core skill) and OpenAI reasoning effort (openai-api-core skill).
- Nano Banana image generation models don't support `maxOutputTokens`; omit it from image generation requests.
- Source: https://aistudio.google.com/docs/thinking?generate-content=true (fetched 2026-12-23).
- Source: https://aistudio.google.com/api-reference/generate-content/generate-content (fetched 2026-12-23) for the `thinkingLevel` enum.

## Related

- [Thought signatures (generateContent)](./thought-signatures.md)
- [Text generation (generateContent)](./text-generation.md)
- [Understand and count tokens (generateContent)](./tokens.md)
