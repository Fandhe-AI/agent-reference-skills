# OpenTelemetry

Next.js has built-in OpenTelemetry instrumentation support for observability (traces, spans) in a platform-agnostic way, via the `@vercel/otel` package or manual SDK setup.

## Signature / Usage

```ts filename="instrumentation.ts"
import { registerOTel } from '@vercel/otel'

export function register() {
  registerOTel({ serviceName: 'next-app' })
}
```

```ts
import { trace } from '@opentelemetry/api'

export async function fetchGithubStars() {
  return await trace
    .getTracer('nextjs-example')
    .startActiveSpan('fetchGithubStars', async (span) => {
      try {
        return await getValue()
      } finally {
        span.end()
      }
    })
}
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `registerOTel({ serviceName })` | `@vercel/otel` function | Quick-start OpenTelemetry registration inside `instrumentation.ts` |
| `NodeSDK` (manual) | `@opentelemetry/sdk-node` | Manual configuration; Node.js runtime only, not Edge-compatible |
| `NEXT_OTEL_VERBOSE=1` | env var | Emits additional internal Next.js spans |
| `NEXT_OTEL_FETCH_DISABLED=1` | env var | Disables the automatic `fetch` span (for custom fetch instrumentation) |

## Notes

- Default Next.js spans include the root request span (`[http.method] [next.route]`), `render route (app)`, `fetch`, `executing api route (app)`, `generateMetadata`, and others, all under the `next.*` attribute namespace.
- Additional spans: `validate route (app) [next.route]` (`next.span_type`: `AppRender.devValidation`; the background validation `next dev` runs after rendering a route with Cache Components; it is the root of its own trace with a link to the `render route (app) [next.route]` span it validates; attributes `next.span_name`, `next.span_type`, `next.route`); `middleware [http.method]` (`Middleware.execute`; execution of Proxy for a request; attributes `http.method`, `http.target`, `next.span_name`, `next.span_type`); `[http.method]` (`Next.request`; root span when Proxy runs separately from rendering and the request has no incoming trace context, with context forwarded so Proxy and render spans share one trace; same attributes).
- Manual `NodeSDK` configuration must be conditionally imported only when `process.env.NEXT_RUNTIME === 'nodejs'` (not Edge-compatible); use `@vercel/otel` if Edge support is required.
- Spans created while the `instrumentation` file loads or inside `register` do not automatically join a request trace: spans started before the tracer provider is installed (before `registerOTel`) are not recorded, and spans started in `register` after it typically become separate root traces. Create spans in code that runs while handling the request (page render, Route Handler).
- Custom spans use the standard `@opentelemetry/api` `trace.getTracer().startActiveSpan()` pattern.
- Source: https://nextjs.org/docs/app/guides/open-telemetry (v16.5.1)
- Test locally with an OpenTelemetry collector + compatible backend; works out of the box when deployed to Vercel.

## Related

- [Instrumentation](./instrumentation.md)
- [Analytics](./analytics.md)
