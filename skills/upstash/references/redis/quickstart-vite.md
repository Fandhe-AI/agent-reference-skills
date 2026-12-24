# Quickstart: Vite (React / Vue / Svelte)

Vite bundles everything under `src/` for the browser, so Redis calls belong in server code next to the app: an Express or Hono server, a Cloudflare Worker, or a Vercel / Netlify function. Each option below serves the same `/api/views` counter.

## Signature / Usage

Credentials go in `.env` at the project root, **without** the `VITE_` prefix (add `.env` to `.gitignore`):

```shell .env
UPSTASH_REDIS_REST_URL="YOUR_REST_URL"
UPSTASH_REDIS_REST_TOKEN="YOUR_REST_TOKEN"
```

### Express / Hono server with the Vite proxy

```shell Express
npm install @upstash/redis express
npm install -D tsx @types/express concurrently
```

```shell Hono
npm install @upstash/redis hono @hono/node-server
npm install -D tsx concurrently
```

Create the server in `server/index.ts`. `Redis.fromEnv()` reads the two variables from `process.env`:

```ts Express
import express from "express";
import { Redis } from "@upstash/redis";

const app = express();
const redis = Redis.fromEnv();

app.get("/api/views", async (_req, res) => {
  const views = await redis.incr("views");
  res.json({ views });
});

app.listen(3001, () => {
  console.log("API listening on http://localhost:3001");
});
```

```ts Hono
import { serve } from "@hono/node-server";
import { Hono } from "hono";
import { Redis } from "@upstash/redis";

const app = new Hono();
const redis = Redis.fromEnv();

app.get("/api/views", async (c) => {
  const views = await redis.incr("views");
  return c.json({ views });
});

serve({ fetch: app.fetch, port: 3001 }, (info) => {
  console.log(`API listening on http://localhost:${info.port}`);
});
```

```ts vite.config.ts
import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";

export default defineConfig({
  plugins: [react()],
  server: {
    proxy: {
      "/api": "http://localhost:3001",
    },
  },
});
```

```tsx src/App.tsx
import { useEffect, useState } from "react";

export default function App() {
  const [views, setViews] = useState<number | null>(null);

  useEffect(() => {
    fetch("/api/views")
      .then((res) => res.json())
      .then((data) => setViews(data.views));
  }, []);

  return <h1>{views === null ? "Loading..." : `${views} views`}</h1>;
}
```

```json package.json
{
  "scripts": {
    "dev": "concurrently \"vite\" \"tsx watch --env-file=.env server/index.ts\""
  }
}
```

### Cloudflare Vite plugin

```shell
npm install @upstash/redis
npm install -D @cloudflare/vite-plugin cf
```

```ts vite.config.ts
import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";
import { cloudflare } from "@cloudflare/vite-plugin";

export default defineConfig({
  plugins: [react(), cloudflare()],
});
```

```ts cloudflare.config.ts
import { bindings, defineConfig } from "cf/config";

export default defineConfig({
  worker: {
    name: "vite-upstash",
    compatibilityDate: "2026-12-01",
    entrypoint: "./worker/index.ts",
    assets: {
      notFoundHandling: "single-page-application",
      runWorkerFirst: ["/api/*"],
    },
    env: {
      UPSTASH_REDIS_REST_URL: bindings.secret(),
      UPSTASH_REDIS_REST_TOKEN: bindings.secret(),
    },
  },
});
```

```ts worker/index.ts
import { Redis } from "@upstash/redis/cloudflare";

interface Env {
  UPSTASH_REDIS_REST_URL: string;
  UPSTASH_REDIS_REST_TOKEN: string;
}

export default {
  async fetch(request, env) {
    const url = new URL(request.url);

    if (url.pathname === "/api/views") {
      const redis = Redis.fromEnv(env);
      const views = await redis.incr("views");
      return Response.json({ views });
    }

    return new Response(null, { status: 404 });
  },
} satisfies ExportedHandler<Env>;
```

Local secrets go in `.dev.vars`; deploy uploads them from a git-ignored file:

```shell .dev.vars
UPSTASH_REDIS_REST_URL="YOUR_REST_URL"
UPSTASH_REDIS_REST_TOKEN="YOUR_REST_TOKEN"
```

```shell
npx cf deploy --secrets-file .prod.vars
```

### Vercel or Netlify functions

```ts api/views.ts
import { Redis } from "@upstash/redis";

const redis = Redis.fromEnv();

export default {
  async fetch() {
    const views = await redis.incr("views");
    return Response.json({ views });
  },
};
```

```ts netlify/functions/views.mts
import type { Config } from "@netlify/functions";
import { Redis } from "@upstash/redis";

const redis = Redis.fromEnv();

export default async () => {
  const views = await redis.incr("views");
  return Response.json({ views });
};

export const config: Config = { path: "/api/views" };
```

## Options / Props

| Where the Redis code runs | Good fit when |
| --- | --- |
| Express or Hono server | A Node.js server runs next to Vite, or you deploy to a container or VPS |
| Cloudflare Worker | The SPA and the API are deployed to Cloudflare Workers |
| Vercel or Netlify functions | The static Vite build is hosted on Vercel or Netlify |

## Notes

- Never call Redis from the browser: every `VITE_` variable read through `import.meta.env` is written into the bundle as plain text, and anyone with the REST token can read and write the whole database
- In production the Vite proxy is gone: serve `dist/` from the same server, or deploy the API separately and set the two variables there
- Cloudflare: the example's `runWorkerFirst: ["/api/*"]` is needed, otherwise a browser navigating to `/api/views` gets the SPA. Plugin version 1 reads `wrangler.jsonc` instead (`npx cf migrate` converts it). Add `.dev.vars`, `.prod.vars` and `.cloudflare/` to `.gitignore`
- Cloudflare worker types: `npx cf workers types` writes `.cloudflare/types/index.d.ts`; include it from a `worker/tsconfig.json`
- Vercel: `Redis.fromEnv()` also reads the `KV_REST_API_URL` / `KV_REST_API_TOKEN` set by the Marketplace integration. Netlify: set the variables in project configuration, not in `netlify.toml`, and install the types used by the example with `npm install -D @netlify/functions`
- REST (`@upstash/redis`) suits Workers and serverless functions; on a long-running Node.js server a TCP client such as `ioredis` also works and has lower per-command latency
- These endpoints are public and unauthenticated; rate limit them (see the ratelimit `vite.md` page in this skill)
- Source: https://upstash.com/docs/redis/quickstarts/vite (fetched 2026-12-24 from upstash/docs `1edb649b`)

## Related

- [TypeScript SDK Overview](./ts-sdk-overview.md)
- [Deployment](./deployment.md)
- [Connect a TCP Client](./connect-client.md)
