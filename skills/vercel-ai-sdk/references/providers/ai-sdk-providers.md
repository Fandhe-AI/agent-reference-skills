---
source: https://ai-sdk.dev/providers/ai-sdk-providers
---

# AI SDK Providers

The AI SDK comes with several first-party providers for interacting with different language models, plus community providers built on the Language Model Specification. Not all providers support all AI SDK features.

## Signature / Usage

```ts
import { generateText } from 'ai';
import { openai } from '@ai-sdk/openai';

const { text } = await generateText({
  model: openai('gpt-6-astra'),
  prompt: 'Invent a new holiday and describe its traditions.',
});
```

### Provider support

Excerpt of the official capability table (Image Input / Object Generation / Tool Usage / Tool Streaming). Model IDs are copied as written; the table is not exhaustive.

| Provider | Model | Image Input | Object Generation | Tool Usage | Tool Streaming |
| --- | --- | --- | --- | --- | --- |
| OpenAI | `gpt-6.3-astra` | yes | yes | yes | yes |
| OpenAI | `gpt-6.2-astra` | yes | yes | yes | yes |
| OpenAI | `gpt-6.2-sol` | yes | yes | yes | yes |
| OpenAI | `gpt-6-astra` | yes | yes | yes | yes |
| OpenAI | `gpt-6.1-terra` | yes | yes | yes | yes |
| OpenAI | `gpt-5.5` | yes | yes | yes | yes |
| OpenAI | `gpt-4o` | yes | yes | yes | yes |
| Anthropic | `claude-opus-5-6` | yes | yes | yes | yes |
| Anthropic | `claude-opus-5-5` | yes | yes | yes | yes |
| Anthropic | `claude-sonnet-5-6` | yes | yes | yes | yes |
| Anthropic | `claude-sonnet-5-5` | yes | yes | yes | yes |
| Anthropic | `claude-haiku-5-5` | yes | yes | yes | yes |
| Anthropic | `claude-fable-5-2` | yes | yes | yes | yes |
| Google | `gemini-helium` | yes | yes | yes | yes |
| Google | `gemini-4-neon` | yes | yes | yes | yes |
| Google | `gemini-4-hydrogen` | yes | yes | yes | yes |
| Google | `gemini-3.8-flash` | yes | yes | yes | yes |
| Google | `gemini-2.5-pro` | yes | yes | yes | yes |
| Google Vertex | `gemini-helium` | yes | yes | yes | yes |
| Google Vertex | `gemini-4-neon` | yes | yes | yes | yes |
| Google Vertex | `gemini-4-hydrogen` | yes | yes | yes | yes |
| Google Vertex | `gemini-3.8-flash` | yes | yes | yes | yes |
| Mistral | `mistral-large-latest` | no | yes | yes | yes |
| Cohere | `command-a-plus-05-2026` | yes | yes | yes | yes |
| Cohere | `command-a-03-2025` | no | yes | yes | yes |
| DeepSeek | `deepseek-v4-pro` | no | yes | yes | yes |
| Groq | `llama-3.3-70b-versatile` | no | yes | yes | yes |
| Together AI | `meta-llama/Meta-Llama-3.3-70B-Instruct-Turbo` | no | no | no | no |
| Fireworks | `accounts/fireworks/models/deepseek-v3` | no | yes | yes | no |
| DeepInfra | `meta-llama/Llama-4-Scout-17B-16E-Instruct` | yes | no | no | no |

The full page also lists xAI Grok, Moonshot AI, Alibaba, Cerebras, Hugging Face, and Baseten rows.

## Notes

- First-party provider pages listed in the site's provider cards but not covered by this skill's references: xAI, Azure, Groq, Mistral, Google Vertex, Cohere, DeepSeek, and others (only AI Gateway, OpenAI, Anthropic, Google, Amazon Bedrock and OpenAI-compatible are recorded here).
- New first-party provider pages at ai@7.1.19, not covered by this skill: Inworld (`@ai-sdk/inworld`, speech and transcription; https://ai-sdk.dev/providers/ai-sdk-providers/inworld) and Meta (`@ai-sdk/meta`, Muse models through the Meta Model API; https://ai-sdk.dev/providers/ai-sdk-providers/meta). New community providers: deAPI (`@deapi/ai-sdk-provider`; https://ai-sdk.dev/providers/community-providers/deapi) and Membase (`@membaseai/vercel-ai-sdk`; https://ai-sdk.dev/providers/community-providers/membase).
- Community providers are created with the Language Model Specification (see `custom-providers` in the community section of the official site).
- Provider packages here are AI SDK adapters; the underlying provider APIs are covered by openai-api-core, anthropic-api-core and other provider-specific skills.

- Source: https://ai-sdk.dev/providers/ai-sdk-providers (ai@7.1.19, retrieved 2026-12-24)
- Capability table update (ai@7.1.4): the xAI `grok-4`, `grok-3` and `grok-3-mini` rows now show Image Input as supported; the Cohere `command-r-plus` and `command-r` rows are renamed `command-r-plus-08-2024` and `command-r-08-2024`.
- Capability table update (ai@7.1.19): adds the `gpt-6.3-astra`, `claude-opus-5-6`, `claude-sonnet-5-6` and `gemini-helium` (Google and Google Vertex) rows; the xAI `grok-4-fast-reasoning` and `grok-3` rows are gone.

## Related

- [AI Gateway](./ai-gateway.md)
- [OpenAI](./openai.md)
- [Anthropic](./anthropic.md)
- [Google](./google.md)
- [Amazon Bedrock](./amazon-bedrock.md)
- [OpenAI Compatible Providers](./openai-compatible-providers.md)
