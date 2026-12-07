---
source: https://docs.grok.com/developers/quickstart
---

# Install and Auth

Install the SDKs used with the Grok API and set the `XAI_API_KEY` environment variable.

## Signature / Usage

### Set the API key

```bash
export XAI_API_KEY="your_api_key"
```

Or add it to a `.env` file in your project directory:

```bash
XAI_API_KEY=your_api_key
```

### Install the xAI Python SDK

```bash
pip install xai-sdk
```

### Install the OpenAI Python SDK (for the OpenAI-compatible endpoint)

```bash
pip install openai
```

### Install the OpenAI JavaScript SDK (for the OpenAI-compatible endpoint)

```bash
npm install openai
```

### Install the Vercel AI SDK provider

```bash
npm install ai @ai-sdk/xai zod
```

### Install the TypeScript SDK

Requires Node.js 22.13 or later and an ESM project.

```bash
npm install @grok/sdk
```

```bash
pnpm add @grok/sdk
```

```bash
yarn add @grok/sdk
```

```bash
bun add @grok/sdk
```

### Set the API key for the TypeScript SDK

```bash
export XAI_API_KEY="your-api-key"
```

### Print each TypeScript SDK request as a cURL command

```bash
XAI_DEBUG=1 node app.js
```

## Notes

- The TypeScript SDK reads `XAI_API_KEY` or `GROK_API_KEY` (`XAI_API_KEY` takes precedence when both are set). It is pre-1.0 and experimental; pin an exact version.
- The placeholders `your_api_key` and `your-api-key` are the source's placeholders; replace them with a real key from the console and never commit it.
- `@grok/sdk` is also published identically as `@xai-official/sdk`.
- `XAI_DEBUG=1` redacts authentication headers and omits request bodies.
- This is the xAI Grok API (api.x.ai), unrelated to Groq (a different company's inference service).
- Source: https://docs.grok.com/developers/quickstart (retrieved 2026-12-07)
- Source: https://docs.grok.com/developers/sdk/typescript (retrieved 2026-12-07)
- Source: https://docs.grok.com/developers/sdk/typescript/configuration (retrieved 2026-12-07)

## Related

- [curl-quickstart](./curl-quickstart.md)
- [endpoints](./endpoints.md)
