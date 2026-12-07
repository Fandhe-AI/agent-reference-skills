---
source: https://docs.grok.com/overview
---

# Grok API overview

Entry page of the Grok API docs: model families (Code, Responses, Voice, Image, Video API), a minimal OpenAI-SDK quick start against `https://api.x.ai/v1`, and links to the main guides.

## Signature / Usage

```python
from openai import OpenAI

client = OpenAI(
    api_key="YOUR_XAI_API_KEY",
    base_url="https://api.x.ai/v1",
)

response = client.responses.create(
    model="grok-4.7",
    input="Fix this function and explain the bug: function median(a){a.sort();return a[a.length/2]}",
)

print(response.output_text)
```

```bash
curl https://api.x.ai/v1/responses \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $XAI_API_KEY" \
  -d '{
    "model": "grok-4.7",
    "input": "Fix this function and explain the bug: function median(a){a.sort();return a[a.length/2]}"
}'
```

## Options / Props

| Model family | Description | Highlights |
| --- | --- | --- |
| Code API | Agentic coding with Grok Build (grok-4.7), our coding model, on the API and in Grok Build. | Agentic coding workflows; Powers Grok Build; Available on the Grok API |
| Responses API | Generate text, have conversations, use tools, and build AI-powered applications. | Generate text; Multi-turn chat; Function calling |
| Voice API | Convert text to natural speech or transcribe audio with our voice models. | Text to speech; Speech to text; Real-time voice |
| Image API | Generate stunning images from text, edit existing images, and understand visual content. | Generate images; Edit images; Precise control |
| Video API | Bring an image to life, start from a simple text prompt, or refine a complex cinematic sequence. | Generate videos; Edit videos; Precise control |

## Notes

- This is the xAI Grok API (`https://api.x.ai/v1`, `xai-sdk`, OpenAI-compatible). It is unrelated to the inference service spelled "Groq".
- Grok Build is the xAI coding agent product, a different product from Claude Code (anthropic-claude-code-* skills), OpenAI Codex (openai-codex) and OpenCode (opencode-usage); see the xai-grok-build skill.
- Linked guides: Quickstart (https://docs.grok.com/developers/quickstart), Grok Build overview (https://docs.grok.com/build), Grok Bot (https://docs.grok.com/grok-bot/overview), Models (https://docs.grok.com/developers/models), Pricing (https://docs.grok.com/developers/pricing), Function calling (https://docs.grok.com/developers/tools/function-calling), Web search (https://docs.grok.com/developers/tools/web-search), Structured outputs (https://docs.grok.com/developers/model-capabilities/text/structured-outputs), Batch API (https://docs.grok.com/developers/advanced-api-usage/batch-api), API reference (https://docs.grok.com/developers/rest-api-reference/inference), Community integrations (https://docs.grok.com/developers/community), Release notes (https://docs.grok.com/developers/release-notes).
- Source: https://docs.grok.com/overview (retrieved 2026-12-07)

## Related

- [Quickstart](./quickstart.md)
- [Models](./models.md)
- [Pricing](./pricing.md)
- [Release notes](./release-notes.md)
