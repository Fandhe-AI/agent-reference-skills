---
source: https://developers.cloudflare.com/workers-ai/models/apertus-v1.5-8b/, https://developers.cloudflare.com/workers-ai/models/deepseek-v4.1-flash-1017/, https://developers.cloudflare.com/workers-ai/models/deepseek-v4.1-flash-1214/, https://developers.cloudflare.com/workers-ai/models/eurollm-9b-it/, https://developers.cloudflare.com/workers-ai/models/gemma-4-26b-a4b-it/, https://developers.cloudflare.com/workers-ai/models/gemma-sea-lion-v4-27b-it/, https://developers.cloudflare.com/workers-ai/models/glm-4.7-flash/, https://developers.cloudflare.com/workers-ai/models/glm-5.3/, https://developers.cloudflare.com/workers-ai/models/gpt-oss-120b/, https://developers.cloudflare.com/workers-ai/models/gpt-oss-20b/, https://developers.cloudflare.com/workers-ai/models/granite-4.0-h-micro/, https://developers.cloudflare.com/workers-ai/models/inkling-2-small/, https://developers.cloudflare.com/workers-ai/models/llama-3.2-11b-vision-instruct/, https://developers.cloudflare.com/workers-ai/models/llama-3.3-70b-instruct-fp8-fast/, https://developers.cloudflare.com/workers-ai/models/llama-4-scout-17b-16e-instruct/, https://developers.cloudflare.com/workers-ai/models/llama-guard-3-8b/, https://developers.cloudflare.com/workers-ai/models/mistral-7b-instruct-v0.2-lora/, https://developers.cloudflare.com/workers-ai/models/mistral-small-3.1-24b-instruct/, https://developers.cloudflare.com/workers-ai/models/phonellm-mini-alpha-2/, https://developers.cloudflare.com/workers-ai/models/qwen2.5-coder-32b-instruct/, https://developers.cloudflare.com/workers-ai/models/qwen3.8-27b/
---

# Text Generation Models

Catalog of the Workers AI "Text Generation" language models (chat, instruct, reasoning, vision-capable, and LoRA base models), run with `env.AI.run(modelId, input)`.

## Signature / Usage

Snippet taken from https://developers.cloudflare.com/workers-ai/models/llama-3.3-70b-instruct-fp8-fast/ (the same call shape applies to every model below; only the model ID changes).

```ts
export interface Env {
  AI: Ai;
}

export default {
  async fetch(request, env): Promise<Response> {

    const messages = [
      { role: "system", content: "You are a friendly assistant" },
      {
        role: "user",
        content: "What is the origin of the phrase Hello, World",
      },
    ];
    const response = await env.AI.run("@cf/meta/llama-3.3-70b-instruct-fp8-fast", { messages });

    return Response.json(response);
  },
} satisfies ExportedHandler<Env>;
```

## Options / Props

### Model catalog

Values are transcribed from each page's "Model Info" table. `—` means the page states nothing for that column. Context window is in tokens. Pricing is per million tokens ("M") exactly as stated; "cached" is the stated cached-input rate.

| Model ID | Provider | Context window | Properties as stated | Unit pricing |
|----------|----------|----------------|----------------------|--------------|
| `@cf/swiss-ai/apertus-v1.5-8b` | swiss-ai | 262,144 | Function calling, Vision, Zero data retention; access requires a request form (see Notes) | — |
| `@cf/deepseek-ai/deepseek-v4.1-flash-1017` | DeepSeek | 1,048,576 | Function calling, Reasoning (`none` `low` `high` (default) `max`), Vision, Zero data retention, Paid access required | $0.30 per M input tokens, $1.20 per M output tokens, $0.006 per M cached input tokens |
| `@cf/deepseek-ai/deepseek-v4.1-flash-1214` | DeepSeek | 1,048,576 | Function calling, Reasoning (`none` `low` `high` (default) `max`), Vision, Zero data retention, Paid access required | $0.30 per M input tokens, $1.20 per M output tokens, $0.006 per M cached input tokens |
| `@cf/utter-project/eurollm-9b-it` | utter-project | 32,000 | Function calling, Zero data retention; access requires a request form (see Notes) | — |
| `@cf/google/gemma-4-26b-a4b-it` | Google | 256,000 | Function calling, Reasoning, Vision, Batch, Zero data retention | $0.10 per M input tokens, $0.30 per M output tokens |
| `@cf/aisingapore/gemma-sea-lion-v4-27b-it` | aisingapore | 128,000 | Zero data retention | $0.351 per M input tokens, $0.555 per M output tokens |
| `@cf/zai-org/glm-4.7-flash` | Zhipu AI | 131,072 | Function calling, Reasoning, Zero data retention | $0.0605 per M input tokens, $0.40 per M output tokens |
| `@cf/zai-org/glm-5.3` | Zhipu AI | 1,048,576 | Function calling, Reasoning (`low` `high` `max` (default)), Zero data retention, Paid access required | $1.40 per M input tokens, $4.40 per M output tokens, $0.26 per M cached input tokens |
| `@cf/openai/gpt-oss-120b` | OpenAI | 128,000 | Function calling, Reasoning (`low` `medium` (default) `high`), Batch, Zero data retention | $0.35 per M input tokens, $0.75 per M output tokens |
| `@cf/openai/gpt-oss-20b` | OpenAI | 128,000 | Function calling, Reasoning (`low` `medium` (default) `high`), Batch, Zero data retention | $0.20 per M input tokens, $0.30 per M output tokens |
| `@cf/ibm-granite/granite-4.0-h-micro` | IBM | 131,000 | Function calling, Zero data retention | $0.017 per M input tokens, $0.112 per M output tokens |
| `@cf/thinkingmachines/inkling-2-small` | Thinking Machines | 1,048,576 | Function calling, Reasoning (`none` `minimal` `low` `medium` `high` (default) `max`), Vision, Paid access required | $0.30 per M input tokens, $1.00 per M output tokens, $0.10 per M cached input tokens |
| `@cf/meta/llama-3.2-11b-vision-instruct` | Meta | 128,000 | Vision, LoRA, Zero data retention | $0.0485 per M input tokens, $0.676 per M output tokens |
| `@cf/meta/llama-3.3-70b-instruct-fp8-fast` | Meta | 24,000 | Function calling, Batch, Zero data retention | $0.293 per M input tokens, $2.253 per M output tokens |
| `@cf/meta/llama-4-scout-17b-16e-instruct` | Meta | 131,000 | Function calling, Vision, Batch, Zero data retention | $0.27 per M input tokens, $0.85 per M output tokens |
| `@cf/meta/llama-guard-3-8b` | Meta | 131,072 | LoRA, Zero data retention | $0.484 per M input tokens, $0.03 per M output tokens |
| `@cf/mistral/mistral-7b-instruct-v0.2-lora` | MistralAI | 15,000 | LoRA, Zero data retention | — |
| `@cf/mistralai/mistral-small-3.1-24b-instruct` | MistralAI | 128,000 | Function calling, Zero data retention | $0.351 per M input tokens, $0.555 per M output tokens |
| `@cf/daily-co/phonellm-mini-alpha-2` | daily-co | 262,140 | Function calling, Zero data retention | $0.06 per M input tokens, $0.24 per M output tokens |
| `@cf/qwen/qwen2.5-coder-32b-instruct` | Qwen | 32,768 | LoRA, Zero data retention | $0.66 per M input tokens, $1.00 per M output tokens |
| `@cf/qwen/qwen3.8-27b` | Qwen | 262,144 | Function calling, Reasoning (`low` `medium` `xhigh` (default)), Vision, Batch, Zero data retention | $0.45 per M input tokens, $3.20 per M output tokens, $0.05 per M cached input tokens |

Models retired on 2026-11-20 are not listed here (see Notes).

### Common input parameters

Parameters shared by the catalog models are on [text-generation-parameters.md](./text-generation-parameters.md). Decision-style models (`@cf/cloudflare/clef`, `@cf/cloudflare/clef-2`, `@cf/cloudflare/clef-flash`, `@cf/cloudflare/clef-omni`, `@cf/cloudflare/clairic`, `@cf/cloudflare/clairic-flash`) are also listed as Text Generation on the Workers AI site but use a different request shape; see [decision-models.md](./decision-models.md).

## Notes

- Four models have a "Paid access required" callout: `@cf/thinkingmachines/inkling-2-small`, `@cf/deepseek-ai/deepseek-v4.1-flash-1017`, `@cf/deepseek-ai/deepseek-v4.1-flash-1214`, and `@cf/zai-org/glm-5.3`. The callout says they are not available through standard Workers Free billing; use the Workers Paid plan or prepaid AI Gateway credits (https://developers.cloudflare.com/ai-gateway/features/unified-billing/, https://developers.cloudflare.com/workers/platform/pricing/#workers).
- `@cf/swiss-ai/apertus-v1.5-8b` and `@cf/utter-project/eurollm-9b-it` state "For access, please fill out this form: https://forms.gle/kgvmkr6ucHN3xNuH6". Neither page has a Parameters section.
- The following pages contain a Batch input/output schema section although their Info table has no Batch row: `@cf/aisingapore/gemma-sea-lion-v4-27b-it`, `@cf/deepseek-ai/deepseek-v4.1-flash-1017`, `@cf/deepseek-ai/deepseek-v4.1-flash-1214`, `@cf/zai-org/glm-5.3`. The table above follows the Info table; the Batch column is folded into "Properties as stated".
- Every page repeats that Workers AI also exposes OpenAI-compatible `/v1/chat/completions` and `/v1/embeddings` endpoints; see [openai-compatibility.md](../workers-ai/openai-compatibility.md).
- LoRA-capable models accept a `lora` input naming the adapter; `@cf/mistral/mistral-7b-instruct-v0.2-lora` is described on its page as a base model that Cloudflare dedicates for inference with LoRA adapters.

- `@cf/thinkingmachines/inkling-2-small` (Inkling 2 Small, Thinking Machines Lab) is a multimodal Mixture-of-Experts model with 594B total and 18B active parameters and up to 1M tokens of context; it accepts text and image input and generates text, with built-in reasoning and tool calling. Its reasoning efforts are `max`, `high` (default), `medium`, `low`, `minimal`, `none`; `xhigh` is normalized to `max`, and `null` / `auto` to `high`. It uses the same OpenAI-style input schema as the other recent models (see [text-generation-parameters.md](./text-generation-parameters.md)). It is paid-only (Workers Paid or prepaid AI Gateway credits). The model's catalog entry does not state a Batch or Zero data retention property, so none is listed. Pricing: $0.30 / $0.10 cached / $1.00 per M tokens (input / cached input / output). Source: https://developers.cloudflare.com/workers-ai/models/inkling-2-small/ (pin 34d908a / fetched 2026-11-14).
- Retired on 2026-11-20: the text-generation models `@cf/deepseek-ai/deepseek-r1-distill-qwen-32b`, `@cf/nvidia/nemotron-3-120b-a12b`, `@cf/deepseek-ai/deepseek-v4-pro-0813`, `@cf/deepseek-ai/deepseek-v4-flash-0731`, `@cf/qwen/qwq-32b`, `@cf/qwen/qwen3-30b-a3b-fp8`, `@cf/moonshotai/kimi-k2.6`, `@cf/moonshotai/kimi-k2.7-code`, `@cf/zai-org/glm-5.2`, `@cf/zai-org/glm-5.3-flash`, `@cf/meta-llama/llama-2-7b-chat-hf-lora`, `@cf/google/gemma-2b-it-lora`, `@cf/google/gemma-7b-it-lora`, `@cf/meta/llama-3.1-8b-instruct-fp8`, `@cf/meta/llama-3.2-1b-instruct`, `@cf/meta/llama-3.2-3b-instruct`. Requests fail with HTTP `410 Gone` and error code `5028` (see [errors.md](../workers-ai/errors.md)). The announcement's recommended replacements are `@cf/deepseek-ai/deepseek-v4.1-flash-1017` and `@cf/zai-org/glm-5.3` (frontier needs), `@cf/google/gemma-4-26b-a4b-it` and `@cf/qwen/qwen3.8-27b` (smaller needs). Source: https://developers.cloudflare.com/changelog/post/2026-11-05-planned-model-deprecations/ (fetched 2026-12-23).
- `@cf/deepseek-ai/deepseek-v4.1-flash-1214` updates `deepseek-v4.1-flash-1017` with the same pricing. On 2026-12-28, Workers AI is scheduled to automatically alias `@cf/deepseek-ai/deepseek-v4.1-flash-1017` to `@cf/deepseek-ai/deepseek-v4.1-flash-1214`; requests to the 1017 ID will continue to work and will be served by 1214. Source: https://developers.cloudflare.com/changelog/post/2026-12-14-deepseek-v4.1-flash-1214-workers-ai/ and https://developers.cloudflare.com/workers-ai/models/deepseek-v4.1-flash-1214/ (pin 41582ade / fetched 2026-12-23).

## Related

- [text-generation-parameters.md](./text-generation-parameters.md)
- [decision-models.md](./decision-models.md)
- [image-to-text.md](./image-to-text.md)
- [text-embeddings.md](./text-embeddings.md)
