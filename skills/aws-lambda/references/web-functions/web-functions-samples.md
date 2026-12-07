---
source: https://docs.aws.amazon.com/lambda/latest/dg/web-functions-samples.html
---

# Web Function sample applications

## Signature / Usage

Every sample uses `index.js` as the entry file and listens on the host and port from `AWS_LAMBDA_HTTP_ENDPOINT`. Package the application with its production dependencies and deploy it from a versioned Amazon S3 object.

### Minimal Express application

This framework-based sample is an alternative to the zero-dependency starter created by `--hello-world`. For the starter deployment, see [Deploy and test your Web Function](https://docs.aws.amazon.com/lambda/latest/dg/web-functions-create.html#web-functions-create-cli-deploy).

Install Express:

```bash
npm init -y
npm install express
```

Create `index.js`:

```javascript
const express = require('express');
const app = express();
const [host, port] = (process.env.AWS_LAMBDA_HTTP_ENDPOINT || 'localhost:3000').split(':');

app.get('/', (request, response) => {
  response.send('Hello from Lambda Web Functions!');
});

app.listen(port, host);
```

For packaging guidance, see [Package and deploy a sample](https://docs.aws.amazon.com/lambda/latest/dg/web-functions-samples.html#web-functions-samples-deploy).

### Hono API and static files

Install the dependencies:

```bash
npm init -y
npm pkg set type=module
npm install hono @hono/node-server
```

Create `index.js`:

```javascript
import { serve } from '@hono/node-server';
import { serveStatic } from '@hono/node-server/serve-static';
import { Hono } from 'hono';
import { secureHeaders } from 'hono/secure-headers';

const app = new Hono();
app.use(secureHeaders());
app.use('/static/*', serveStatic({ root: './' }));
app.get('/api/health', (context) => context.json({ status: 'ok' }));
app.notFound((context) => context.json({ error: 'not found' }, 404));

const [host, port] = (process.env.AWS_LAMBDA_HTTP_ENDPOINT || 'localhost:3000').split(':');

serve({ fetch: app.fetch, port: Number(port), hostname: host });
```

Put static files under a `static` directory and include the directory in the deployment package.

### Server-sent events

Add the following route to an Express application:

```javascript
app.get('/events', (request, response) => {
  response.setHeader('Content-Type', 'text/event-stream');
  response.setHeader('Cache-Control', 'no-cache');
  response.flushHeaders();

  const interval = setInterval(() => {
    response.write(`data: ${JSON.stringify({ time: Date.now() })}\n\n`);
  }, 1000);

  response.on('close', () => {
    clearInterval(interval);
  });
});
```

The request remains active until the application ends the response or the client disconnects. Set the revision timeout for the maximum stream duration. WebSocket upgrades are not supported.

### Multi-Region verification route

Add a route that returns the Region in which the request executed:

```javascript
app.get('/region', (request, response) => {
  response.json({
    region: process.env.AWS_REGION,
    requestId: request.get('lambda-web-request-id')
  });
});
```

Call the route from the client locations that matter to your application. For a `MultiRegion` endpoint, the selected Region comes from latency-based routing and can change. Do not use the execution environment as a session store.

### Package and deploy a sample

Package a sample and upload it to Amazon S3 with the following commands:

```bash
npm ci --omit=dev
zip -r function.zip index.js package.json package-lock.json node_modules
aws s3 cp function.zip s3://{{amzn-s3-demo-bucket}}/samples/function.zip
```

Include other files that the selected sample uses, such as the `static` directory in the Hono sample. To create a revision that references the uploaded object, see [Deploying Web Function code from Amazon S3](https://docs.aws.amazon.com/lambda/latest/dg/web-functions-code-s3.html) and [Managing Web Function revisions](https://docs.aws.amazon.com/lambda/latest/dg/web-functions-revisions.html). For the higher-level `deploy` workflow, see [Creating a Web Function (AWS CLI)](https://docs.aws.amazon.com/lambda/latest/dg/web-functions-create.html#web-functions-create-cli). After the revision is `Active` and the endpoint serves it, send a request to the endpoint domain to confirm the sample responds. For test coverage beyond this smoke test, see [Testing Lambda Web Functions](https://docs.aws.amazon.com/lambda/latest/dg/web-functions-testing.html).

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/web-functions-samples.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/web-functions-samples.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- The samples serve HTTP from the host and port in `AWS_LAMBDA_HTTP_ENDPOINT`. Every Web Function endpoint is reachable from the internet, so add authentication, input validation, and abuse protection before exposing a sample beyond a test; see the best-practices page.
- These samples use Express and Hono, which are JavaScript frameworks that are separate from Lambda; for Cloudflare Workers, Vercel, or Cloud Run hosting of the same frameworks, see `cloudflare-workers`, `vercel`, and `gcp-run`.

## Related

- [web-functions](./README.md)
- [Creating a Lambda Web Function](./web-functions-create.md)
- [Deploying Web Function code from Amazon S3](./web-functions-code-s3.md)
- [Managing Web Function revisions](./web-functions-revisions.md)
- [Testing Lambda Web Functions](./web-functions-testing.md)
