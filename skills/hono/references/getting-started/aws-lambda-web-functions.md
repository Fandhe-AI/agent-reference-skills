# AWS Lambda Web Functions

A form of AWS Lambda that runs a standard HTTP server instead of an event handler. Use Hono with the Node.js adapter (`@hono/node-server`); no `@hono/aws-lambda` or other event-to-HTTP adapter is needed.

## Signature / Usage

```ts
import { serve } from '@hono/node-server'
import { Hono } from 'hono'

const app = new Hono()

app.get('/', (c) => c.text('Hello Hono!'))

const [hostname, port] = (
  process.env.AWS_LAMBDA_HTTP_ENDPOINT || 'localhost:3000'
).split(':')

serve({ fetch: app.fetch, hostname, port: Number(port) })
```

## Options / Props

| Name | Description |
|------|-------------|
| `AWS_LAMBDA_HTTP_ENDPOINT` | Environment variable in `host:port` format; the server must listen on this host and port |

## Notes

- Web Functions support streaming responses, so the [Streaming Helper](../helpers/streaming.md) works as on Node.js. A request stays open until the app ends the response or the client disconnects, up to the timeout limit.
- AWS renamed the original Lambda functions to "Event Functions"; for those see [aws-lambda.md](./aws-lambda.md).
- AWS docs: https://docs.aws.amazon.com/lambda/latest/dg/web-functions-create.html
- Source: https://hono.dev/docs/getting-started/aws-lambda-web-functions (honojs/website@7b9e9a7, retrieved 2026-12-23)

## Related

- [Node.js](./nodejs.md)
- [AWS Lambda Event Functions](./aws-lambda.md)
