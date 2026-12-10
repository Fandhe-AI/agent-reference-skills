# plugin-msw: Mock API

Generate typed MSW handlers and register them in tests or a browser worker. Response bodies come from your own test data or from Faker mock data.

## Signature / Usage

### Generate the handlers

Add `pluginTs` and `pluginMsw` to `kubb.config.ts`, then run `kubb generate`. Pick where the response body comes from:

**Your test data**

The default `parser: 'data'` returns the data you pass.

```typescript
import { defineConfig } from 'kubb/config'
import { pluginTs } from '@kubb/plugin-ts'
import { pluginMsw } from '@kubb/plugin-msw'

export default defineConfig({
  input: './petStore.yaml',
  output: { path: './src/gen' },
  plugins: [
    pluginTs(),
    pluginMsw({ output: { path: 'handlers', mode: 'directory' }, baseURL: 'http://localhost:3000', handlers: true }),
  ],
})
```

**Faker mock data**

Add `pluginFaker` and set [`parser`](https://kubb.dev/extensions/kubb-labs/plugin-msw/options#parser) to `'faker'`. A handler called without data then returns generated values if the success response has a schema.

```typescript
import { defineConfig } from 'kubb/config'
import { pluginTs } from '@kubb/plugin-ts'
import { pluginFaker } from '@kubb/plugin-faker'
import { pluginMsw } from '@kubb/plugin-msw'

export default defineConfig({
  input: './petStore.yaml',
  output: { path: './src/gen' },
  plugins: [
    pluginTs(),
    pluginFaker(),
    pluginMsw({
      output: { path: 'handlers', mode: 'directory' },
      baseURL: 'http://localhost:3000',
      parser: 'faker',
      handlers: true,
    }),
  ],
})
```

### Register the handlers

With `handlers: true`, `handlers.ts` exports every handler as `handlers`.

`test-server.ts`:

```typescript
import { setupServer } from 'msw/node'
import { handlers } from './src/gen/handlers/handlers'

export const server = setupServer(...handlers)
```

`browser-worker.ts`:

```typescript
import { setupWorker } from 'msw/browser'
import { handlers } from './src/gen/handlers/handlers'

export const worker = setupWorker(...handlers)
```

Call `server.listen()` in your test setup, or `await worker.start()` in your browser entry.

### Supply test data

Call a handler with a response body, or with a callback that returns a `Response`.

`test-server.ts`:

```typescript
import { setupServer } from 'msw/node'
import { getPetByIdHandler } from './src/gen/handlers/getPetByIdHandler'

export const server = setupServer(
  getPetByIdHandler({ name: 'Rex', photoUrls: [] }),
)
```

### Set the base URL at runtime

Kubb writes the `baseURL` option into the handlers at generation time. To pass the host at runtime, use `createHandlers`:

`test-server.ts`:

```typescript
import { setupServer } from 'msw/node'
import { createHandlers } from './src/gen/handlers/handlers'

export const server = setupServer(...createHandlers({ baseURL: getBaseURL() }))
```

Each handler also takes `{ baseURL }` as its second argument. Pass `undefined` first to keep the default response, such as to mock two services that share a path:

`test-server.ts`:

```typescript
export const server = setupServer(
  listPetsHandler(undefined, { baseURL: 'https://pets.example.com' }),
  listPetsHandler(undefined, { baseURL: 'https://staging.example.com' }),
)
```

For every option, see the [MSW options](https://kubb.dev/extensions/kubb-labs/plugin-msw/options).

### Less common cases

#### Examples from the spec

With `parser: 'data'`, a handler called without `data` sends the success response's first example, if the spec has one.

- Kubb reads the example's `value`, else its `serializedValue`.
- A `serializedValue` is parsed for a JSON response and sent as is for a text response.
- Pass `null` to send a `null` body instead of the example.

The handler returns passed `data` through `new HttpResponse(JSON.stringify(data), ...)`, typed with the `@kubb/plugin-ts` types.

## Notes

- Migration (5 → 6): plugin-msw 6 generates handlers for MSW 3 (`msw@^3.0.0`, imports `http`, `HttpResponse` and `HttpResponseResolver` from `msw/http`, returns `HttpResponse`); regenerate the handlers after upgrading. MSW 3 is ESM-only and requires Node.js 22 or later (6.0.0 CHANGELOG; see plugin-msw Notes)
- A handler sends an `int64` (`bigint`) field as a JSON number, so `parser: 'faker'` works with the default `integerType` instead of throwing `Do not know how to serialize a BigInt` (6.2.1 CHANGELOG, #1457). The previous version of this page also said that a value outside the safe integer range throws; that sentence is not in the 6.4.4 docs and was not re-verified
- Original TIP: For Node tests, set `baseURL` to the URL your client calls, so MSW matches absolute requests. In the browser, relative paths match the current origin.
- Source: https://kubb.dev/extensions/kubb-labs/plugin-msw/guides/mock-api (`@kubb/plugin-msw@6.4.4`, kubb-labs/plugins tag `@kubb/plugin-msw@6.4.4`, retrieved 2026-12-10)

## Related

- [plugin-msw](../plugins/plugin-msw.md)
- [plugin-faker](../plugins/plugin-faker.md)
