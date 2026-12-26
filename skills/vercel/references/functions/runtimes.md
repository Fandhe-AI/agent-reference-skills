# Runtimes

Runtimes transform source code into Vercel Functions. Each runtime provides different APIs, performance characteristics, and trade-offs.

## Official Runtimes

| Runtime | Description |
|---------|-------------|
| [Node.js](./node-js-runtime.md) | Full Node.js API access; JS/TS; bundles up to 250 MB |
| [Bun](./bun-runtime.md) (Beta) | Run JavaScript or TypeScript functions on Bun by setting `bunVersion` in `vercel.json` |
| [Python](./python-runtime.md) | Runs ASGI and WSGI applications such as FastAPI, Flask, and Django as Vercel Functions; bundles up to 500 MB. Generally available (changelog 2026-10-15) |
| [Rust](./rust-runtime.md) (Beta) | Uses `vercel_runtime` crate; compiled to Vercel Function |
| [Go](./go-runtime.md) (Beta) | A Go HTTP server listening on `PORT`, or handlers with the `http.HandlerFunc` signature exported from files in `api/` |
| [Ruby](./ruby-runtime.md) (Beta) | A single HTTP handler in each `.rb` file in `api/` |
| [Wasm](./wasm-runtime.md) | Pre-compiled WebAssembly modules loaded from JavaScript functions on Node.js, Bun or Edge |
| [Edge](./edge-runtime.md) | V8-based; no container/VM; runs closest to user |
| [Container](./container-runtime.md) (Beta) | Runs any code and library from an OCI container image built from a `Dockerfile` or `Containerfile`. A root `Dockerfile` is enough when no other framework is detected |

## Community Runtimes

Specify via `functions` property in `vercel.json` (this list is not on the current runtimes page):

| Runtime | Module | Docs |
|---------|--------|------|
| Bash | `vercel-bash` | https://github.com/importpw/vercel-bash |
| Deno | `vercel-deno` | https://github.com/vercel-community/deno |
| PHP | `vercel-php` | https://github.com/vercel-community/php |

## Bundle Size Limits

| Runtime | Max uncompressed size |
|---------|----------------------|
| Node.js, Edge, Bun, etc. | 250 MB |
| Python | 500 MB |
| Node.js, Bun, Python with [Large functions](./limitations.md) (Beta) | Up to 5 GB (requires Fluid compute with Active CPU) |

## Features

| Feature | Value |
|---------|-------|
| Default region | `iad1` (Washington D.C., USA) |
| Multi-region (Pro) | 3 regions |
| Multi-region (Enterprise) | All regions |
| Isolation boundary | microVM |
| `/tmp` scratch space | Writable, up to 500 MB (the rest of the filesystem is read-only) |
| Concurrency | Scales automatically based on demand |
| Cache (build artifacts) | Up to 100 MB per runtime |
| Env vars total per deployment | 64 KB |

## File System

- `/tmp` files belong to a single function instance: other instances can't read them, and they don't persist after the instance stops. A file-based database such as SQLite can't persist application data in a function; use a hosted database (Vercel Marketplace) or another Vercel storage product
- Node.js functions can read project files included in the bundle; build paths from `process.cwd()` (the project root in a deployed function). Files whose path is computed at runtime can be missed by tracing and fail with `ENOENT` after deploy. Add them with `outputFileTracingIncludes` (Next.js, `next.config.js`) or `includeFiles` (other frameworks and `api/`, `vercel.json` `functions`)

```tsx title="app/page.tsx"
import { promises as fs } from 'node:fs';
import path from 'node:path';

export default async function Page() {
  const file = await fs.readFile(
    path.join(process.cwd(), 'app', 'data.json'),
    'utf8',
  );
  const data = JSON.parse(file);

  return <h1>{data.title}</h1>;
}
```

## Archiving

| Deployment type | Archived after |
|----------------|---------------|
| Production | 2 weeks of no invocations |
| Preview | 3 days of no invocations |

Archived functions incur at least 1 second additional cold start on next invocation.

## Functions per Deployment

| Plan | Limit |
|------|-------|
| Hobby | 12 functions (framework-dependent for Next.js/SvelteKit) |
| Pro / Enterprise | No limit |

## Notes

- Failover: redundancy and automatic failover are provided for Vercel Functions using the Edge runtime; for Node.js runtime functions, the `functionFailoverRegions` configuration in `vercel.json` specifies the regions to fail over to
- Hobby limit of 12 functions: with Next.js or SvelteKit dynamic code is bundled into the fewest functions possible; with other frameworks or functions without a framework, every API maps to one function (five files in `api/` create five functions)
- Environment variables: 64 KB total per deployment (no single variable can be larger than 64 KB)
- Secure Compute offers dedicated IP addresses and VPN options; Tracing sends OpenTelemetry traces from functions to APM vendors; Vercel Storage data stores should be located close to the functions
- Source: https://vercel.com/docs/functions/runtimes (fetched 2026-12-26)
- Streaming is supported by the Node.js runtime (default) and the Python runtime; the Edge runtime (deprecated for standalone functions) also streams, see [streaming.md](./streaming.md)
- `waitUntil()` available for Node.js and Edge runtimes
- Cron jobs call a Vercel Function when triggered
- Global Config (formerly Edge Config) allows low-latency reads at the edge without querying a database
- Availability labels come from each runtime's docs banner: Go, Ruby, Rust, Bun and Container show "(Beta) is available on all plans"; Node.js, Python, Wasm and Edge have no Beta banner
- Related pages: [functions-api-reference.md](./functions-api-reference.md), [vercel-sdk-python.md](./vercel-sdk-python.md), [concurrency-scaling.md](./concurrency-scaling.md), [websockets.md](./websockets.md)

### Caching data

A runtime can keep files from a build in the Build cache. Bypass the cache by running:

```bash
vercel --force
```

## Related

- [node-js-runtime.md](./node-js-runtime.md)
- [edge-runtime.md](./edge-runtime.md)
- [configuring-functions.md](./configuring-functions.md)
- [limitations.md](./limitations.md)
