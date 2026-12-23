---
source: https://aistudio.google.com/docs/whats-new-gemini-helium
---

# What's new in Gemini Helium

Gemini Helium (`gemini-helium`, GA December 18, 2026) succeeds Gemini Hydrogen for high-volume workloads, parallel subagents, computer use, coding, and complex everyday tasks. It has a unified 1,048,576-token context window and is available on the free and paid tiers, on both the Interactions API and `generateContent`.

## Signature / Usage

```python
from google import genai

client = genai.Client()

interaction = client.interactions.create(
    model="gemini-helium",
    input="Build an interactive single-file HTML token bucket rate-limiter simulator with live sliders for burst size and request traffic."
)

print(interaction.output_text)
```

```javascript
import { GoogleGenAI } from "@google/genai";

const client = new GoogleGenAI({});

const interaction = await client.interactions.create({
  model: "gemini-helium",
  input: "Build an interactive single-file HTML token bucket rate-limiter simulator with live sliders for burst size and request traffic.",
});

console.log(interaction.output_text);
```

Set the thinking level (default `high`):

```python
from google import genai

client = genai.Client()

interaction = client.interactions.create(
    model="gemini-helium",
    input="Audit this payment retry queue for race conditions and rewrite the lock acquisition logic.",
    generation_config={
        "thinking_level": "xhigh"
    }
)

print(interaction.output_text)
```

Override the automatic video processing on a video part.

Adapted (not in the official docs): waits until the uploaded video is `ACTIVE`.

```python
import time
from google import genai

client = genai.Client()

video_file = client.files.upload(file="path/to/clip.mp4")

while video_file.state.name == "PROCESSING":
    time.sleep(2)
    video_file = client.files.get(name=video_file.name)

if video_file.state.name != "ACTIVE":
    raise RuntimeError(f"File processing failed: {video_file.state.name}")

interaction = client.interactions.create(
    model="gemini-helium",
    input=[
        {
            "type": "video",
            "uri": video_file.uri,
            "mime_type": video_file.mime_type,
            "processing": "static",  # Override the "auto" default when needed
        },
        {"type": "text", "text": "Summarize every scene transition in this clip."},
    ],
)

print(interaction.output_text)
```

## Options / Props

| Thinking level | Token use | When to use |
| --- | --- | --- |
| `minimal` | Near-off thinking, lowest latency | Fast chat, extraction, classification, latency-sensitive turns |
| `low` | Few tokens, low latency | Cost- and latency-sensitive, high-throughput work that benefits from light reasoning |
| `medium` | Lower token use, faster responses | Interactive coding, live UI prototyping, latency-sensitive tool calls |
| `high` (default) | Balanced intelligence and speed | Most tasks, including complex coding, agentic execution, multimodal work |
| `xhigh` | Most tokens, deepest reasoning | Hard multi-step problems where `high` falls short |

| Default | Behavior |
| --- | --- |
| Video `processing` omitted | `"auto"` on supported GenAI SDK versions, also with `background: true`: short clips run statically, long videos agentically |
| PDF `processing` omitted | Rendered 288 DPI page images (`page_image`) only. Set `content_layers` to `["page_image", "page_text"]` to add extracted text; `["page_text"]` alone omits page images; requesting `page_text` bills the extracted text tokens |
| Output limit | 65,536 per single request (default and cap for one streaming or non-streaming call), and up to 1,048,576 through long decode; use `background: true` with a higher `max_output_tokens` for longer responses |

## Notes

- Migrating from `gemini-4-hydrogen` / `-carbon` / `-neon` / `-argon`: same core request schema; check the video and PDF defaults above. In stateless `step_list` sessions, resend `thought`, `processing_call` and `processing_result` steps unchanged.
- Migrating from `gemini-3.8-flash` or earlier: explicit caching (`cachedContents`, `caches.create`) is not supported, so remove `cached_content`; remove `temperature`, `top_p` and `top_k` (in-range `temperature` / `top_p` are ignored, `top_k` returns `400`); declare tools natively or use structured outputs rather than prompting for raw JSON tool calls, which can return `MALFORMED_FUNCTION_CALL`.
- Price per 1M tokens (input / output / implicit cached input): Standard $1.50 / $7.50 / $0.075; Batch and Flex $0.75 / $3.75 / $0.0375; Priority $2.70 / $13.50 / $0.135. The Free tier covers Standard and Priority, not Batch or Flex.
- Implicit caching applies to prompts of at least 4,096 tokens, with a 95% discount on cache hits.
- Choosing (source): Helium for high-volume workloads, parallel subagents, computer use, coding, and complex everyday tasks; `gemini-4-carbon` for hard architecture, debugging, science, and security verification; `gemini-4-neon` for fast frontier-level software engineering and knowledge work; `gemini-3.5-flash-lite` for classification, routing, and sub-second latency targets.
- Adapted: the video example adds a wait for the `ACTIVE` file state, which the official example lacks.
- Source: https://aistudio.google.com/docs/whats-new-gemini-helium and https://aistudio.google.com/docs/models/gemini-helium (fetched 2026-12-23).

## Related

- [Models](./models-catalog.md)
- [What's new in Gemini Carbon](./whats-new-gemini-4-carbon.md)
- [What's new in Gemini Neon](./whats-new-gemini-4-neon.md)
- [What's new in Gemini Hydrogen](./whats-new-gemini-4-hydrogen.md)
- [Context caching (implicit)](../interactions-core/implicit-caching.md)
