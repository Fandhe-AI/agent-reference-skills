# route.js

Creates custom request handlers for a given route using the Web `Request`/`Response` APIs.

## Signature / Usage

```ts filename="route.ts"
export async function GET() {
  return Response.json({ message: 'Hello World' })
}
```

```ts filename="app/dashboard/[team]/route.ts"
export async function GET(
  request: Request,
  { params }: { params: Promise<{ team: string }> }
) {
  const { team } = await params
}
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `GET`, `POST`, `PUT`, `PATCH`, `DELETE`, `HEAD`, `OPTIONS` | exported `async function` | Supported HTTP method handlers. If `OPTIONS` isn't defined, Next.js auto-implements it and sets the `Allow` header. |
| `request` (optional) | `NextRequest` | Extension of the Web `Request` API; adds convenience access to `cookies` and a parsed `nextUrl`. |
| `context.params` (optional) | `Promise<object>` | Resolves to [dynamic route parameters](./dynamic-routes.md) for the current route. |

Use the globally available `RouteContext<'/route'>` helper (generated during `next dev`/`build`/`typegen`) to strongly type `context.params`. The route literal excludes route group folders: type the context for `app/(api)/users/[id]/route.ts` as `RouteContext<'/users/[id]'>`.

## Notes

- Segment config (`dynamic`, `dynamicParams`, `revalidate`, `fetchCache`, `runtime`, `preferredRegion`) works the same as in pages/layouts — see [Route Segment Config](./route-segment-config.md).
- Cache Components does not support the `dynamic`, `dynamicParams`, `revalidate`, `fetchCache`, or `runtime` exports. To revalidate with Cache Components, cache data in a separate helper function with `use cache`, set its interval with `cacheLife`, and remove the unsupported `revalidate` export from the Route Handler (see the official guide "Migrating to Cache Components", Route Handlers (GET) section; `runtime` migration section "runtime / edge").
- Revalidating cached data without Cache Components uses the `revalidate` route segment config (`export const revalidate = 60`).
- Streaming is commonly used with LLMs; the official example uses the AI SDK (`ai`, `@ai-sdk/openai`, `OPENAI_API_KEY`) with `streamText` and `createUIMessageStreamResponse`, and a streamed response ends when the request reaches its `maxDuration` (a disconnected client loses the rest of the response). For longer-running or crash-safe agents, run them as a background job (Background Jobs guide). You can also pass a `ReadableStream` to the `Response` constructor directly.
- Built-in support exists for non-UI responses like `sitemap.xml`, `robots.txt`, app icons, and Open Graph images — prefer those metadata file conventions over hand-written route handlers when applicable.
- For CORS on a single handler, set headers manually on the `Response`; to cover multiple handlers, use `proxy.js` or `next.config.js` `headers`.
- `headers()` from `next/headers` is read-only inside a route handler — to set headers you must return a new `Response` with new headers.
- Source: https://nextjs.org/docs/app/api-reference/file-conventions/route (v16.5.3)
- Version history: `v15.0.0-RC` made `context.params` a promise (codemod available) and changed default `GET` caching from static to dynamic; `v13.2.0` introduced Route Handlers.
- Security (GHSA-88fg-wmqf-r2vf): on `next` 16.0.0 through 16.5.1, unauthenticated `HEAD` requests to a self-hosted streaming handler (e.g. SSE) that exports `GET` but not `HEAD` could exhaust memory; fixed in 16.5.2 (15.5.31). Workaround before upgrading: export a `HEAD` handler that returns a response without a body.
- For a plain-text response streamed from a model through Vercel AI Gateway, see [Calling AI Models](../../guides/ai-models.md).

## Related

- [Dynamic Segments](./dynamic-routes.md)
- [Route Segment Config](./route-segment-config.md)
- [proxy.js](./proxy.md)
- [NextRequest](../functions/NextRequest.md)
