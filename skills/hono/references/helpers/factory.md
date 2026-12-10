# Factory Helper

`createFactory()` creates Hono's components, such as an app, handlers and middleware, with one `Env` type. To define a handler or middleware without a factory, use `defineHandler()` and `defineMiddleware()` in the Handler Helper.

## Signature / Usage

```ts
import { createFactory } from 'hono/factory'

type Env = {
  Variables: {
    foo: string
  }
}

const factory = createFactory<Env>()
```

```ts
const getUser = factory.defineHandler((c) => {
  return c.get('foo') // `string`
})

app.get('/users/:id', getUser)
```

```ts
const middleware = factory.defineMiddleware(async (c, next) => {
  c.set('foo', 'bar')
  await next()
})
```

`createFactory()` can receive the `initApp` option to initialize an `app` created by `createApp()`:

```ts
// factory-with-db.ts
type Env = {
  Bindings: {
    MY_DB: D1Database
  }
  Variables: {
    db: DrizzleD1Database
  }
}

export default createFactory<Env>({
  initApp: (app) => {
    app.use(async (c, next) => {
      const db = drizzle(c.env.MY_DB)
      c.set('db', db)
      await next()
    })
  },
})
```

```ts
// crud.ts
import factoryWithDB from './factory-with-db'

const app = factoryWithDB.createApp()

app.post('/posts', (c) => {
  c.var.db.insert()
  // ...
})
```

**Deprecated forms (v4 style), as shown on the official page:**

```ts
// Before
const mw = createMiddleware(async (c, next) => {
  await next()
})
const handlers = factory.createHandlers(logger(), middleware, (c) => {
  return c.json(c.var.foo)
})
app.get('/api', ...handlers)

// After
const mw = defineMiddleware(async (c, next) => {
  await next()
})
const handler = factory.defineHandler(logger(), middleware, (c) => {
  return c.json(c.var.foo)
})
app.get('/api', handler)
```

## Options / Props

### `createFactory<Env>(options?)`

| Option | Type | Description |
|--------|------|-------------|
| `defaultAppOptions` | `HonoOptions` | Default options passed to created Hono instances (e.g. `strict: false`) |
| `initApp` | `(app: Hono) => void` | Callback to initialize each created app |

Returns a factory with `createApp()`, `defineHandler()`, `defineMiddleware()` and the deprecated `createHandlers()` / `createMiddleware()`.

### Factory methods

| Method | Description |
|--------|-------------|
| `factory.createApp()` | Creates a Hono app with the `Env` of the factory (so the `Env` is set in one place) and applies `initApp` / `defaultAppOptions` |
| `factory.defineHandler(...)` | `defineHandler()` with the `Env` of the factory; everything in the Handler Helper applies |
| `factory.defineMiddleware(handler)` | `defineMiddleware()` with the `Env` of the factory |
| `factory.createHandlers(...middleware, handler)` | Deprecated: use `defineHandler()` and pass the middleware before the handler |
| `factory.createMiddleware(handler)` / `createMiddleware()` | Deprecated: same function as `defineMiddleware()` under the old name |

## Notes

- Use `createFactory<Env>()` to avoid repeating the `Env` generic on every middleware and app declaration.
- Hono v5: `createMiddleware()` and `factory.createHandlers()` are deprecated (still present in 5.0.0; the type definitions say they will be removed in the next major version). `defineMiddleware()` lives in `hono/handler`, see [Handler Helper](./handler.md). In v4.13.x use `createMiddleware()` / `createHandlers()`.
- Official page changes at honojs/website@b82c004: the sections on `createMiddleware()` and `factory.createHandlers()` moved to the end as deprecated; this page's examples were rewritten around `defineHandler()` / `defineMiddleware()`.
- Source: https://hono.dev/docs/helpers/factory (honojs/website@b82c004, retrieved 2026-12-10)

## Related

- [Handler Helper](./handler.md)
- [Route Helper](./route.md)
- [Testing Helper](./testing.md)
