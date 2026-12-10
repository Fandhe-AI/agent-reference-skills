# Output Types

Reference for all build output types exposed on `outputs` to adapters via `onBuildComplete`.

## Signature / Usage

```typescript
outputs.pages       // React pages from pages/
outputs.pagesApi    // API routes from pages/api/
outputs.appPages    // React pages from app/
outputs.appRoutes   // API and metadata routes from app/
outputs.prerenders  // ISR-enabled routes and static prerenders
outputs.staticFiles // Static assets and auto-statically optimized pages
outputs.middleware  // Middleware function, if present
```

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| type | `'PAGES' \| 'PAGES_API' \| 'APP_PAGE' \| 'APP_ROUTE' \| 'PRERENDER' \| 'STATIC_FILE' \| 'MIDDLEWARE'` | Output kind. |
| id | string | Route identifier. |
| filePath | string | Path to the built file. |
| pathname | string | URL pathname (includes `.rsc` suffix for RSC app page routes). |
| sourcePage | string | Original relative source file path. |
| runtime | `'nodejs' \| 'edge' \| 'go'` | Runtime the route is built for. |
| assets | `Record<string, string>` | Traced dependencies (key: repo-root-relative path, value: absolute path). |
| assetsHashes | `Record<string, string>` | Content hashes of each `assets` entry (key: same as `assets`, value: content hash). Present on each output type that has `assets`. |
| wasmAssets | `Record<string, string>` | Bundled wasm files (key: name, value: absolute path). |
| edgeRuntime | object | `modulePath`, `entryKey`, `handlerExport` — present for `runtime: 'edge'` outputs. |
| config.maxDuration | number | Maximum route duration in seconds. |
| config.preferredRegion | `string \| string[]` | Preferred deployment region. |
| config.env | `Record<string, string>` | Environment variables (edge runtime only). |

## Notes

- When `config.output` is `'export'`, only `outputs.staticFiles` is populated; `pages`, `appPages`, `pagesApi`, `appRoutes`, and `prerenders` are all empty.
- `outputs.prerenders[]` additionally includes `parentOutputId`, `groupId` (prerenders sharing a `groupId` revalidate together), `pprChain.headers`, `parentFallbackMode` (`false` | `null` | path string), `fallback` (`filePath`, `initialStatus`, `initialHeaders`, `initialExpiration`, `initialRevalidate`, `postponedState`), and ISR-related `config` fields: `allowQuery`, `allowHeader`, `bypassFor` (`Array<RouteHas | { type: 'method'; value: string }>`; the `method` condition is emitted only when the adapter declares `supportsPrerenderMethodBypass` in `getCapabilities`), `renderingMode` (`'STATIC' | 'PARTIALLY_STATIC'`), `partialFallback`, `bypassToken`.
- `outputs.staticFiles[]` entries include `immutableHash` when the filename is content-hashed.
- `outputs.middleware` pathname is always `/_middleware`, `sourcePage` is `'middleware'` (or the proxy source, `/proxy` or `/src/proxy`, for a Go proxy), and `config.matchers` describes source patterns plus `has`/`missing` conditions.

- Prerender classification: `routeType`, `response` and `compute` are emitted together on the primary response in a prerender group and on full-route App Router RSC outputs (HTML and RSC outputs are classified independently); Pages Router data outputs, static segment-prefetch outputs and outputs for dynamic route patterns with `fallback: false` omit them. `compute` is `'blocking' | 'dynamic' | 'resuming' | 'static'` (`dynamic` added in `v16.5.1` docs): `blocking` waits for prerendering or revalidation when no usable cached prerender exists; `dynamic` renders the first response bytes at request time without a required prerender first; `resuming` serves an initial response while postponed work resumes; `static` needs no per-request server rendering (a missing or stale prerender can still require generation or revalidation). An `empty` response does not imply a cache miss (cached postponed state may exist). An empty PPR shell is `response: 'empty'` + `compute: 'dynamic'`; an explicit blocking parameter-matching policy is `empty` + `blocking`; `ensureStatic = 'navigation'` routes use `empty` + `static` for paths not generated at build time (no fallback response; the platform waits for Next.js to prerender); classified full-route RSC outputs are `complete` + `static` when they hold a complete reusable payload, otherwise normally `empty` + `dynamic`. An HTML response can be `initial` while its RSC output is `complete`.
- Go runtime (experimental `route.go` / `proxy.go`): outputs use `runtime: 'go'`; `filePath` points to a compiled HTTP server executable (no new output keys), `assets` exclude the shared Node.js runtime files, and every Go `APP_ROUTE` output of an adapter build shares one `filePath` with identical `assets` / `assetsHashes` while keeping its own `id`, `pathname`, `sourcePage`, `config` (`maxDuration` / `preferredRegion` apply per output). Go pages and prerender parents are not part of the experiment. The server selects each request's output from `x-matched-path`; the platform must set it and strip any client-sent value. See invoking entrypoints.

## Related

- [Routing Information](./adapters-routing-information.md)
- [Implementing PPR in an Adapter](./adapters-implementing-ppr-in-an-adapter.md)
- [Invoking Entrypoints](./adapters-invoking-entrypoints.md)
