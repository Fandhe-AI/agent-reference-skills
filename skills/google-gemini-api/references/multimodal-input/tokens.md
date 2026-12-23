---
source: https://ai.google.dev/gemini-api/docs/tokens
---

# Understand and count tokens

Gemini input and output are processed in tokens: about 4 characters per token; 100 tokens is about 60-80 English words. Count tokens before sending with `count_tokens`, or read `usage` from the interaction response.

## Signature / Usage

Python:

```python
# This will only work for SDK newer than 2.0.0
from google import genai

client = genai.Client()
prompt = "The quick brown fox jumps over the lazy dog."

# Count tokens before sending
total_tokens = client.models.count_tokens(
    model="gemini-helium",
    contents=prompt
)
print("total_tokens:", total_tokens.total_tokens)

# Get usage from interaction
interaction = client.interactions.create(
    model="gemini-helium",
    input=prompt
)
print(interaction.usage)
```

JavaScript:

```javascript
// This will only work for SDK newer than 2.0.0
import { GoogleGenAI } from '@google/genai';

const client = new GoogleGenAI({});
const prompt = "The quick brown fox jumps over the lazy dog.";

// Count tokens before sending
const countResponse = await client.models.countTokens({
    model: "gemini-helium",
    contents: prompt,
});
console.log(countResponse.totalTokens);

// Get usage from interaction
const interaction = await client.interactions.create({
    model: "gemini-helium",
    input: prompt,
});
console.log(interaction.usage);
```

REST:

```bash
# Specifies the API revision to avoid breaking changes when they become default
curl -X POST "https://generativelanguage.googleapis.com/v1beta/models/gemini-helium:countTokens" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -H "Api-Revision: 2026-05-20" \
  -d '{"contents": [{"parts": [{"text": "The quick brown fox."}]}]}'
```

Multimodal (image + text), Python:

```python
# This will only work for SDK newer than 2.0.0
uploaded_file = client.files.upload(file="path/to/image.jpg")

# Count tokens for image + text
total_tokens = client.models.count_tokens(
    model="gemini-helium",
    contents=["Tell me about this image", uploaded_file]
)
print(f"Total tokens: {total_tokens}")

# Generate with image
interaction = client.interactions.create(
    model="gemini-helium",
    input=[
        {"type": "text", "text": "Tell me about this image"},
        {"type": "image", "uri": uploaded_file.uri, "mime_type": uploaded_file.mime_type}
    ]
)
print(interaction.usage)
```

System instructions and tools count as input tokens (Python):

```python
# This will only work for SDK newer than 2.0.0
interaction = client.interactions.create(
    model="gemini-helium",
    input="Hello!",
    system_instruction="You are a helpful assistant who speaks like a pirate."
)

# system_instruction tokens included in total_input_tokens
print(f"Input tokens: {interaction.usage.total_input_tokens}")
```

```python
# This will only work for SDK newer than 2.0.0
tools = [
    {
        "type": "function",
        "name": "get_weather",
        "description": "Get current weather",
        "parameters": {
            "type": "object",
            "properties": {
                "location": {"type": "string"}
            }
        }
    }
]

interaction = client.interactions.create(
    model="gemini-helium",
    input="What's the weather in Tokyo?",
    tools=tools
)

print(f"Input tokens: {interaction.usage.total_input_tokens}")
print(f"Tool use tokens: {interaction.usage.total_tool_use_tokens}")
```

Context window size from model info (Python / JavaScript):

```python
# This will only work for SDK newer than 2.0.0
model_info = client.models.get(model="gemini-helium")
print(f"Input token limit: {model_info.input_token_limit}")
print(f"Output token limit: {model_info.output_token_limit}")
```

```javascript
// This will only work for SDK newer than 2.0.0
const modelInfo = await client.models.get({ model: "gemini-helium" });
console.log(`Input token limit: ${modelInfo.inputTokenLimit}`);
console.log(`Output token limit: ${modelInfo.outputTokenLimit}`);
```

## Options / Props

`interaction.usage` fields:

| Name | Description |
|------|-------------|
| `total_input_tokens` | Input tokens (includes system instruction and tool definitions) |
| `total_output_tokens` | Output tokens |
| `total_thought_tokens` | Thinking tokens |
| `total_cached_tokens` | Cached content tokens |
| `total_tool_use_tokens` | Tool use tokens |
| `total_tokens` | Total |

Video token usage by processing mode:

| Processing mode | Frames sampled | Tokens per second | Tokens for 60s video |
| --- | --- | --- | --- |
| Auto | Automatic by duration (static for short videos, agentic for long videos) | Matches the resolved mode | Matches the resolved mode |
| Static | 1 FPS (all frames) | ~100 (default low resolution) / ~300 (high resolution) | ~6,000 (default) / ~18,000 (high) |
| Agentic | Dynamic (on demand) | Variable (up to 88% fewer) | Typically 1,500 to 3,000 |

## Notes

- For Gemini 3 models media-resolution.md lists different per-media token counts (e.g. audio 25 tokens/s vs 32 tokens/s here).
- `count_tokens` returns the total number of tokens in the input only; call it before sending to check request size. With `previous_interaction_id`, the `usage` of the later interaction includes tokens from both turns.
- Multimodal tokenization: images <= 384 pixels in both dimensions count as 258 tokens, larger images are tiled into 768x768 tiles of 258 tokens each; video 263 tokens per second (static processing); audio 32 tokens per second.
- Agentic video tokens are reported in `total_input_tokens` (video reference + prompt), `total_thought_tokens` (navigation thinking), `total_tool_use_tokens` (transcript, frames, audio loaded on demand) and `total_output_tokens` (final answer). Static estimates assume 1 FPS; a custom frame rate scales token usage proportionally.
- Audio example from the page: a 60-second clip is approximately `32 * 60 = 1,920` tokens; a 60-second video is approximately `100 * 60 = 6,000` tokens. The ~100 tokens/s video figure (code comment and processing-mode table on the source page) is inconsistent with the 263 tokens per second rate stated on the same page (static processing).
- Context window: Gemini 4 models (`gemini-helium`, `gemini-4-carbon`, `gemini-4-neon`, `gemini-4-hydrogen`) share a single 1M-token window (`1,048,576` tokens) across input, thinking, and output. Synchronous responses (`background=False`) are capped at `65,536` output tokens by default; [long decode](../interactions-core/long-decode.md) generates up to `1,048,576`. If input plus `max_output_tokens` exceeds the window, the API caps the output limit to the remaining space. Gemini 3 and 2.5 models use separate input (`1,048,576`) and output (`65,536`) budgets. Sizes per model are on the Models page.
- The `count_tokens` snippets are marked "This will only work for SDK newer than 2.0.0".
- Page also has Java, Go and C# examples; not reproduced here.
- API availability: `models.countTokens` (v1beta REST) alongside Interactions API `usage`. A separate tokens page exists in the generate-content category.
- Video under `AUTO` processing: `client.models.count_tokens` (the generateContent endpoint; there is no `client.interactions.count_tokens`) accepts `media_processing="AUTO"` or `"AGENTIC"` on `Part`. It returns the full static count for short videos and `0` video tokens for long videos routed to agentic processing. When `media_processing` is omitted on a model that defaults to `AUTO`, the SDK version minimums in [video-understanding](./video-understanding.md) apply: older SDKs and direct REST callers receive static counts unless `media_processing="AUTO"` is set.
- Source: https://aistudio.google.com/docs/tokens (fetched 2026-12-23).

## Related

- [media-resolution](./media-resolution.md)
- [long-context](./long-context.md)
- [video-understanding](./video-understanding.md)
