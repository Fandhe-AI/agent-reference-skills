---
source: https://docs.grok.com/developers/sdk/typescript/configuration
---

# Client configuration

All `Grok` constructor options are optional.

## Signature / Usage

```typescript
const client = new Grok({
  timeout: 60_000,
  idleTimeout: 30_000,
  maxRetries: 2,
});
```

## Options / Props

| Option | Default | Description |
| --- | --- | --- |
| `apiKey` | `XAI_API_KEY` or `GROK_API_KEY` | API key sent in the `Authorization` header. `XAI_API_KEY` takes precedence when both are set. |
| `baseURL` | `https://api.x.ai/v1` | Base API URL. |
| `timeout` | `3600000` (1 hour) | Per-attempt timeout in milliseconds, capped at 24 hours. |
| `idleTimeout` | `60000` (60 seconds) | Maximum gap between response body chunks in milliseconds, capped at 24 hours. |
| `maxResponseBodyBytes` | `33554432` (32 MiB) | Maximum size of a buffered JSON response or individual stream event. |
| `maxRetries` | `2` | Maximum retry attempts per call. |
| `retryBeforeOutput` | `false` | Retry streamed `responses.create()` failures that happen before any output. |
| `defaultHeaders` | — | Extra HTTP headers merged into every request. |
| `fetch` | `globalThis.fetch` | Custom `fetch` implementation accepting a `Request` argument. |
| `onRequest` | — | Hook called with each `Request` before it is sent. |
| `onResponse` | — | Hook called with `response.clone()` after each response arrives. |
| `dangerouslyAllowBrowser` | `false` | Allows constructing the client in browser or Worker runtimes. |

## Notes

- Source: https://docs.grok.com/developers/sdk/typescript/configuration (retrieved 2026-12-07)

## Related

- [Retries, timeouts, pagination](https://docs.grok.com/developers/sdk/typescript/configuration)
- [Errors and debugging](./errors-and-debugging.md)
