---
source: https://aistudio.google.com/docs/models/gemini-3.8-flash
---

# Gemini 4 / 3.x model cards

Aggregated model cards for the text/multimodal models: Gemini Helium, Gemini Carbon, Neon and Hydrogen, the deprecated Gemini 4 Argon, and the Gemini 3.x family (model code, data types, token limits, capabilities, consumption options, status, latest update). One section per source page.

## Signature / Usage

Representative snippet from the Gemini 3.1 Flash-Lite card (Interactions API, Python):

```python
from google import genai

client = genai.Client()

interaction = client.interactions.create(
    model="gemini-3.1-flash-lite",
    input="How does AI work?",
    generation_config={
        "thinking_level": "high"
    },
)

print(interaction.output_text)
```

## Options / Props

Inputs: Text, Image, Video, Audio, and Documents (PDF, Office, OpenDocument) on `gemini-helium` and every `gemini-4-*` card; Text, Image, Video, Audio, and PDF on every Gemini 3.x card. Output: Text on all cards.

| Model code | Input / output token limit | Status (Versions row) | Latest update | Model card |
| --- | --- | --- | --- | --- |
| `gemini-helium` | Context window (unified input and output) 1,048,576; max output 65,536 (default per request) / up to 1,048,576 (shared across the unified context window) | Stable | December 2026 | deepmind.google/models/model-cards/gemini-helium/ |
| `gemini-4-carbon` | Context window (unified input and output) 1,048,576; max output 65,536 (default synchronous) / up to 1,048,576 with long decode | Stable | November 2026 | deepmind.google/models/model-cards/gemini-4-carbon/ |
| `gemini-4-neon` | Context window (unified input and output) 1,048,576; max output 65,536 (default synchronous) / up to 1,048,576 with long decode | Stable | November 2026 | deepmind.google/models/model-cards/gemini-4-neon/ |
| `gemini-4-argon` | Context window (unified input and output) 1,048,576; max output 65,536 (default synchronous) / up to 1,048,576 with long decode | Deprecated (requests from existing projects automatically route to `gemini-4-carbon`; new projects cannot call it) | October 2026 | deepmind.google/models/model-cards/gemini-4-argon/ |
| `gemini-4-hydrogen` | Context window (unified input and output) 1,048,576; max output 65,536 (default synchronous) / up to 1,048,576 with long decode | Stable | November 2026 | deepmind.google/models/model-cards/gemini-4-hydrogen/ |
| `gemini-3.8-flash` | 1,048,576 / 65,536 | Stable | September 2026 | deepmind.google/models/model-cards/gemini-3-8-flash/ |
| `gemini-3.7-flash` | 1,048,576 / 65,536 | Deprecated (automatically routed to `gemini-3.8-flash`) | August 2026 | deepmind.google/models/model-cards/gemini-3-7-flash/ |
| `gemini-3.6-flash` | 1,048,576 / 65,536 | Stable | July 2026 | deepmind.google/models/model-cards/gemini-3-6-flash/ |
| `gemini-3.5-flash` | 1,048,576 / 65,536 | Deprecated (automatically routed to `gemini-3.6-flash`) | May 2026 | deepmind.google/models/model-cards/gemini-3-5-flash/ |
| `gemini-3.5-flash-lite` | 1,048,576 / 65,536 | Stable | July 2026 | deepmind.google/models/model-cards/gemini-3-5-flash-lite/ |
| `gemini-3.1-pro-preview` (and `gemini-3.1-pro-preview-customtools`) | 1,048,576 / 65,536 | Preview | February 2026 | deepmind.google/models/model-cards/gemini-3-1-pro/ |
| `gemini-3.1-flash-lite` | 1,048,576 / 65,536 | Stable | May 2026 | deepmind.google/models/model-cards/gemini-3-1-flash-lite/ |
| `gemini-3.1-flash-lite-preview` | 1,048,576 / 65,536 | Shut down | March 2026 | deepmind.google/models/model-cards/gemini-3-1-flash-lite/ |
| `gemini-3-flash-preview` | 1,048,576 / 65,536 | Preview | December 2025 | deepmind.google/models/model-cards/gemini-3-flash/ |
| `gemini-3-pro-preview` | 1,048,576 / 65,536 | Shut down | November 2025 | deepmind.google/models/model-cards/gemini-3-pro/ |

Capabilities (as listed on each card; Computer use shows plain "Supported" on the current cards):

| Model code | Thinking | Caching | Computer use | File search | Maps grounding | Live API / Image gen / Audio gen |
| --- | --- | --- | --- | --- | --- | --- |
| `gemini-helium` | Supported (minimal, low, medium, high, xhigh) | Supported (Implicit only); explicit not supported | Supported | Supported | Supported | Not supported |
| `gemini-4-carbon` | Supported (low, medium, high) | Supported (Implicit only); explicit not supported | Supported | Supported | Supported | Not supported |
| `gemini-4-neon` | Supported (low, medium, high, xhigh) | Supported (Implicit only); explicit not supported | Supported | Supported | Supported | Not supported |
| `gemini-4-argon` | Supported (low, medium, high) | Supported (Implicit only); explicit not supported | Supported | Supported | Supported | Not supported |
| `gemini-4-hydrogen` | Supported (low, medium, high, xhigh) | Supported (Implicit only); explicit not supported | Supported | Supported | Supported | Not supported |
| `gemini-3.8-flash` | Supported (low, medium, high); `minimal` not supported and returns an error | Supported | Supported | Supported | Supported | Not supported |
| `gemini-3.7-flash` | Supported (low, medium, high); `minimal` returns an error | Supported | Supported | Supported | Supported | Not supported |
| `gemini-3.6-flash` | Supported | Supported | Supported | Supported | Supported | Not supported |
| `gemini-3.5-flash` | Supported | Supported | Supported | Supported | Supported | Not supported |
| `gemini-3.5-flash-lite` | Supported | Supported | Supported | Supported | Supported | Not supported |
| `gemini-3.1-pro-preview` | Supported | Supported | not listed | Supported | Supported | Not supported |
| `gemini-3.1-flash-lite` | Supported | Supported | Not supported | Supported | Supported | Not supported |
| `gemini-3.1-flash-lite-preview` | Supported | Supported | Not supported | Supported | Supported | Not supported |
| `gemini-3-flash-preview` | Supported | Supported | Supported | Supported | Supported | Not supported |
| `gemini-3-pro-preview` | Supported | Supported | Not supported | Supported | Not supported | Not supported |

All cards also list Code execution, Function calling, Search grounding, Structured outputs, URL context as Supported.

| Capability listed on some cards only | Cards |
| --- | --- |
| Agentic video understanding | Supported (defaults to auto): `gemini-helium`. Supported (defaults to static): `gemini-4-carbon`, `gemini-4-neon`, `gemini-4-argon`, `gemini-4-hydrogen` |
| Tool retrieval | Supported (Preview): `gemini-helium`, `gemini-4-carbon`, `gemini-4-neon`, `gemini-4-argon`, `gemini-4-hydrogen`, `gemini-3.8-flash`, `gemini-3.6-flash`. The other cards have no Tool retrieval entry |

Consumption options: Batch API, Flex inference, Priority inference are Supported on every card except `gemini-3-pro-preview` (Batch API Supported; Flex and Priority Not supported).

## Notes

- Source: https://aistudio.google.com/docs/models/gemini-helium (fetched 2026-12-23)
- Source: https://aistudio.google.com/docs/models/gemini-4-carbon (fetched 2026-12-23)
- Source: https://aistudio.google.com/docs/models/gemini-4-neon (fetched 2026-12-23)
- Source: https://aistudio.google.com/docs/models/gemini-4-hydrogen (fetched 2026-12-23)
- Source: https://aistudio.google.com/docs/models/gemini-4-argon (fetched 2026-12-23)
- Source: https://aistudio.google.com/docs/models/gemini-3.8-flash (fetched 2026-12-23)
- Source: https://aistudio.google.com/docs/models/gemini-3.7-flash (fetched 2026-12-23)
- Source: https://aistudio.google.com/docs/models/gemini-3.6-flash (fetched 2026-12-23)
- Source: https://aistudio.google.com/docs/models/gemini-3.5-flash (fetched 2026-12-23)
- Source: https://aistudio.google.com/docs/models/gemini-3.5-flash-lite (fetched 2026-12-23)
- Source: https://aistudio.google.com/docs/models/gemini-3.1-pro-preview (fetched 2026-12-23)
- Source: https://aistudio.google.com/docs/models/gemini-3.1-flash-lite (fetched 2026-12-23)
- Source: https://aistudio.google.com/docs/models/gemini-3.1-flash-lite-preview (fetched 2026-12-23)
- Source: https://aistudio.google.com/docs/models/gemini-3-flash-preview (fetched 2026-12-23)
- Source: https://aistudio.google.com/docs/models/gemini-3-pro-preview (fetched 2026-12-23)
- `gemini-3.1-pro-preview-customtools`: separate endpoint better at prioritizing custom tools (for example `view_file` or `search_code`) when mixing bash and custom tools; quality may fluctuate in use cases that do not benefit from such tools.
- `gemini-3.1-flash-lite-preview` was shut down on May 25, 2026 (card: migrate to `gemini-3.1-flash-lite`). `gemini-3-pro-preview` was shut down on March 9, 2026 (card: migrate to `gemini-4-carbon`).
- Gemini 3.1 Flash-Lite developer-guide use cases (card): translation, transcription, lightweight agentic tasks and data extraction with structured JSON, document processing and summarization, model routing, thinking.
- Card descriptions: Helium "delivers best-in-class intelligence with speed and efficiency for high-volume workloads, parallel subagents, and complex everyday tasks"; Carbon is "our most capable reasoning model, built for complex software engineering, mathematical and scientific problem solving, high factual accuracy, autonomous multi-step agents, and long decode up to 1M tokens"; Neon "brings frontier-level intelligence with fast end-to-end task completion across complex software engineering, knowledge work, and science workflows"; Hydrogen "brings cutting-edge intelligence to everyone, with speed and efficiency for everyday coding and agentic workflows".
- The official pages now call the models Gemini Carbon, Gemini Neon and Gemini Hydrogen; the model IDs keep the `gemini-4-` prefix. The deprecated model is still called Gemini 4 Argon.
- Gemini 3.7 Flash and 3.5 Flash are deprecated, can no longer be selected in Google AI Studio, and are automatically routed. The Gemini 3.8 Flash card describes it as "our most intelligent Flash model, engineered for long-horizon software engineering, autonomous agents, and complex enterprise workflows".
- Computer use is GA as of 2026-10-30 per the changelog; the cards show plain "Supported".
- The Gemini 3.1 Pro card labels its `/docs/latest-model` link "Gemini 3 Developer Guide", while the 3.7 Flash card says the same link is the page for Gemini 3.8 Flash.
- API surface: Interactions API and `generateContent`; the Flash-Lite card's code uses the Interactions API. Explicit caching is not available on `gemini-helium` and the `gemini-4-*` models on either API.
- `gemini-4-argon`: since December 15, 2026, requests from existing projects route to `gemini-4-carbon` at Gemini Carbon rates; new projects cannot call it. Both share the same API schema, rate limits and prices, but Carbon can spend more thinking tokens (card). Prices are in `../platform-ops/pricing.md`.

## Related

- [Models](./models-catalog.md)
- [What's new in Gemini Helium](./whats-new-gemini-helium.md)
- [What's new in Gemini Carbon](./whats-new-gemini-4-carbon.md)
- [What's new in Gemini 4 Argon](./whats-new-gemini-4-argon.md)
- [What's new in Gemini Hydrogen](./whats-new-gemini-4-hydrogen.md)
- [What's new in Gemini Neon](./whats-new-gemini-4-neon.md)
- [What's new in Gemini 3.8 Flash](./whats-new-gemini-3-8.md)
- [Gemini 2.5 / 2.0 model cards](./gemini-2-models.md)
