<!-- source: https://platform.claude.com/docs/en/cli-sdks-libraries/middleware / last verified: 2026-12-23 -->

# SDK middleware

Intercept and modify requests and responses in the Anthropic SDKs.

## Signature / Usage

The Anthropic SDKs provide a middleware (or interceptor) hook that runs your code before the HTTP client sends a request and after it receives the response. Use middleware for cross-cutting concerns such as logging, custom retries, request annotation, and a fallback model for declined requests.

A middleware function receives the outgoing request and the next handler. Call it (`call_next(request)` in Python, `next(request)` in TypeScript, `next.run(request)` in Rust) and return its response or a replacement.

```python
from typing import Any

from anthropic import Anthropic, APIRequest, APIResponse, CallNext


def logging_middleware(request: APIRequest, call_next: CallNext) -> APIResponse[Any]:
    # Before the request
    print(f"-> {request.method} {request.url}")

    # Forward the request to the next handler
    response = call_next(request)

    # After the request
    print(f"<- {response.status_code}")

    return response


# AsyncAnthropic accepts only async middleware. Declare the function with async def,
# await call_next(request), and use the AsyncCallNext and AsyncAPIResponse types.
client = Anthropic(middleware=[logging_middleware])
```

```typescript
import type { Middleware } from "@anthropic-ai/sdk";

const loggingMiddleware: Middleware = async (request, next) => {
  // Before the request
  console.log("->", request.method, request.url);

  // Forward the request to the next handler
  const response = await next(request);

  // After the request
  console.log("<-", response.status);

  return response;
};

const client = new Anthropic({ middleware: [loggingMiddleware] });
```

```rust
use anthropic::{ClientBuilder, middleware};

#[tokio::main]
async fn main() -> anthropic::Result<()> {
    let logging = middleware::from_fn(async |request, next| {
        // Before the request
        println!("-> {} {}", request.method(), request.uri());

        // Forward the request to the next handler
        let response = next.run(request).await?;

        // After the request
        println!("<- {}", response.status());

        Ok(response)
    });

    let client = ClientBuilder::from_env().middleware(logging).build()?;
    Ok(())
}
```

Adding middleware for one request, without changing the client:

```python
client = Anthropic(middleware=[logging_middleware])

# with_middleware() returns a copy of the client. To add more than one middleware,
# pass each as its own argument: with_middleware(first, second).
# In the copy, the client's middleware comes first, and the added middleware comes last.
# The copy shares the client's HTTP client, so don't close the copy.
message = client.with_middleware(timing_middleware).messages.create(
    model="claude-opus-5-6",
    max_tokens=1024,
    messages=[{"role": "user", "content": "Hello, Claude"}],
)
```

```typescript
const client = new Anthropic({ middleware: [loggingMiddleware] });

// For this request, the SDK adds timingMiddleware to the end of the client's
// middleware list. The SDK doesn't replace the client's middleware.
const message = await client.messages.create(
  {
    model: "claude-opus-5-6",
    max_tokens: 1024,
    messages: [{ role: "user", content: "Hello, Claude" }]
  },
  { middleware: [timingMiddleware] }
);
```

## Notes

- Middleware runs on each attempt to send a request, so each automatic retry passes through every middleware again (logging or timing middleware records once per attempt).
- Middleware runs in the order registered and each one wraps the next: the first one's "before" code runs first and its "after" code runs last.
- Per-request middleware goes after the client's middleware in every SDK except C#, where you set a whole new list of handlers on a copy of the client (`WithOptions()`); create new handler instances instead of reusing the client's.
- In the Go SDK's `bedrock`, `vertex`, and `aws` packages, middleware added to a request sees the request after it has been prepared for the platform; `bedrock` and `aws` sign with SigV4, so don't change a signed request. Register request-changing middleware on the client.
- Each SDK except Ruby also lets you replace the HTTP client (`http_client`, `fetch`, `HttpClient`, `option.WithHTTPClient()`, and so on); Ruby's client takes a `proxy` option. A custom HTTP client doesn't bypass middleware.
- The SDKs include a refusal-fallback middleware for `client.beta.messages` that resends a declined request (`stop_reason: "refusal"`) to a fallback model; it runs only if you register it. On a streaming request it can return the refusal without resending.
- Middleware is an SDK feature: raw HTTP requests and the `ant` CLI have no equivalent.
- Availability: available for the Messages API; beta for Managed Agents on the Claude API, Claude Platform on AWS, and Claude Models on Google Cloud (Anthropic managed). It doesn't see the model calls a managed agent makes inside its loop.
- Source: https://platform.claude.com/docs/en/cli-sdks-libraries/middleware (retrieved 2026-12-23).

## Related

- [CLI, SDKs, and libraries](./overview.md)
- [Python SDK](./sdk-python.md)
- [TypeScript SDK](./sdk-typescript.md)
- [Go SDK](./sdk-go.md)
- [Rust SDK](./sdk-rust.md)
