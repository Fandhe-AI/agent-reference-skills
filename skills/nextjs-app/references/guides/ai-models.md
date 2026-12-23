# Calling AI Models

Call a language model from a Route Handler with the AI SDK and stream the response as text is generated. Keeping model calls on the server protects credentials and works on any host that supports Next.js streaming.

## Signature / Usage

```bash
npm install ai@7
```

The following endpoint has no authentication or rate limiting and calls a billable model: use it for local testing only, and add both before deploying it (see Notes).

```ts filename="app/api/generate/route.ts"
import { createTextStreamResponse, streamText, toTextStream } from 'ai'

export async function POST(request: Request) {
  const body = await request.json().catch(() => null)
  const prompt = body?.prompt

  if (typeof prompt !== 'string' || !prompt.trim()) {
    return Response.json({ error: 'A prompt is required' }, { status: 400 })
  }

  const result = streamText({
    model: 'anthropic/claude-sonnet-5',
    prompt,
  })

  return createTextStreamResponse({
    stream: toTextStream({ stream: result.stream }),
  })
}
```

```bash
curl -N http://localhost:3000/api/generate \
  -H 'Content-Type: application/json' \
  -d '{"prompt":"Explain what a Next.js Route Handler does in one sentence."}'
```

```ts filename="app/api/generate/route.ts"
const result = streamText({
  model: 'anthropic/claude-sonnet-5',
  prompt,
  providerOptions: {
    gateway: {
      models: ['google/gemini-3.5-flash'],
    },
  },
})
```

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| `model` | `'provider/model'` string | With a plain string the AI SDK uses Vercel AI Gateway by default (built into the `ai` package) |
| `providerOptions.gateway.models` | `string[]` | Backup models tried in order when the primary model fails |
| `AI_GATEWAY_API_KEY` | server env var | Authenticates to AI Gateway on other hosts or unlinked local projects |
| `VERCEL_OIDC_TOKEN` | env var | Deployment OIDC token used on Vercel when `AI_GATEWAY_API_KEY` is unset; locally obtained with `vercel link` and `vercel env pull .env.local` (expires after 12 hours) |

## Notes

- Do not deploy an unauthenticated public endpoint in front of a billable model. Add authentication and rate limiting before exposing the Route Handler to users. The example above has neither.
- AI SDK 7 requires Node.js 22 or later.
- Model requests through AI Gateway are billable and require available credits or a billing method on the Vercel account.
- If `AI_GATEWAY_API_KEY` is present locally, the AI SDK uses it instead of OIDC.
- The AI SDK also supports first-party, OpenAI-compatible, and community providers for a direct connection.
- Source: https://nextjs.org/docs/app/guides/ai-models (v16.5.3). The AI SDK (`ai`) is a separate package: `createTextStreamResponse`, `toTextStream`, and `result.stream` were checked against the `ai@7.1.18` type definitions, and both model IDs against `@ai-sdk/gateway@4.0.179`.

## Related

- [route.js](../api-reference/file-conventions/route.md)
- [Streaming](./streaming.md)
- [Authentication](./authentication.md)
- [Backend for Frontend](./backend-for-frontend.md)
