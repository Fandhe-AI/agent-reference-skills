---
source: https://docs.expo.dev/router/web/server-runtime/
---

# Server runtime

Runtime API of `expo-server` for Expo Router server code (API routes, server middleware, data loaders), and adapters that run an exported server on third-party hosting services. Requires a deployed server for production use.

## Signature / Usage

```sh
npx expo install expo-server
```

Abort a request by throwing a `StatusError`:

```ts
import { StatusError } from 'expo-server';

export async function GET(request: Request, { post }: Record<string, string>) {
  if (!post) {
    throw new StatusError(404, 'No post found');
  }
  // ...
}
```

Throwing a `Response` replaces the resolved response directly, without the `StatusError` wrapper:

```ts
import { StatusError } from 'expo-server';

export async function GET(request: Request, { post }: Record<string, string>) {
  if (!post) {
    throw Response.redirect('https://expo.dev', 302);
  }
  // ...
}
```

### Request metadata

```ts
import { origin } from 'expo-server';

export async function GET(request: Request) {
  const target = new URL('/help', origin() ?? request.url);
  return Response.redirect('https://expo.dev', 302);
}
```

```ts
import { environment } from 'expo-server';

export async function GET(request: Request) {
  const env = environment();
  if (env === 'staging') {
    return Response.json({ isStaging: true });
  } else if (!env) {
    return Response.json({ isProduction: true });
  } else {
    return Response.json({ env });
  }
}
```

### Task scheduling

`runTask` runs concurrently with the handler:

```ts
import { runTask } from 'expo-server';

export async function GET(request: Request) {
  // This will NOT delay the response:
  runTask(async () => {
    await pingAnalytics(...);
  });

  const data = await fetchExampleData(...);
  return Response.json({ data });
}
```

`deferTask` runs after the handler resolves:

```ts
import { deferTask } from 'expo-server';

export async function GET(request: Request) {
  // This will run after this entire function resolves:
  deferTask(async () => {
    await pingAnalytics(...);
  });

  const data = await fetchExampleData(...);
  return Response.json({ data });
}
```

### Response headers

```ts
import { setResponseHeaders } from 'expo-server';

export default function middleware(request: Request) {
  // Rate limiters typically add a `Retry-After` header
  setResponseHeaders({ 'Retry-After': '3600' });
}
```

```ts
import { setResponseHeaders } from 'expo-server';

export default function middleware(request: Request) {
  // Append cookie to future response
  setResponseHeaders(headers => {
    headers.append('Set-Cookie', 'token=123; Secure');
  });
}
```

### Hosting on third-party services

Each provider needs a custom adapter; these providers have unofficial or experimental support from the Expo team. Install `expo-server` first, then export with `npx expo export -p web` (**dist** is the default export directory and files in **public** are copied into it; Metro is not included in the server). Every adapter exports `createRequestHandler({ build })`, where `build` is **dist/server**.

> **Warning**: `netlify deploy` and `vercel deploy` publish your app. Verify with a throwaway project first.

#### Bun

Export with `bunx expo export -p web` and start the entry file with `bun run server.ts`.

Adapted (not in the official docs): the official example passes an undefined `websocket` property to `Bun.serve`, which is removed here, and the static file is passed to `Response` directly.

```ts
import { createRequestHandler } from 'expo-server/adapter/bun';

const CLIENT_BUILD_DIR = `${process.cwd()}/dist/client`;
const SERVER_BUILD_DIR = `${process.cwd()}/dist/server`;
const handleRequest = createRequestHandler({ build: SERVER_BUILD_DIR });

const port = process.env.PORT || 3000;

Bun.serve({
  port: process.env.PORT || 3000,
  async fetch(req) {
    const url = new URL(req.url);
    console.log('Request URL:', url.pathname);

    const staticPath = url.pathname === '/' ? '/index.html' : url.pathname;
    const file = Bun.file(CLIENT_BUILD_DIR + staticPath);

    if (await file.exists()) return new Response(file);

    return handleRequest(req);
  },
});

console.log(`Bun server running at http://localhost:${port}`);
```

#### Express

Install `express`, `compression`, and `morgan` (`npm install --save-dev express compression morgan`), export, then start with `node server.ts`.

```ts
#!/usr/bin/env node

const path = require('path');
const { createRequestHandler } = require('expo-server/adapter/express');

const express = require('express');
const compression = require('compression');
const morgan = require('morgan');

const CLIENT_BUILD_DIR = path.join(process.cwd(), 'dist/client');
const SERVER_BUILD_DIR = path.join(process.cwd(), 'dist/server');

const app = express();

app.use(compression());

// http://expressjs.com/en/advanced/best-practice-security.html#at-a-minimum-disable-x-powered-by-header
app.disable('x-powered-by');

process.env.NODE_ENV = 'production';

app.use(
  express.static(CLIENT_BUILD_DIR, {
    maxAge: '1h',
    extensions: ['html'],
  })
);

app.use(morgan('tiny'));

app.all(
  '/{*all}',
  createRequestHandler({
    build: SERVER_BUILD_DIR,
  })
);
const port = process.env.PORT || 3000;

app.listen(port, () => {
  console.log(`Express server listening on port ${port}`);
});
```

#### Netlify

The adapters for Netlify and Vercel are subject to breaking changes and have no continuous tests. The exact location of the entry file matters. Create it at **netlify/functions/server.ts**:

```ts
import path from 'node:path';
import { createRequestHandler } from 'expo-server/adapter/netlify';

export default createRequestHandler({
  build: path.join(__dirname, '../../dist/server'),
});
```

Create **netlify.toml** at the root of the project:

Adapted (not in the official docs): the redirect `status` is changed from `404` to `200`.

```toml
[build]
  command = "expo export -p web"
  functions = "netlify/functions"
  publish = "dist/client"

[[redirects]]
  from = "/*"
  to = "/.netlify/functions/server"
  status = 200

[functions]
  # Include everything to ensure dynamic routes can be used.
  included_files = ["dist/server/**/*"]

[[headers]]
  for = "/dist/server/_expo/functions/*"
  [headers.values]
    # Set to 60 seconds as an example.
    "Cache-Control" = "public, max-age=60, s-maxage=60"
```

Deploy with the Netlify CLI (`netlify deploy`; `netlify deploy --prod` publishes to the production URL). Add environment variables and **.env** values to Netlify in the site settings (**Build & deploy**).

#### Vercel

Create the server entry file at **api/index.ts**:

```ts
const { createRequestHandler } = require('expo-server/adapter/vercel');

module.exports = createRequestHandler({
  build: require('path').join(__dirname, '../dist/server'),
});
```

Create **vercel.json** at the root of the project (v3 form; it serves public assets from **dist/client** automatically):

```json
{
  "buildCommand": "expo export -p web",
  "outputDirectory": "dist/client",
  "functions": {
    "api/index.ts": {
      "includeFiles": "dist/server/**"
    }
  },
  "rewrites": [
    {
      "source": "/(.*)",
      "destination": "/api/index"
    }
  ]
}
```

Run `vercel build`, then `vercel deploy --prebuilt`. The legacy v2 form uses `builds` and `routes` with `@vercel/static-build`, and needs a `vercel-build` script (`expo export -p web`) in **package.json**; see the official page.

## Options / Props

### Runtime API (`expo-server`, SDK 54 and later)

| Function | Description |
| --- | --- |
| `StatusError(status, message)` | Throw to abort and return an error `Response` with a JSON body `{ error }`. The message can also be passed as JSON or an `Error` object. |
| `origin()` | Origin URL of the current request (the URL the user used, which may differ from an internal deployment URL behind a proxy). |
| `environment()` | Environment name (`null` for production). |
| `runTask(fn)` | Run a task concurrently without delaying the response; the runtime is aware of it and does not quit early (like `waitUntil()`). |
| `deferTask(fn)` | Run a task after the response has been resolved. |
| `setResponseHeaders(...)` | Set headers on the future `Response`, for example from middleware. |

## Notes

- These helpers return values scoped to the current `Request` and can only be called in server-side code during ongoing requests. Signatures and types are in [Server (expo-server)](./server.md).
- The `origin()` example is kept as published: it builds `target` only to show how to resolve a URL against the request origin, and redirects to a fixed URL. The official file is **src/app/help+api.ts**, which serves `/help` itself, so redirecting to `target` there would loop. In another route, pass `target` to `Response.redirect()`.
- The Bun example is adapted from the official one: the undefined `websocket` property passed to `Bun.serve` is removed. The official example also returns `await file.arrayBuffer()`, which has no MIME type, so the response has no `Content-Type` and browsers can reject stylesheets and module scripts. Bun sets `Content-Type` from the file extension when a `Bun.file()` is passed to `Response`.
- Source: https://bun.sh/docs/guides/http/stream-file (`Content-Type` of a `Bun.file()` response, retrieved 2026-12-23)
- The Netlify example is adapted: the official one sets `status = 404` on the rule that sends every request to the server function. Netlify documents `200` as the code that makes a rule a rewrite, and `404` as the code for presenting a custom 404 page on paths that do not exist.
- Source: https://docs.netlify.com/manage/routing/redirects/redirect-options/ and https://docs.netlify.com/manage/routing/redirects/rewrites-proxies/ (redirect status codes, retrieved 2026-12-23)
- `expo-server` does not load environment variables from **.env** files. If your hosting provider does not load them, load them in your server code.
- Third-party adapters are subject to breaking changes. Older SDKs use `@expo/server`.
- Distinct from other frameworks and hosts: `expo-server` runs Expo Router server exports only. It is not the Next.js, hono or fastify server API, and the Netlify and Vercel steps cover only the Expo adapters (see the nextjs-app, hono, fastify and vercel skills).
- Source: https://docs.expo.dev/router/web/server-runtime/ (docs/pages/router/web/server-runtime.mdx at main commit 6c77f16 (retrieved 2026-12-23)). The page was split out of the API Routes guide.

## Related

- [API Routes](./api-routes.md)
- [Server (expo-server)](./server.md)
- [Server middleware](./middleware.md)
- [Data loaders](./data-loaders.md)
