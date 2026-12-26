# @vercel/functions API Reference

Helper methods from the `@vercel/functions` package (Node.js) for Vercel Functions.

## Signature / Usage

```bash
npm i @vercel/functions
```

```ts
import { waitUntil } from '@vercel/functions';

async function getBlog() {
  const res = await fetch('https://my-analytics-service.example.com/blog/1');
  return res.json();
}

export default {
  fetch(request: Request) {
    waitUntil(getBlog().then((json) => console.log({ json })));
    return new Response(`Hello from ${request.url}, I'm a Vercel Function!`);
  },
};
```

## Methods

| Method | Signature / Params | Description |
|--------|--------------------|-------------|
| `waitUntil` | `promise: Promise` | Extends request handler lifetime for the promise. Same timeout as the function; cancelled on timeout. Node.js and Edge Runtime |
| `getEnv` | none | Gets Vercel System Environment Variables |
| `getDeadline` | returns `Date \| undefined` | Shared invocation deadline based on `maxDuration` (includes `waitUntil` tasks); `undefined` when unavailable |
| `metric` | `name: string, value: number, attributes?: Record<string, string>` | Records a custom metric data point (function invocation or daemon) |
| `geolocation` | `request: Request` | Location info (`city`, `country`, `flag`, `countryRegion`, `region`, `latitude`, `longitude`, `postalCode`) |
| `ipAddress` | `request: Request` | IP address from headers |
| `invalidateByTag` | `tag: string \| string[]` | Marks tag stale; revalidated in background on next request |
| `dangerouslyDeleteByTag` | `tag, options: { revalidationDeadlineSeconds: number }` | Marks tag deleted; revalidated in foreground. Cache stampede risk; prefer `invalidateByTag` |
| `invalidateBySrcImage` | `srcImage: string \| string[]` | Marks all cached content for a source image stale. Must exactly match the app's reference, including query params |
| `dangerouslyDeleteBySrcImage` | `srcImage: string \| string[], options: { revalidationDeadlineSeconds: number }` | Foreground-revalidated delete; prefer `invalidateBySrcImage` |
| `addCacheTag` | `tag: string \| string[]` | Adds tags to a cached response for later `invalidateByTag()` |
| `getCache` | `{ keyHashFunction?, namespace?, namespaceSeparator? }` | Returns a `RuntimeCache` (separator defaults to `$`) |
| `upgradeWebSocket` | `handler: (ws: WebSocket) => void \| Promise<void>, options?: UpgradeWebSocketOptions` | Upgrades an HTTP GET to a WebSocket. Needs `@vercel/functions` 3.10.0+ and `ws` |
| `attachDatabasePool` | `dbPool: DbPool` | Call right after creating a DB pool so idle clients are released before functions suspend (Fluid compute) |
| `unstable_getAffinityId` | none; returns `string \| undefined` | Experimental. Affinity ID from the current invocation's `x-vercel-affinity-id` header, `undefined` when unavailable |
| `unstable_getAffinityHeaders` | `options: { affinityId: string; oidc?: boolean }`; returns `Promise<Record<string, string>>` | Experimental. Request headers (`x-vercel-affinity-id`, plus `x-vercel-trusted-oidc-idp-token` when `oidc: true`) for invoking a function with an explicit affinity ID |

`RuntimeCache` methods:

| Method | Description |
|--------|-------------|
| `get(key: string)` | Resolves to `null` when missing or expired |
| `set(key: string, value: unknown, options?: { name?: string; tags?: string[]; ttl?: number })` | Store a value with optional TTL (seconds) / tags |
| `delete(key: string)` | Remove by key |
| `expireTag(tag: string \| string[])` | Expire entries by tag; propagated globally within 300ms |

`UpgradeWebSocketOptions`: `maxPayload: number` (default 262144, 256 KiB).

```ts
import { getCache } from '@vercel/functions';

export default {
  async fetch(request) {
    const cache = getCache();
    const value = await cache.get('somekey');
    if (value !== null) {
      return new Response(JSON.stringify(value));
    }
    const res = await fetch('https://api.vercel.app/blog');
    const originValue = await res.json();
    await cache.set('somekey', originValue, {
      ttl: 3600, // 1 hour in seconds
      tags: ['example-tag'],
    });
    return new Response(JSON.stringify(originValue));
  },
};
```

Experimental affinity helpers (`@vercel/functions` 3.11.0 and later; may change without notice):

```js
import { unstable_getAffinityHeaders } from '@vercel/functions';

const headers = await unstable_getAffinityHeaders({
  affinityId: 'room:123',
  oidc: true,
});

const response = await fetch('https://my-project.vercel.app/api/actor', {
  method: 'POST',
  headers: { ...headers, 'content-type': 'application/json' },
  body: JSON.stringify({ action: 'join' }),
  redirect: 'error',
});
```

## OIDC methods

| Method | Package | Description |
|--------|---------|-------------|
| `awsCredentialsProvider` | `@vercel/oidc-aws-credentials-provider` (moved from `@vercel/functions/oidc`) | AWS credential provider via STS `AssumeRoleWithWebIdentity`; takes `roleArn`, `clientConfig`, `clientPlugins`, `roleAssumerWithWebIdentity`, `roleSessionName`, `providerId`, `policyArns`, `policy`, `durationSeconds` (default 3600) |
| `getVercelOidcToken` | `@vercel/oidc` (moved from `@vercel/functions/oidc`) | Returns the OIDC token from the request context headers, else (4.0.0+) the file at `VERCEL_OIDC_TOKEN_FILE` (error if configured but empty or unreadable), else `VERCEL_OIDC_TOKEN`. Vercel sets the token file for Daemons; Functions don't need it |

```ts
import * as s3 from '@aws-sdk/client-s3';
import { awsCredentialsProvider } from '@vercel/oidc-aws-credentials-provider';

const s3Client = new s3.S3Client({
  credentials: awsCredentialsProvider({
    roleArn: process.env.AWS_ROLE_ARN,
  }),
});
```

## Notes

- Next.js 15.1+: prefer the built-in `after()` from `next/server` instead of `waitUntil()`; `after()` does not block the response and is not a Dynamic API
- `metric()`: names / attribute names / values must be non-empty, shorter than 64 bytes, and use `A-Z a-z 0-9 - _ . /` (others become `_`); names can't start with `vercel.` (reserved, data points are not recorded); up to 50 attributes per call and 100 calls per invocation; each call counts as one Observability event
- Cache tags: max 128 tags per cached response, max 256 bytes per tag, no commas. Alternatively set the `Vercel-Cache-Tag` response header
- Runtime Cache: isolated per environment (`preview` / `production`); per project on Pro and Enterprise, shared across the team on Hobby. Max item size 2 MB, 128 tags, 256-byte tags. No first-class ISR integration (tags and TTLs do not apply to ISR; `revalidatePath` / `revalidateTag` do not invalidate it). Cached data persists across deployments, but TTL and tag updates aren't reconciled between deployments: after changing a TTL or tag, purge the Runtime Cache or change the cache key. Usage is charged
- `upgradeWebSocket()`: with Next.js Cache Components, call `connection()` from `next/server` before it. Local dev for Next.js needs `vc dev` (Vercel CLI 54.14.2+) instead of `next dev`; no other framework supports local dev. Prefer native Node.js WebSocket handling when possible
- `attachDatabasePool` supports pg, MySQL2, MariaDB, MongoDB, ioredis, cassandra-driver, and other compatible pools
- `unstable_getAffinityId()` / `unstable_getAffinityHeaders()` are marked `@experimental` in the package typings: "may change without notice". `affinityId` must be 1 to 256 visible ASCII characters without spaces. `oidc` defaults to `false`; enable it only for a trusted destination (service-binding URLs do not need it) and avoid forwarding the token through redirects to untrusted destinations. Source: `@vercel/functions` 3.11.3 package typings (`affinity.d.ts`) and CHANGELOG (3.11.0)
- `@vercel/functions` 3.11.3: PostgreSQL pool cleanup is associated with the request that checked out the connection; repeated `attachDatabasePool` on the same PostgreSQL pool is idempotent. Source: `@vercel/functions` 3.11.3 CHANGELOG
- `@vercel/functions` 3.12.0: `metric()` also works in a daemon (when the runtime IPC is unavailable it writes to the daemon metrics FIFO); in a daemon it throws a `RangeError` when the metric is larger than 4096 bytes as a JSON line. Source: `@vercel/functions` 3.12.2 CHANGELOG and `docs/index/functions/metric.md` (npm tarball, retrieved 2026-12-10)
- `@vercel/functions` 3.12.2: MongoDB idle connection cleanup waits after check-in, including the driver's maintenance interval; it requires `mongodb` 6.18.0 or later with a positive `maxIdleTimeMS` and `minPoolSize: 0`. Source: `@vercel/functions` 3.12.2 CHANGELOG and `docs/index/functions/attachDatabasePool.md` (npm tarball, retrieved 2026-12-10)
- `@vercel/functions` 4.0.0 requires Node.js 22 or later (major). 4.0.1 to 4.0.8 list only `@vercel/oidc` dependency updates (4.0.3 also republishes changes that did not reach the registry). Source: `@vercel/functions` 4.0.8 CHANGELOG (npm tarball https://registry.npmjs.org/@vercel/functions/-/functions-4.0.8.tgz, retrieved 2026-12-24)
- `@vercel/functions` 3.13.0: `attachDatabasePool` supports postgres.js v4; Runtime Cache keys are hashed with SHA-256 by default (previously a 32-bit djb2 hash that could collide), so entries written by earlier versions miss once after upgrading and are repopulated, and large caches briefly hold both copies. Keys hashed with a custom `keyHashFunction` are unaffected. Source: `@vercel/functions` 4.0.8 CHANGELOG (npm tarball https://registry.npmjs.org/@vercel/functions/-/functions-4.0.8.tgz, retrieved 2026-12-24)
- `@vercel/functions` 3.12.3: `attachDatabasePool` no longer reads `Date.now()` on every PostgreSQL connection checkout, which failed Next.js Cache Components prerenders. Source: same CHANGELOG
- Function signature: Vercel Functions use a Web Handler; `request` is a web `Request` (`NextRequest` in Next.js). The `context` parameter is deprecated in favor of `@vercel/functions` (`waitUntil`). `export default { fetch(request) {...} }` is also supported (Hono, ElysiaJS, H3, etc.)
- Request cancellation (Node.js runtime only, opt-in): set `"supportsCancellation": true` for the matching paths under `functions` in `vercel.json`. On client disconnect `request.signal` (an `AbortSignal`) fires and the function is terminated, whether or not the code listens for the signal; wrap must-finish work in `waitUntil` or `after`
- `SIGTERM`: sent before scale-down termination on the Node.js, Bun, Rust, and Python runtimes and container images; code may run up to 500 ms (30 s for container images) afterward
- Next.js deprecated the `edge` value of `runtime` in 16.3 (the default is `nodejs`) and the `preferredRegion` export: remove them and [configure regions](./regions.md) instead
- Webhook signature verification needs the raw body: use `request.text()` or `request.arrayBuffer()` in web handlers; in Pages Router API Routes set `config.api.bodyParser` to `false` to read the raw stream. For Vercel webhooks, verify the `x-vercel-signature` header against the raw body
- Source: https://vercel.com/docs/functions/functions-api-reference (fetched 2026-12-26)
- Python equivalent is vercel.functions (see vercel-sdk-python.md)
- Source: https://vercel.com/docs/functions/functions-api-reference/vercel-functions-package (fetched 2026-12-26)

## Related

- [vercel-sdk-python.md](./vercel-sdk-python.md)
- [websockets.md](./websockets.md)
- [fluid-compute.md](./fluid-compute.md)
- [max-duration.md](./max-duration.md)
