# Invoking Entrypoints

Node.js and Edge build output entrypoints expose a `handler(..., ctx)` interface, with runtime-specific request/response types; experimental Go entrypoints are compiled HTTP servers.

## Signature / Usage

```typescript
// Node.js runtime (runtime: 'nodejs')
handler(
  req: IncomingMessage,
  res: ServerResponse,
  ctx: { waitUntil?: (promise: Promise<void>) => void; requestMeta?: RequestMeta }
): Promise<void>

// Edge runtime (runtime: 'edge')
handler(
  request: Request,
  ctx: { waitUntil?: (prom: Promise<void>) => void; signal?: AbortSignal; requestMeta?: RequestMeta }
): Promise<Response>

// Invoking an edge entrypoint via the registry
const entry = await globalThis._ENTRIES[output.edgeRuntime.entryKey]
const handler = entry[output.edgeRuntime.handlerExport]
await handler(request, ctx)
```

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| requestMeta.relativeProjectDir | string | Relative path from `process.cwd()` to the Next.js project directory. |
| requestMeta.hostname | string | Optional hostname used by route handlers when constructing absolute URLs. |
| requestMeta.revalidate | function | Optional internal revalidate function to avoid revalidating over the network. |
| requestMeta.render404 | function | Optional function to render the 404 page for Pages Router `notFound: true`. |
| output.edgeRuntime.modulePath | string | Absolute path to the module registered in the edge runtime. |
| output.edgeRuntime.entryKey | string | Canonical key used by the edge entry registry (`globalThis._ENTRIES`). |
| output.edgeRuntime.handlerExport | string | Export name to invoke, currently `'handler'`. |

## Notes

- Node.js and Edge runtimes share the `handler(..., ctx)` shape but use different request/response primitives.
- Use `edgeRuntime` metadata instead of deriving registry keys or handler names from filenames.

- Go runtime (`runtime: 'go'`, experimental `route.go`): `output.filePath` is a native executable for the build host's OS and architecture (CGO disabled; cross-compilation unsupported), packaged with the declared `assets` preserving executable permissions. Start it without arguments, set `PORT`, and use the packaged function directory as working directory. Set `x-matched-path` on every request from the selected output (the matched route's pathname without `basePath`, e.g. `/users/[id]`, `/docs`, `/` or `/index`; UTF-8 bytes or percent-encoded, `/index` read as `/`, backslashes read as slashes). A missing, repeated or unmatched header returns `404`. Values that select no output: invalid UTF-8, containing `?` or `#`, containing encoded `/` or `\` (`%2F`, `%5C`) or an invalid escape (unless it is an output's `id`), raw/decoded readings naming different outputs, and `.` / `..` segments. With `next start`, Next.js sends the selected route's exact `id` after removing client-sent values.
- The executable trusts `x-matched-path`: the platform must set it from its routing decision and remove every client-sent value (any letter case) before forwarding, otherwise a client can select any Go output compiled into the executable. Adapter builds fail for ambiguous Go route paths (e.g. `app/index/docs/route.go`, a path containing `?` / `#`, or a percent-encoded spelling of another Go route); every build fails for a folder name ending with a space or containing a control character. The server listens on `0.0.0.0`; the adapter owns network isolation.
- For dynamic Go routes forward the final destination URL after rewrites and proxy processing (query string and `basePath` included; e.g. `/alias?sort=asc` rewritten to `/users/123` must arrive as `/users/123?sort=asc`). All Go outputs share one `filePath`; an adapter can run a shared process or one process per output. Select and authorize the output before forwarding. A malformed percent escape returns `400`; dynamic routes also return `400` for pathnames decoding to invalid UTF-8 and `404` for a pathname not matching the selected route. JavaScript callbacks such as `ctx.waitUntil` cannot be passed to the Go process.

## Related

- [Output Types](./adapters-output-types.md)
- [Runtime Integration](./adapters-runtime-integration.md)
