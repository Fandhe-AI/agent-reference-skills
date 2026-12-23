# AWS Lambda Event Functions

Deploy Hono to AWS Lambda Event Functions (Node.js 18+). Use the `@hono/aws-lambda` adapter and CDK for infrastructure.

## Signature / Usage

```ts
// lambda/index.ts
import { Hono } from 'hono'
import { handle } from '@hono/aws-lambda'

const app = new Hono()
app.get('/', (c) => c.text('Hello Hono!'))

export const handler = handle(app)
```

**Streaming responses:**

```ts
import { streamHandle } from '@hono/aws-lambda'
export const handler = streamHandle(app)
```

## Notes

- Install with `npm i hono @hono/aws-lambda`; the `hono/aws-lambda` path was deprecated in v4.13.10 and is removed in v5
- The `LambdaEvent` / `LambdaContext` / `ApiGatewayRequestContext` types are also imported from `@hono/aws-lambda`
- `handle(app)` wraps the Hono app as a Lambda handler (request/response mode)
- `streamHandle(app)` enables response streaming; requires `invokeMode: lambda.InvokeMode.RESPONSE_STREAM` in CDK
- For binary responses, set the `Content-Type` header; Hono base64-encodes the body automatically
- Access `LambdaEvent` and `LambdaContext` via typed `c.env` bindings
- Recommended runtime: `NODEJS_22_X`; minimum supported: Node.js 18
- Security (GHSA-fchq-xxfc-3c5m): when the event had no `requestContext.domainName` (for example behind an Application Load Balancer), the `Host` header was put into the request URL unchecked, so a value such as `x/admin#` changed the routed path and could get around path rules in front of the application. API Gateway is not affected; the adapter now answers `400` for an invalid host. Affected: `@hono/aws-lambda` and `@hono/lambda-edge` <= 1.0.2 (fixed in 1.0.3), and `hono` < 4.13.26 (fixed in 4.13.26). Source: https://github.com/honojs/hono/security/advisories/GHSA-fchq-xxfc-3c5m
- AWS now has two function types. Event Functions (the original Lambda functions, renamed) use this `@hono/aws-lambda` adapter; [Web Functions](./aws-lambda-web-functions.md) run a standard HTTP server. AWS recommends Web Functions for workloads that receive and respond to HTTP traffic directly; there is no need to migrate Event Functions.
- Source: https://hono.dev/docs/getting-started/aws-lambda (honojs/website@7b9e9a7, retrieved 2026-12-23)

## Related

- [Basic](./basic.md)
- [Lambda@Edge](./lambda-edge.md)
- [AWS Lambda Web Functions](./aws-lambda-web-functions.md)
