---
source: https://docs.grok.com/developers/sdk/typescript/configuration
---

# Retries, timeouts, cancellation, pagination

Default timeouts and retry limits are set on the client and can be overridden per request. Paginated list methods auto-fetch subsequent pages.

## Signature / Usage

```typescript
for await (const file of client.files.list()) {
  console.log(file.id);
}
```

```typescript
import { AbortError } from '@grok/sdk';

const controller = new AbortController();

const pending = client.responses.create(
  {
    model: 'grok-4.7',
    input: 'Write a detailed report.',
  },
  {
    signal: controller.signal,
    timeout: 120_000,
    maxRetries: 0,
  },
);

controller.abort();

try {
  await pending;
} catch (error) {
  if (!(error instanceof AbortError)) throw error;
}
```

## Notes

### Pagination

- Auto-pagination is supported on `files.list()`, `batches.list()`, `batches.results()`, `batches.requests.list()`, `voice.custom.list()`, and `responses.inputItems.list()`. Awaiting any of these calls directly returns a single page instead.

### Timeouts and retries

- `timeout` bounds a single attempt from request start to response body completion, and `idleTimeout` bounds the gap between consecutive chunks of a response body. Both are in milliseconds and capped at 24 hours (`0`, `Infinity`, or higher values resolve to 24 hours).
- Requests that create or change something, such as `responses.create`, `images.generate`, and `images.edit`, retry only explicit HTTP 429 responses by default. Read-only requests also retry transient HTTP failures. Backoff honors `Retry-After` headers and otherwise uses jittered exponential backoff starting at 1 second for 429 responses.
- Set `retryBeforeOutput: true` on the client or a single request to also retry streamed `responses.create()` calls (including calls that omit `stream`) if they fail before any model output arrives. All attempts share `maxRetries` (at most `maxRetries + 1` requests total), events from the failed attempt never reach your listeners or loop, and every retry preserves the same `x-client-request-id`. Input tokens from the failed attempt may still be billed, so it is disabled by default. Errors after output starts and 5xx responses on `stream: false` requests are never retried.
- When `stream` is omitted, `responses.create()` streams under the hood and resolves to the completed `ModelResponse`. Long reasoning requests avoid Node's built-in 5-minute header timeout regardless of `timeout`. Only an `idleTimeout` passed on that request applies; the client's `idleTimeout` does not. Pass `stream: false` to send a plain JSON request instead.
- Source: https://docs.grok.com/developers/sdk/typescript/configuration (retrieved 2026-12-07)

## Related

- [Client configuration](./client-configuration.md)
- [Streaming](./streaming.md)
