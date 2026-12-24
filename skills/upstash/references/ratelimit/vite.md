# Rate Limiting a Vite App

A Vite app has no server of its own, so its API routes live in an Express / Hono server, a Cloudflare Worker, or a serverless function. Those routes are public: limit them with `@upstash/ratelimit` (the example allows 5 requests per minute per IP on an AI chat endpoint).

## Signature / Usage

Credentials without the `VITE_` prefix (`.env`, or `.dev.vars` for a Worker):

```shell .env
UPSTASH_REDIS_REST_URL="YOUR_REST_URL"
UPSTASH_REDIS_REST_TOKEN="YOUR_REST_TOKEN"
```

### Express

```shell Express
npm install @upstash/ratelimit @upstash/redis express
npm install -D tsx @types/express concurrently
```

```ts server/index.ts
import express from "express";
import { Ratelimit } from "@upstash/ratelimit";
import { Redis } from "@upstash/redis";

const app = express();
app.use(express.json());

const ratelimit = new Ratelimit({
  redis: Redis.fromEnv(),
  limiter: Ratelimit.slidingWindow(5, "60 s"),
  prefix: "ratelimit:chat",
});

app.post("/api/chat", async (req, res) => {
  const { success, limit, remaining, reset } = await ratelimit.limit(
    req.ip ?? "anonymous",
  );

  res.set({
    "X-RateLimit-Limit": String(limit),
    "X-RateLimit-Remaining": String(remaining),
    "X-RateLimit-Reset": String(reset),
  });

  if (!success) {
    res.set("Retry-After", String(Math.ceil((reset - Date.now()) / 1000)));
    return res.status(429).json({ error: "Too many requests" });
  }

  // Call your LLM or do the expensive work here
  res.json({ reply: `You said: ${req.body.message}` });
});

app.listen(3001, () => {
  console.log("API listening on http://localhost:3001");
});
```

### Hono

```shell Hono
npm install @upstash/ratelimit @upstash/redis hono @hono/node-server
npm install -D tsx concurrently
```

Adapted (not in the official docs): `bodyLimit` is added, so that a request body over 100 KB gets `413`.

```ts server/index.ts
import { serve } from "@hono/node-server";
import { getConnInfo } from "@hono/node-server/conninfo";
import { Hono } from "hono";
import { bodyLimit } from "hono/body-limit";
import { Ratelimit } from "@upstash/ratelimit";
import { Redis } from "@upstash/redis";

const app = new Hono();

const ratelimit = new Ratelimit({
  redis: Redis.fromEnv(),
  limiter: Ratelimit.slidingWindow(5, "60 s"),
  prefix: "ratelimit:chat",
});

const limitBody = bodyLimit({
  maxSize: 100 * 1024, // 100 KB
  onError: (c) => c.json({ error: "Request body too large" }, 413),
});

app.post("/api/chat", limitBody, async (c) => {
  const ip = getConnInfo(c).remote.address ?? "anonymous";
  const { success, limit, remaining, reset } = await ratelimit.limit(ip);

  c.header("X-RateLimit-Limit", String(limit));
  c.header("X-RateLimit-Remaining", String(remaining));
  c.header("X-RateLimit-Reset", String(reset));

  if (!success) {
    c.header("Retry-After", String(Math.ceil((reset - Date.now()) / 1000)));
    return c.json({ error: "Too many requests" }, 429);
  }

  const { message } = await c.req.json<{ message: string }>();
  // Call your LLM or do the expensive work here
  return c.json({ reply: `You said: ${message}` });
});

serve({ fetch: app.fetch, port: 3001 }, (info) => {
  console.log(`API listening on http://localhost:${info.port}`);
});
```

For Express and Hono, add the `dev` script from the [Vite quickstart](../redis/quickstart-vite.md) so `npm run dev` starts Vite and `server/index.ts` together; `--env-file=.env` loads the credentials:

Snippet taken from https://upstash.com/docs/redis/quickstarts/vite

```json package.json
{
  "scripts": {
    "dev": "concurrently \"vite\" \"tsx watch --env-file=.env server/index.ts\""
  }
}
```

### Cloudflare Worker

Set up the Cloudflare Vite plugin and `cloudflare.config.ts` as in the [Vite quickstart](../redis/quickstart-vite.md); `npm run dev` then runs both.

```shell Cloudflare Worker
npm install @upstash/ratelimit @upstash/redis
npm install -D @cloudflare/vite-plugin cf
```

Adapted (not in the official docs): `readBody` is added, so that reading stops and the request gets `413` when the body goes over 100 KB. It counts the bytes it reads, so requests without a `Content-Length` header also work.

```ts worker/index.ts
import { Ratelimit } from "@upstash/ratelimit";
import { Redis } from "@upstash/redis/cloudflare";

interface Env {
  UPSTASH_REDIS_REST_URL: string;
  UPSTASH_REDIS_REST_TOKEN: string;
}

// Returns null when the body is larger than maxBytes
async function readBody(request: Request, maxBytes: number) {
  const decoder = new TextDecoder();
  let size = 0;
  let text = "";
  for await (const chunk of request.body ?? []) {
    size += chunk.byteLength;
    if (size > maxBytes) return null;
    text += decoder.decode(chunk, { stream: true });
  }
  return text + decoder.decode();
}

export default {
  async fetch(request, env, ctx) {
    const url = new URL(request.url);

    if (url.pathname === "/api/chat" && request.method === "POST") {
      const ratelimit = new Ratelimit({
        redis: Redis.fromEnv(env),
        limiter: Ratelimit.slidingWindow(5, "60 s"),
        prefix: "ratelimit:chat",
      });

      const ip = request.headers.get("cf-connecting-ip") ?? "anonymous";
      const { success, limit, remaining, reset, pending } =
        await ratelimit.limit(ip);
      ctx.waitUntil(pending);

      const headers = new Headers({
        "X-RateLimit-Limit": String(limit),
        "X-RateLimit-Remaining": String(remaining),
        "X-RateLimit-Reset": String(reset),
      });

      if (!success) {
        headers.set(
          "Retry-After",
          String(Math.ceil((reset - Date.now()) / 1000)),
        );
        return Response.json(
          { error: "Too many requests" },
          { status: 429, headers },
        );
      }

      const body = await readBody(request, 100 * 1024);
      if (body === null) {
        return Response.json(
          { error: "Request body too large" },
          { status: 413, headers },
        );
      }

      const { message } = JSON.parse(body) as { message: string };
      // Call your LLM or do the expensive work here
      return Response.json({ reply: `You said: ${message}` }, { headers });
    }

    return new Response(null, { status: 404 });
  },
} satisfies ExportedHandler<Env>;
```

### Handle `429` in React

```tsx src/Chat.tsx
import { useState } from "react";

export default function Chat() {
  const [reply, setReply] = useState("");
  const [error, setError] = useState("");

  async function send(message: string) {
    setError("");
    const res = await fetch("/api/chat", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ message }),
    });

    if (res.status === 429) {
      const seconds = res.headers.get("Retry-After");
      setError(`Too many messages. Try again in about ${seconds} seconds.`);
      return;
    }

    const data = await res.json();
    setReply(data.reply);
  }

  return (
    <div>
      <button onClick={() => send("Hello")}>Send</button>
      {error && <p>{error}</p>}
      {reply && <p>{reply}</p>}
    </div>
  );
}
```

### Token-weighted limit for LLM calls

```ts
import { Ratelimit } from "@upstash/ratelimit";
import { Redis } from "@upstash/redis";

const tokenLimit = new Ratelimit({
  redis: Redis.fromEnv(),
  // Adds 2,000 tokens every 6 minutes (20,000 per hour) and holds up to
  // 20,000, so a quiet visitor can spend a burst of up to 20,000 at once
  limiter: Ratelimit.tokenBucket(2_000, "6 m", 20_000),
  prefix: "ratelimit:tokens",
});

const promptTokens = 1200; // count the prompt's tokens before calling the LLM
const { success } = await tokenLimit.limit("user_123", { rate: promptTokens });
```

## Options / Props

| Identifier | Use |
| --- | --- |
| IP address | Visitors who are not signed in; many people can share one IP, so keep limits generous |
| User ID | After sign-in, read from the session or auth token on the server, never from the request body |
| API key | Public APIs, one quota per customer |

## Notes

- Rate limiting only works on the server; a browser-side limit is easy to skip and the Redis token can't be in the browser
- **Express `trust proxy`**: `req.ip` is whoever opened the connection. Behind a load balancer or reverse proxy you control, set `app.set("trust proxy", 1)` (the number of proxies) to read `X-Forwarded-For`. Leave it unset when Node is exposed directly: otherwise any client can send its own `X-Forwarded-For` and skip the limit
- **Hono**: `getConnInfo` also returns the connecting address. Behind a proxy, read the header your platform sets, and only trust it when a proxy you control sets it (same spoofing risk)
- `Retry-After` is derived from `reset`; with a sliding window treat it as an estimate
- In a Worker, `ctx.waitUntil(pending)` lets background work such as analytics finish after the response
- Adapted examples: the official Hono and Cloudflare Worker examples read the JSON body with no size limit. The Hono example uses the Body Limit Middleware (https://hono.dev/docs/middleware/builtin/body-limit, fetched 2026-12-24) and the Worker example counts the bytes while it reads the body. In the Express example, `express.json()` already limits the body to 100 KB by default (https://expressjs.com/en/5x/api/express/, fetched 2026-12-24)
- Give each limiter its own `prefix` so counters don't mix
- Express / Hono need the Vite `server.proxy` for `/api` in development (see the Redis Vite quickstart page)
- Source: https://upstash.com/docs/redis/sdks/ratelimit-ts/vite (fetched 2026-12-24 from upstash/docs `1edb649b`)

## Related

- [Algorithms](./algorithms.md)
- [Features](./features.md)
- [Methods](./methods.md)
- [Redis Quickstart: Vite](../redis/quickstart-vite.md)
