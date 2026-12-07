---
source: https://docs.grok.com/developers/sdk/typescript/configuration
---

# Errors and debugging

All SDK errors extend `APIError`; status-specific subclasses are exported for common failures.

## Signature / Usage

```typescript
import { APIError, AuthenticationError, RateLimitError } from '@grok/sdk';

try {
  await client.responses.create({
    model: 'grok-4.7',
    input: 'Hello',
  });
} catch (error) {
  if (error instanceof AuthenticationError) {
    console.error('Check XAI_API_KEY or GROK_API_KEY');
  } else if (error instanceof RateLimitError) {
    console.error('Rate limited. Retry later.');
  } else if (APIError.is(error)) {
    console.error(error.status, error.code, error.param, error.requestId, error.message);
  } else {
    throw error;
  }
}
```

```bash
XAI_DEBUG=1 node app.js
```

## Notes

- Exported error classes: `APIError`, `APIConnectionError`, `APIProtocolError`, `APIStatusError`, `AbortError`, `AuthenticationError` (401), `PermissionDeniedError` (403), `NotFoundError` (404), `RateLimitError` (429), `OverloadedError` (529), and `TimeoutError`.
- `XAI_DEBUG=1` prints each request's method, URL, and headers as a cURL command. Authentication headers and common credential fields are redacted, and request bodies are always omitted.
- Structured API errors expose `error.type`, `error.code`, and `error.param` when returned by the server. The SpaceXSI request ID is available at `response.http.requestId` and `error.requestId`.
- Every request sends an SDK-generated UUID in the `x-client-request-id` header. It stays constant across retries and is exposed at `response.http.clientRequestId` and `error.clientRequestId`. To supply your own correlation ID, set `x-client-request-id` in request `headers`.
- See https://docs.grok.com/developers/debugging for API troubleshooting tips.
- Source: https://docs.grok.com/developers/sdk/typescript/configuration (retrieved 2026-12-07)

## Related

- [Client configuration](./client-configuration.md)
- [Retries, timeouts, pagination](https://docs.grok.com/developers/sdk/typescript/configuration)
