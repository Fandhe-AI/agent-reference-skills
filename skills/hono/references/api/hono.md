# Hono App

The main application class. Provides routing, middleware registration, error handling, and execution entry points.

## Signature / Usage

```ts
import { Hono } from 'hono'

const app = new Hono()
const app = new Hono({ strict: false })
const app = new Hono({ router: new RegExpRouter() })
const app = new Hono<{ Bindings: Env; Variables: Vars }>()
```

### HTTP routing methods

```ts
app.get(path, ...handlers)
app.post(path, ...handlers)
app.put(path, ...handlers)
app.delete(path, ...handlers)
app.patch(path, ...handlers)
app.all(path, ...handlers)
app.on(method | method[], path | path[], ...handlers)
```

All routing methods return the `Hono` instance (chainable).

```ts
app.get('/hello', (c) => c.text('Hello'))
app.on(['PUT', 'DELETE'], '/post/:id', (c) => c.text('Updated or deleted'))
```

### use()

Register global or path-scoped middleware.

```ts
app.use(middleware)
app.use(path, middleware)
```

### route()

Mount a sub-application under a path prefix.

```ts
const api = new Hono()
api.get('/users', (c) => c.json([]))

app.route('/api', api)  // → GET /api/users
```

### basePath()

Set an application-wide base path. Returns a new Hono instance.

```ts
const api = new Hono().basePath('/api')
api.get('/book', (c) => c.text('List'))  // → GET /api/book
```

### mount() (removed in v5)

Mount an application built with another framework. Removed in v5 (deprecated since v4.13.13): use `mount()` from `hono/mount`, see [mount.md](../middleware/mount.md).

```ts
app.mount(path, anotherApp, [options])
app.mount('/another-app', anotherFrameworkHandler)
```

By default, `mount()` passes a new `Request` with the mount path removed from its URL. The `replaceRequest` option controls which `Request` is passed to the mounted application: a function, or `false` to pass the original `Request` unchanged.

```ts
app.mount('/app', handler, {
  replaceRequest: (originalRequest) => originalRequest,
})
app.mount('/app', handler, { replaceRequest: false })
```

### notFound()

Customize the 404 response. Only called from the top-level app.

```ts
app.notFound((c) => c.text('Custom 404', 404))
```

### onError()

Global error handler. Route-level handlers take priority over parent handlers.

```ts
app.onError((err, c) => {
  console.error(err)
  return c.text('Internal Server Error', 500)
})
```

### fetch()

The application entry point (Cloudflare Workers, Bun, Deno).

```ts
export default app
// or explicitly:
export default { fetch: app.fetch }
```

### request()

Send a test request. Useful in unit tests.

```ts
const res = await app.request('/hello')
const res = await app.request('http://localhost/hello', { method: 'POST' })
```

### showRoutes()

Print all registered routes to the console (for debugging).

```ts
app.showRoutes()
```

### routerName

Read-only property returning the name of the active router.

```ts
console.log(app.routerName)  // e.g. "SmartRouter"
```

### fire() (removed in v5)

Automatically added a global `fetch` event listener for Service Worker environments (v4, deprecated). Removed in v5: use `fire()` from `@hono/service-worker` instead.

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `strict` | `boolean` | Distinguish `/hello` from `/hello/`. Default: `true` |
| `router` | `Router` | Override the router implementation (e.g. `RegExpRouter`, `TrieRouter`) |

## Notes

- `strict: false` makes `/hello` and `/hello/` equivalent
- Generic type parameters `Bindings` and `Variables` enable type-safe `c.env` and `c.var` access
- `notFound()` and `onError()` are only effective when registered on the top-level app
- `app.mount()` is deprecated since v4.13.13 (use `mount()` from `hono/mount`, see [mount.md](../middleware/mount.md)); it is removed in v5 (the official API page at honojs/website@b82c004 still lists it as deprecated, but the v5 migration guide removes it and `hono@5.0.0` has no `mount` in `hono-base.js`)
- v5: `app.mount()` and `app.fire()` are removed (use `fire()` from `@hono/service-worker`); a non-Error value thrown from a handler or middleware now reaches `onError()` wrapped in an `Error` (original in `err.cause`). `onError((err, c) => ...)` and `notFound((c) => ...)` keep their v4 signatures in 5.0.0 (the release-candidate guide briefly described routable `(c, next)` middleware; that was removed before GA). See guides/migrating-to-v5.md.
- Source: https://hono.dev/docs/api/hono (honojs/website@b82c004, retrieved 2026-12-10)
- Security (GHSA-mw99-gmf7-9h45): a `HEAD` request is answered by running the `GET` handler, and the streaming response body was dropped without being cancelled, so the handler kept running (`stream.onAbort()` was not called). Repeated `HEAD` requests could exhaust the server. Affected: `hono` >= 5.0.0, < 5.0.5 (fixed in 5.0.5) and < 4.13.28 (fixed in 4.13.28). Source: https://github.com/honojs/hono/security/advisories/GHSA-mw99-gmf7-9h45
- Security (GHSA-35wx-x9pq-979x): `app.mount()` with a mount path ending in `/*` (or `*`) removed one path segment too many, which could bypass middleware scoped inside the mount prefix. Affected: `hono` < 4.13.27 (fixed in 4.13.27); `mount()` from `hono/mount` and v5 are not affected. Source: https://github.com/honojs/hono/security/advisories/GHSA-35wx-x9pq-979x

## Related

- [context.md](./context.md)
- [request.md](./request.md)
- [routing.md](./routing.md)
