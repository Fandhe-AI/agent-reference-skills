---
source: https://aistudio.google.com/docs/openai
---

# OpenAI compatibility

Gemini models are reachable through the OpenAI libraries (Python and TypeScript / JavaScript) and REST by changing three lines: API key, `base_url`, and model. If you are not already using the OpenAI libraries, the source recommends calling the Gemini API directly.

## Signature / Usage

Adapted (not in the official docs): the API key is read from the `GEMINI_API_KEY` environment variable instead of the literal placeholder string.

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["GEMINI_API_KEY"],
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)

response = client.chat.completions.create(
    model="gemini-helium",
    messages=[
        {   "role": "system",
            "content": "You are a helpful assistant."
        },
        {
            "role": "user",
            "content": "Explain to me how AI works"
        }
    ]
)

print(response.choices[0].message)
```

Adapted (not in the official docs): the API key is read from the `GEMINI_API_KEY` environment variable instead of the literal placeholder string.

```javascript
import OpenAI from "openai";

const openai = new OpenAI({
    apiKey: process.env.GEMINI_API_KEY,
    baseURL: "https://generativelanguage.googleapis.com/v1beta/openai/"
});

const response = await openai.chat.completions.create({
    model: "gemini-helium",
    messages: [
        {   role: "system",
            content: "You are a helpful assistant."
        },
        {
            role: "user",
            content: "Explain to me how AI works",
        },
    ],
});

console.log(response.choices[0].message);
```

```bash
curl "https://generativelanguage.googleapis.com/v1beta/openai/chat/completions" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $GEMINI_API_KEY" \
  -d '{
    "model": "gemini-helium",
    "messages": [
      {
        "role": "user",
        "content": "Explain to me how AI works"
      }
    ]
  }'
```

Thinking via `reasoning_effort` (uses the `client` above):

```python
response = client.chat.completions.create(
    model="gemini-helium",
    reasoning_effort="low",
    messages=[
        {   "role": "system",
            "content": "You are a helpful assistant."
        },
        {
            "role": "user",
            "content": "Explain to me how AI works"
        }
    ]
)
```

Gemini-specific fields via `extra_body`:

```python
response = client.chat.completions.create(
    model="gemini-helium",
    messages=[{"role": "user", "content": "Explain to me how AI works"}],
    extra_body={
      'extra_body': {
        "google": {
          "thinking_config": {
            "thinking_level": "high",
            "include_thoughts": True
          }
        }
      }
    }
)
```

Other sections of the page (most with Python / JavaScript / REST samples): Streaming (`stream=True`), Function calling, Image understanding, Generate an image (`client.images.generate`), Generate a video (shutdown notice only), Audio understanding, Structured output, Embeddings (`client.embeddings.create`), Batch API, Flex and Priority inference (`service_tier`), List models, Retrieve a model.

Embeddings example:

```python
response = client.embeddings.create(
    input="Your text string goes here",
    model="gemini-embedding-2"
)

print(response.data[0].embedding)
```

REST endpoints shown on the page: `https://generativelanguage.googleapis.com/v1beta/openai/chat/completions`, `.../openai/images/generations`, `.../openai/embeddings`, `.../openai/models`, `.../openai/models/gemini-helium`.

## Options / Props

Thinking mapping (`reasoning_effort` -> Gemini):

| `reasoning_effort` (OpenAI) | `thinking_level` (Gemini 4) | `thinking_level` (Gemini 3.1 Flash-Lite) | `thinking_level` (Gemini 3 Flash) | `thinking_budget` (Gemini 2.5) |
|---|---|---|---|---|
| `minimal` | `minimal` (`gemini-helium`), Not supported (other Gemini 4 models) | `minimal` | `minimal` | `1,024` |
| `low` | `low` | `low` | `low` | `1,024` |
| `medium` | `medium` | `medium` | `medium` | `8,192` |
| `high` | `high` | `high` | `high` | `24,576` |
| `xhigh` | `xhigh` (`gemini-4-neon`, `gemini-helium`, and `gemini-4-hydrogen` only) | Not supported | Not supported | Not supported |

`extra_body` parameters (enable Gemini features not available on OpenAI models):

| Parameter | Type | Endpoint | Description |
|---|---|---|---|
| `cached_content` | Text | Chat | Corresponds to Gemini's general content cache. |
| `thinking_config` | Object | Chat | Corresponds to Gemini's ThinkingConfig. |
| `aspect_ratio` | Text | Images | Output aspect ratio (e.g., `"16:9"`, `"1:1"`, `"9:16"`). |
| `generation_config` | Object | Images | Gemini generation config object (e.g., `{"responseModalities": ["IMAGE"], "candidateCount": 2}`). |
| `safety_settings` | List | Images | Custom safety threshold filters (e.g., `[{"category": "HARM_CATEGORY_HATE_SPEECH", "threshold": "BLOCK_NONE"}]`). |
| `tools` | List | Images | Enables grounding (e.g., `[{"google_search": {}}]`). Only for `gemini-3-pro-image-preview`. |

## Notes

- Source: https://aistudio.google.com/docs/openai (fetched 2026-12-23; the whole page was compared).
- Availability: OpenAI-compatible endpoint under `v1beta` (`/v1beta/openai/`). This page is an OpenAI SDK compatibility layer for Gemini models, not the Gemini-native API.
- Distance: the OpenAI SDK itself, Responses API, and OpenAI Chat Completions / Realtime / image / Sora APIs are covered by openai-api-core (and openai-images-video / openai-realtime-audio). This page only shows how to point those clients at the Gemini endpoint.
- If no `reasoning_effort` is specified, Gemini uses the model's default level or budget. Set `reasoning_effort` to `"none"` to disable thinking for 2.5 models; reasoning cannot be turned off for Gemini 3 or Gemini 4 models.
- `reasoning_effort: "minimal"` works on `gemini-helium` (near-off thinking) and returns a `400 INVALID_ARGUMENT` error on `gemini-4-carbon`, `gemini-4-neon`, and `gemini-4-hydrogen`.
- `reasoning_effort` and `thinking_level` / `thinking_budget` overlap and cannot be used at the same time.
- Gemini 3 supports OpenAI compatibility for thought signatures in chat completion APIs (see the thought signatures page of the Gemini docs).
- Image generation: models `gemini-2.5-flash-image` or `gemini-3-pro-image-preview`; supported parameters are `prompt`, `model`, `n`, `size`, and `response_format`; other parameters not listed here or in `extra_body` are silently ignored. Grounding with Google Search is only available on Gemini 3 and newer models.
- Video generation: the source warns that Veo 3.1 Preview (`veo-3.1-generate-preview`, `veo-3.1-fast-generate-preview`, `veo-3.1-lite-generate-preview`) was shut down on October 22, 2026; migrate to Gemini Omni Flash (`gemini-omni-1.2-flash`) via the native Google GenAI SDK (Interactions API) or the GA models on the Gemini Enterprise Agent Platform. Video generation with `gemini-omni-1.2-flash` is not supported on the OpenAI-compatible `/v1/videos` endpoint. The page no longer documents any video parameters.
- Embeddings: `gemini-embedding-2` for multimodal embeddings, `gemini-embedding-001` for text-only.
- Adapted from the official examples: the source passes the literal string `"GEMINI_API_KEY"` as the API key; the first Python and JavaScript examples read the `GEMINI_API_KEY` environment variable instead.
- The page still names some image models that are retired or retiring. Per the deprecations page (fetched 2026-12-23): `gemini-3-pro-image-preview` shut down on June 25, 2026 (use `gemini-3-pro-image`), and `gemini-2.5-flash-image` shuts down on March 15, 2027 (replacement `gemini-3.1-flash-lite-image`). `gemini-omni-1.1-flash` requests route to `gemini-omni-1.2-flash` since December 10, 2026.
- Batch API: OpenAI compatibility supports creating a batch, monitoring status, and viewing results; upload / download compatibility is not supported, so the regular `genai` client handles file upload / download. JSONL uses OpenAI input format; for embeddings switch the `create` `endpoint` and the JSONL `url` / `model` keys.
- `service_tier` (`priority` / `flex`) matches OpenAI's parameter in name and logic; default is `standard` (equivalent to `default` for OpenAI).
- Source typos transcribed as written: the extra_body `cached_content` example sets `base_url="https://generativelanguage.googleapis.com/v1beta/"` (without `/openai/`); the batch embeddings JSONL comment shows `"ggemini-embedding-001"` in one line.
- Support for the OpenAI libraries is stated to be in beta while feature support is extended.

## Related

- [api-versions.md](./api-versions.md)
- [migrate-genai-sdk.md](./migrate-genai-sdk.md)
