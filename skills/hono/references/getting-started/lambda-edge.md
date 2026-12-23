# Lambda@Edge

Deploy Hono to AWS Lambda@Edge (Node.js 18+). Functions run at CloudFront edge locations.

## Signature / Usage

```ts
// lambda/index_edge.ts
import { Hono } from 'hono'
import { handle } from '@hono/lambda-edge'

const app = new Hono()
app.get('/', (c) => c.text('Hello Hono on Lambda@Edge!'))

export const handler = handle(app)
```

**Callback pattern (post-auth request continuation):**

```ts
app.get('/', async (c, next) => {
  await next()
  c.env.callback(null, c.env.request)
})
```

## Notes

- Import `handle` (and the `Callback` / `CloudFrontRequest` types) from `@hono/lambda-edge` (not `@hono/aws-lambda`)
- Install with `npm i hono @hono/lambda-edge`; `hono/lambda-edge` was deprecated in v4.13.10 and is removed in v5
- Attach the Lambda function to a CloudFront distribution's `VIEWER_REQUEST` event
- Recommended CDK runtime: `NODEJS_20_X`
- Use CDK to manage CloudFront distributions, IAM roles, and API Gateway automatically
- The `callback` mechanism in `c.env` allows conditional request continuation after middleware
- Security (GHSA-fchq-xxfc-3c5m): when the event had no `requestContext.domainName` (for example behind an Application Load Balancer), the `Host` header was put into the request URL unchecked, so a value such as `x/admin#` changed the routed path and could get around path rules in front of the application. API Gateway is not affected; the adapter now answers `400` for an invalid host. Affected: `@hono/aws-lambda` and `@hono/lambda-edge` <= 1.0.2 (fixed in 1.0.3), and `hono` < 4.13.26 (fixed in 4.13.26). Source: https://github.com/honojs/hono/security/advisories/GHSA-fchq-xxfc-3c5m

## Related

- [Basic](./basic.md)
- [AWS Lambda Event Functions](./aws-lambda.md)
