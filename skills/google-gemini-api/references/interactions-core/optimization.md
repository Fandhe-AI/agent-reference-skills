---
source: https://aistudio.google.com/docs/optimization
---

# Optimization and inference

Mechanisms for balancing speed, cost, and reliability: standard, Flex, Priority, Batch, and caching, plus agentic video processing.

## Signature / Usage

The optimization guide itself has no code sample. The examples below come from the Flex inference and video understanding guides.

Select a synchronous tier with `service_tier` (Flex inference guide):

```python
from google import genai

client = genai.Client()

interaction = client.interactions.create(
    model="gemini-helium",
    input="Analyze this dataset for trends...",
    service_tier='flex'
)
print(interaction.output_text)
```

Process a long video with automatic routing (video understanding guide):

Adapted (not in the official docs): checks that the file is `ACTIVE`, waits while the interaction is `queued`, and raises when it does not end as `completed`.

```python
import time
from google import genai

client = genai.Client()

# Upload a video
video_file = client.files.upload(file="path/to/lecture.mp4")

while video_file.state.name == "PROCESSING":
    time.sleep(2)
    video_file = client.files.get(name=video_file.name)

if video_file.state.name != "ACTIVE":
    raise RuntimeError(f"File processing failed: {video_file.state.name}")

# Use auto processing ("auto", "agentic", or "static") with background execution
interaction = client.interactions.create(
    model="gemini-helium",
    input=[
        {
            "type": "video",
            "uri": video_file.uri,
            "mime_type": video_file.mime_type,
            "processing": "auto"
        },
        {"type": "text", "text": "What are the three main arguments presented?"}
    ],
    background=True,
)

while interaction.status in ("in_progress", "queued"):
    time.sleep(5)
    interaction = client.interactions.get(interaction.id)

if interaction.status != "completed":
    raise RuntimeError(f"Interaction ended with status: {interaction.status}")

print(interaction.output_text)
```

## Options / Props

| Feature | Standard | Flex | Priority | Batch | Caching |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Pricing** | Full Price | 50% discount | 75% to 100% more than standard | 50% discount | 95% off on Gemini 4, 90% off on Gemini 3 and 2.5 (no storage fee for implicit, prorated storage for explicit) |
| **Latency** | Seconds to minutes | Minutes (1–15 min target) | Seconds | Up to 24 hours | Faster time-to-first-token |
| **Reliability** | High / Medium-high | Best-effort (Sheddable) | High (Non-sheddable) | High (for throughput) | N/A |
| **Interface** | Synchronous | Synchronous | Synchronous | Asynchronous | Saved state |
| **Best use case** | General application workflows | Non-urgent sequential chains | Production, user-facing apps | Massive datasets, offline evals | Recurring queries over same file |

| Name | Type | Description |
|------|------|-------------|
| `service_tier` | string | Shifts synchronous traffic between reliability-optimized (Priority) and cost-optimized (Flex); Standard is the default |
| `processing` | string | `"auto"` or `"agentic"` on a video input (Interactions API) |
| `media_processing` | string | `"AUTO"` or `"AGENTIC"` on a video input (GenerateContent API) |

## Notes

- Priority: highest criticality, non-sheddable; when dynamic Priority limits are exceeded the request is downgraded to Standard instead of failing.
- Flex: 50% of Standard, sheddable (may be preempted), synchronous; suited to multi-step agentic workflows where call N+1 depends on call N, background CRM updates, offline evaluations.
- Batch API: 50% of standard cost, in-line dictionaries or JSONL input file (up to 2GB), target turnaround 24 hours, 24h automated retries.
- Implicit caching is automatic on Gemini 2.5 and newer with no storage fees: 95% off on Gemini 4 (4,096-token minimum), 90% off on Gemini 3 (4,096-token minimum) and Gemini 2.5 (2,048-token minimum). See [implicit-caching.md](./implicit-caching.md) for per-model exceptions and the Gemini 4 cache-write pricing from January 12, 2027.
- Explicit caching (a cache object with a TTL and prorated storage billing) is available on Gemini 3 and Gemini 2.5 through `generateContent` only, not on Gemini 4 models or the Interactions API.
- Agentic video processing can reduce input token costs by up to 88%. `gemini-helium` defaults to auto processing (short clips static, long videos agentic); earlier models default to static processing (1 FPS). Auto and agentic processing work with Gemini Carbon, Neon, Helium, Hydrogen, 3.8 Flash, 3.6 Flash, and 3.5 Flash Lite; unsupported models return an error. For short clips or broad full-video summaries, static processing gives a faster time to first token and lower token overhead.
- Distinct from the Message Batches and prompt caching features of `anthropic-api-core` and `openai-api-core`.
- Adapted: the video example adds the `ACTIVE`, `queued` and `completed` checks that the official example lacks.
- Source: https://aistudio.google.com/docs/optimization (fetched 2026-12-23).
- Source: https://aistudio.google.com/docs/flex-inference (fetched 2026-12-23; `service_tier` example only).
- Source: https://aistudio.google.com/docs/video-understanding (fetched 2026-12-23; `processing` example only).

## Related

- [Context caching (implicit)](./implicit-caching.md)
- [Background execution](./background-execution.md)
