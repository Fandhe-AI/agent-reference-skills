# Upstash

Serverless data services on the Vercel Marketplace: Redis, Vector, QStash, and Search.

## Signature / Usage

```bash
vercel install upstash
```

Or install Upstash Redis directly:

```bash
vercel integration add upstash/upstash-kv
```

Redis in a Next.js route handler:

```ts
import { Redis } from "@upstash/redis";
import { type NextRequest, NextResponse } from "next/server";

const redis = Redis.fromEnv();

export const POST = async (request: NextRequest) => {
  await redis.set("foo", "bar");
  const bar = await redis.get("foo");
  return NextResponse.json({
    body: `foo: ${bar}`,
  });
}
```

Passing the Marketplace variables explicitly:

```ts
const redis = new Redis({
  url: process.env.KV_REST_API_URL,
  token: process.env.KV_REST_API_TOKEN,
});
```

Vector:

```ts
import { Index } from "@upstash/vector";

const index = new Index({
  url: process.env.UPSTASH_VECTOR_REST_URL,
  token: process.env.UPSTASH_VECTOR_REST_TOKEN,
});

await index.upsert({
  id: "1",
  data: "Hello world!",
  metadata: { "category": "greeting" }
})
```

QStash:

```ts
import { Client } from "@upstash/qstash";

const client = new Client({
  token: process.env.QSTASH_TOKEN,
});

const res = await client.publishJSON({
  url: "https://my-api...",
  body: {
    hello: "world",
  },
});
```

## Options / Props

| Product | Description |
| --- | --- |
| Upstash Redis | Redis-compatible serverless database |
| Upstash Vector | Serverless vector database for AI and similarity search |
| Upstash QStash | Serverless messaging and scheduling (the integration dashboard also shows whether Upstash Workflow is enabled) |
| Upstash Search | Creating new Search databases is no longer supported; use Redis Search for new projects |

Environment variables set by the Marketplace integration for Redis:

| Variable | Notes |
| --- | --- |
| `KV_REST_API_URL` | Used instead of `UPSTASH_REDIS_REST_URL` |
| `KV_REST_API_TOKEN` | Used instead of `UPSTASH_REDIS_REST_TOKEN` |
| `KV_REST_API_READ_ONLY_TOKEN` | Read-only token |
| `KV_URL` | Also set |
| `REDIS_URL` | Also set |

## Notes

- On Node.js, `Redis.fromEnv()` from `@upstash/redis` reads `UPSTASH_REDIS_REST_URL` / `UPSTASH_REDIS_REST_TOKEN` and falls back to `KV_REST_API_URL` / `KV_REST_API_TOKEN`. The Cloudflare Workers entry point and `Redis.from_env()` in the Python SDK read only the `UPSTASH_REDIS_REST_*` names
- `@vercel/kv` is deprecated (npm: "Vercel KV is deprecated"). Existing Vercel KV stores were moved to Upstash Redis in December 2024; use `@upstash/redis`
- On first install you can let Vercel manage an Upstash account (payments, creation, and deletion from the Vercel dashboard) or link an existing Upstash account (Upstash Console features such as teams and audit logs)
- Redeploy the app after connecting so the variables take effect
- Redis, Vector, and QStash have free plans. Pricing: https://upstash.com/pricing/redis, https://upstash.com/pricing/vector, https://upstash.com/pricing/qstash
- Database browser in the Vercel dashboard (**CLI** and **Browser** tabs) is available for Upstash for Redis; see [Marketplace Overview](./overview.md)
- Source: https://upstash.com/docs/redis/howto/vercelintegration (fetched 2026-12-26)
- Source: https://upstash.com/docs/search/overall/getstarted (fetched 2026-12-26)
- Source: https://upstash.com/pricing/redis.md, https://upstash.com/pricing/vector.md, https://upstash.com/llms.txt (fetched 2026-12-26)
- Source: https://vercel.com/docs/redis (fetched 2026-12-26)
- Source: https://vercel.com/docs/chat-sdk/quickstart (fetched 2026-12-26; `vercel integration add upstash/upstash-kv`)
- Source: https://registry.npmjs.org/@vercel/kv (fetched 2026-12-26; deprecation message)

## Related

- [Marketplace Overview](./overview.md)
- [Neon Postgres](./neon.md)
- [Supabase](./supabase.md)
