# plugin-msw: Mock API

## Signature / Usage

Generate typed MSW handlers and register them in tests or a browser.

### Generate the handlers

Add `pluginTs` and `pluginMsw` to `kubb.config.ts`, then run `kubb generate`. Pick where the response body comes from:

Tab `Your test data`:

The default `parser: 'data'` returns the data you pass.

```typescript [kubb.config.ts]
pluginMsw({ output: { path: 'handlers', mode: 'directory' }, baseURL: 'http://localhost:3000', handlers: true })
```

Tab `Faker mock data`:

Add `pluginFaker()` and set [`parser`](../plugins/plugin-msw.md#parser) to `'faker'`, keeping the other options. A handler called without data then returns generated values if the success response has a schema.

> [!TIP]
> For Node tests, set `baseURL` to the URL your client calls, so MSW matches absolute requests. In the browser, relative paths match the current origin.

### Register the handlers

With `handlers: true`, `handlers.ts` exports every handler as `handlers`.

```typescript [test-server.ts]
import { setupServer } from 'msw/node'
import { handlers } from './src/gen/handlers/handlers'

export const server = setupServer(...handlers)
```

```typescript [browser-worker.ts]
import { setupWorker } from 'msw/browser'
import { handlers } from './src/gen/handlers/handlers'

export const worker = setupWorker(...handlers)
```

Call `server.listen()` in your test setup, or `await worker.start()` in your browser entry.

### Supply test data

Call a handler with a response body, such as `getPetByIdHandler({ name: 'Rex', photoUrls: [] })`, or with a callback that returns a `Response`.

### Set the base URL at runtime

The `baseURL` option is fixed at generation time. For a runtime host, call `setupServer(...createHandlers({ baseURL: getBaseURL() }))`.

Each handler also takes `{ baseURL }` as its second argument. Pass `undefined` first to keep the default response, such as to mock two services that share a path:

```typescript [test-server.ts]
export const server = setupServer(
  listPetsHandler(undefined, { baseURL: 'https://pets.example.com' }),
  listPetsHandler(undefined, { baseURL: 'https://staging.example.com' }),
)
```

### Less common cases

#### Examples from the spec

With `parser: 'data'`, a handler called without `data` sends the success response's first example, if the spec has one. Kubb reads the example's `value`, else its `serializedValue`, which is parsed for a JSON response and sent as is for a text response. Pass `null` to send a `null` body instead.

#### Response encoding

The handler sends passed `data` through `JSON.stringify`, with two exceptions:

- A text response, such as `application/xml`, sends a string as is.
- A `text/event-stream` response frames `data` as one event, so `{ id: 1 }` goes out as `data: {"id":1}` followed by a blank line.

When the response holds an `int64`, `JSON.stringify` gets a replacer that writes a `bigint` as a JSON number. A `bigint` outside the safe integer range throws instead of losing precision.

## Notes

- Migration (5 → 6): plugin-msw 6 generates handlers for MSW 3 (`msw@^3.0.0`, imports `http`, `HttpResponse` and `HttpResponseResolver` from `msw/http`, returns `HttpResponse`); regenerate the handlers after upgrading. MSW 3 is ESM-only and requires Node.js 22 or later (6.0.0 CHANGELOG; see plugin-msw Notes)
- Source: https://kubb.dev/extensions/kubb-labs/plugin-msw/guides/mock-api (`packages/plugin-msw/docs/guides/mock-api.md` of `@kubb/plugin-msw@6.4.7`, retrieved 2026-12-26)

## Related

- [plugin-msw](../plugins/plugin-msw.md)
- [plugin-faker](../plugins/plugin-faker.md)
