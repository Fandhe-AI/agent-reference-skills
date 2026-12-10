# plugin-axios: Base URL

Set `baseURL` on the client plugin or the generated client.

## Signature / Usage

```typescript
import { defineConfig } from 'kubb/config'
import { adapterOas } from '@kubb/adapter-oas'
import { pluginTs } from '@kubb/plugin-ts'
import { pluginAxios } from '@kubb/plugin-axios'

export default defineConfig({
  input: './petStore.yaml',
  output: { path: './src/gen' },
  adapter: adapterOas({ integerType: 'number' }),
  plugins: [
    pluginTs(),
    pluginAxios({ baseURL: 'https://localhost:8080/api/v1' }),
  ],
})
```

To set it at runtime:

```typescript
import { client } from './gen/.kubb/client'

client.setConfig({ baseURL: import.meta.env.VITE_API_URL })
```

Create an independent client and pass it to the operation:

```typescript
import { createClient } from './gen/.kubb/client'
import { getPetById } from './gen/clients/getPetById'

const staging = createClient({ baseURL: 'https://staging.petstore.swagger.io/v2' })

const { data } = await getPetById({ path: { petId: 1 }, client: staging })
```

To override for a single call:

```typescript
const { data } = await getPetById({ path: { petId: 1 }, baseURL: 'https://localhost:3000' })
```

A path or an operation can declare its own `servers` (for example an upload or streaming host). That URL becomes the default `baseURL` for the operation. Select the entry with `server.index` on `adapterOas`; the first is used if it is not set:

```yaml
paths:
  /.sse:
    servers:
      - url: https://echo.websocket.org
    get:
      operationId: streamEvents
```

In OpenAPI 3.2, a server can have a `name`. The generated `.kubb/client.ts` exports named servers as `servers`, so you can select one by name:

```yaml
servers:
  - url: https://api.example.com
    name: production
  - url: https://staging.example.com
    name: staging
```

```typescript
import { client, servers } from './gen/.kubb/client'

client.setConfig({ baseURL: servers.staging })
```

## Notes

- The top-level OpenAPI server URL does not set the client's `baseURL`, even with the `server` option of `adapterOas`
- Relative server URLs (such as `/v2`) and URLs containing `{variable}` placeholders are ignored, and the client's `baseURL` is used
- The examples set [`integerType: 'number'`](https://kubb.dev/extensions/kubb-labs/adapter-oas/options#integertype) on the adapter, so `int64` ids become `number`. The default is `bigint`
- A value containing `${...}` interpolation stays dynamic and is emitted as a template literal in the generated client config. `baseURL: '${process.env.API_URL}'` reads the environment variable at runtime instead of baking in the build-time value
- Precedence (the first one found is used): 1. `baseURL` on the call, 2. the operation's own `servers`, 3. the path's `servers`, 4. a client passed as `client` via `createClient({ baseURL })`, 5. `client.setConfig({ baseURL })`, 6. the `baseURL` option of `pluginAxios`
- Migration (5.x → 6.0): a `servers` entry on a path or operation is now that operation's default `baseURL`; a `baseURL` on the call still wins (6.0.0 CHANGELOG)
- For independent clients there are also `createAxios({ ... })` (starts from `.kubb/config.ts` and does not inherit the shared `client` / `getAxiosInstance()`, 6.8.0) and `client.extend({ ... })` (copies the shared config and runs the parent's interceptors first). `createClient()` copies the shared config without interceptors
- When an operation's `servers` is selected and `server.index` is not set on `adapterOas`, the first entry is used. The `baseURL` option is written to `.kubb/config.ts`, and `.kubb/client.ts` passes it to `setConfig`
- Source: https://kubb.dev/extensions/kubb-labs/plugin-axios/guides/configure-requests#set-the-base-url (`@kubb/plugin-axios@6.8.4`, `packages/plugin-axios/docs/guides/configure-requests.md` at tag `@kubb/plugin-axios@6.8.4` (commit `6ad1803`) of `kubb-labs/plugins`, retrieved 2026-12-10). The official pages `authentication` / `base-url` / `interceptors` were merged into `configure-requests` in 6.0.4 (`@kubb/plugin-axios` CHANGELOG.md); this page corresponds to the relevant sections (Where settings apply / Set the base URL / Which server a call picks / Named servers)

## Related

- [axios-calling-operations](./axios-calling-operations.md)
- [fetch-base-url](./fetch-base-url.md)
- [axios-migrate-to-v6](./axios-migrate-to-v6.md)
