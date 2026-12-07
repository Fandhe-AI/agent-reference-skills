---
source: https://docs.grok.com/developers/sdk/typescript
---

# TypeScript SDK overview

`@grok/sdk` is the official typed ESM client built on the SpaceXSI REST API, with no runtime dependencies. It covers Responses and streaming, structured output, tools, image and video generation, files and batch processing, voice, and tokenization / model / account lookup.

## Signature / Usage

```bash
npm install @grok/sdk
pnpm add @grok/sdk
yarn add @grok/sdk
bun add @grok/sdk
```

```bash
export XAI_API_KEY="your-api-key"
```

```typescript
import { Grok } from '@grok/sdk';

const client = new Grok();

const response = await client.responses.create({
  model: 'grok-4.7',
  input: 'Explain why the sky is blue in one sentence.',
});

console.log(response.toText());
```

## Notes

- Requirements: Node.js 22.13 or later; a SpaceXSI API key; an ESM project (`"type": "module"` in `package.json` or `.mts`/`.mjs` entrypoints).
- Experimental: the SDK is pre-1.0 and its interfaces may change between releases. Pin an exact version in `package.json` and check the changelog (https://github.com/xai-org/xai-sdk-ts/blob/main/CHANGELOG.md) when upgrading.
- Every release is also published identically as `@xai-official/sdk` with the same build and version. If you install `@xai-official/sdk`, import from `@xai-official/sdk` and `@xai-official/sdk/tools` instead.
- `Grok` reads `XAI_API_KEY` or `GROK_API_KEY` automatically (`XAI_API_KEY` takes precedence when both are set).
- Keep API keys on the server. The SDK blocks browser and Worker environments by default.
- The client class is also exported as `SpaceXSI` (and as the deprecated alias `SpaceXAI`).
- Resources: GitHub repository https://github.com/xai-org/xai-sdk-ts, issue tracker https://github.com/xai-org/xai-sdk-ts/issues, Inference API reference https://docs.grok.com/developers/rest-api-reference/inference.
- Grok (xAI) is unrelated to Groq, the inference service; this is the xAI Grok API client, not the Groq SDK.
- Source: https://docs.grok.com/developers/sdk/typescript (retrieved 2026-12-07)

## Related

- [Client configuration](./client-configuration.md)
- [Streaming](./streaming.md)
- [Function calling](./function-calling.md)
