---
source: https://opencode.ai/docs/console/api/ai-sdk/
---

# AI SDK

[`@opencode/ai-sdk-provider`](https://www.npmjs.com/package/@opencode/ai-sdk-provider) calls OpenCode models from the [AI SDK](https://ai-sdk.dev). It sends each model's requests in that model's own API and returns what the request cost.

```bash
npm install @opencode/ai-sdk-provider ai
```

```ts
import { opencode } from "@opencode/ai-sdk-provider"
import { generateText } from "ai"

const { text } = await generateText({
  model: opencode("kimi-k3"),
  prompt: "Say hi",
})
```

## Signature / Usage

### Authentication

The provider reads a [personal API key](https://opencode.ai/docs/console/api/#personal-api-keys) or a [service account key](https://opencode.ai/docs/console/api/#service-accounts) from `OPENCODE_API_KEY`. To pass one yourself, create a provider with `createOpenCode`.

```ts
import { createOpenCode } from "@opencode/ai-sdk-provider"

const opencode = createOpenCode({ apiKey: process.env.MY_OPENCODE_KEY })
```

### Models

`opencode(model)` takes any model ID from the [model list](https://opencode.ai/docs/console/api/models/). The package calls Claude models through Messages, GPT models through Responses, Gemini models through `generateContent`, and other models through Chat Completions, the same [endpoints](https://opencode.ai/docs/console/api/inference/#endpoints) you'd call yourself.

```ts
opencode("glm-5.3")
opencode("deepseek-v4.1-flash")
opencode("claude-sonnet-5-5")
```

Embedding, image and decision models have their own methods.

```ts
opencode.embeddingModel("qwen3-embedding-8b")
opencode.imageModel("gemini-nano-banana-2.1")
opencode.decisionModel("jev-1.14")
```

### Go

`opencode.go(model)` calls [Go](https://opencode.ai/docs/console/go/) models and charges them to your Go subscription. Go requires a session ID for each conversation: pass it as `sessionId`.

```ts
await generateText({
  model: opencode.go("glm-5.3"),
  prompt: "Say hi",
  providerOptions: { opencode: { sessionId: conversationID } },
})
```

To use one session ID for every request, pass it to `createOpenCode({ sessionId })`.

### Connected providers

`opencode.connection(id)` calls the models of a provider you [connected](https://opencode.ai/docs/console/providers/), with that provider's key. The connection ID (`conn_...`) is on the provider's page in the Console.

```ts
const openrouter = opencode.connection("conn_...")

await generateText({ model: openrouter("moonshotai/kimi-k3"), prompt: "Say hi" })
```

### Usage

Every response carries what the request cost at `providerMetadata.opencode.usage`, with the same fields as the [Inference API's cost](https://opencode.ai/docs/console/api/inference/#cost) in camelCase. A stream reports it when it finishes.

```ts
const { providerMetadata } = await generateText({ model: opencode("kimi-k3"), prompt: "Say hi" })

providerMetadata?.opencode?.usage
// { cost: 0.00041, listCost: 0.00041, billingSource: "balance", tokens: { input: 12, output: 24, ... } }
```

`providerMetadata.opencode.requestId` is the ID OpenCode logged the request under. Include it when you contact support.

## Notes

- Source: https://opencode.ai/docs/console/api/ai-sdk/ (anomalyco/opencode tag v2.5.1, commit d98c6c1, retrieved 2026-12-10)
- Distinct from the OpenCode server HTTP API covered by opencode-build.
- `@opencode/ai-sdk-provider` is the Console provider for the Vercel AI SDK; the AI SDK itself (`ai`, `generateText`) is covered by vercel-ai-sdk.

## Related

- [API Overview](./overview.md)
- [Inference API](./inference.md)
- [Model endpoints](../console/models-endpoints.md)
