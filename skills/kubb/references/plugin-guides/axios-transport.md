# plugin-axios: Transport

## Signature / Usage

Replace the network send of the generated Axios client with your own axios instance or function. The client still builds the request, runs the interceptors, and decodes the result.

### Write a transport function

A transport gets the resolved request and returns a web `Response` with its body unread:

```typescript
type Transport = (request: ResolvedRequest) => Promise<Response | TransportResult>

type ResolvedRequest = {
  url: string // with the query
  method: string
  headers: Record<string, string> // auth headers included
  body?: RequestBody // already encoded
  signal?: AbortSignal
  credentials?: RequestCredentials
  options?: NativeOptions // AxiosRequestConfig
  stream?: boolean // do not buffer the body
  retry?: boolean // the client retries, so turn off the library's retry
}

type TransportResult = { webResponse: Response; request: AxiosRequestConfig; response: AxiosResponse }
```

A `TransportResult` sets the native `request` and `response` that results and errors carry. For a plain `Response`, `request` is the resolved request, rebuilt as a `Request` without its body when the URL parses.

### Send through your own axios instance

`createAxiosTransport(instance)` sends through an axios instance, with its defaults, adapter, and interceptors:

```typescript
import axios from 'axios'
import { client, createAxiosTransport } from './gen/.kubb/client'

const instance = axios.create({ timeout: 10_000 })
instance.interceptors.request.use((config) => config)

client.setConfig({ transport: createAxiosTransport(instance) })
```

> [!IMPORTANT]
> Kubb sets `url`, `method`, `headers`, `data`, `transformRequest`, `transformResponse`, `responseType`, and `validateStatus`, so leave those alone. For one call, pass `options` such as `{ timeout }` instead of a new instance.

### Wrap the default transport

`defaultTransport` sends through `getAxiosInstance()`. Configure that instance, such as `getAxiosInstance().defaults.timeout = 10_000`, or wrap the transport:

```typescript
client.setConfig({ transport: (request) => withSpan(request, () => defaultTransport(request)) })
```

### Mock the network in tests

Pass a client that returns a fixed `Response` to the call or a query plugin:

```typescript
const testClient = createClient({ transport: async () => Response.json({ id: 1, name: 'Fluffy' }) })

const { data } = await getPetById({ path: { petId: 1 }, client: testClient })
```

### Where to set it

| Scope             | How                               |
| ----------------- | --------------------------------- |
| Every call        | `client.setConfig({ transport })` |
| A separate client | `createClient({ transport })`     |
| One call          | `transport` on the call           |

`createClient()` copies the shared `transport` at creation, so a later `setConfig` does not reach it.

### Several security schemes

With several security requirements, the runtime sends the first one whose schemes all get a token. A header or query key you set yourself wins over the token. An `oauth2` scheme also passes `metadataUrl` to `auth` when the spec has one.

`.kubb/client.ts` exports the spec's schemes by name as `securitySchemes`, and each generated call points at its own, such as `security: [{ ...securitySchemes.petstore_auth, scopes: ['write:pets'] }]`.

### Mutual TLS

`securitySchemes` leaves out `mutualTLS`, a client certificate on the connection. The browser picks it itself. In Node.js, give an axios instance the certificate:

```typescript
import { Agent } from 'node:https'

const instance = axios.create({ httpsAgent: new Agent({ cert: readFileSync('client.crt'), key: readFileSync('client.key') }) })
client.setConfig({ transport: createAxiosTransport(instance) })
```

### Credentials with axios

`credentials` maps to axios's `withCredentials`: in the browser, only `'include'` sends cookies on a cross-origin call. The axios fetch adapter takes the value as is, and in the browser `'omit'` switches the call to it, because XHR cannot leave out same-origin cookies. An `options.adapter` on the call is always kept. An adapter on `getAxiosInstance()` is kept unless it equals axios's default adapter list, and a kept XHR adapter cannot leave out same-origin cookies for `'omit'`.

## Notes

- Migration (5.x → 6.0): `transport` no longer takes an `AxiosInstance` directly — wrap it with `createAxiosTransport(instance)`, and set defaults on `getAxiosInstance()` in place of `defaultTransport.defaults` (`defaultTransport` is now a function that sends through `getAxiosInstance()`); `validateStatus`, `AxiosTransport`, `InterceptorFn`, and `InterceptorChannel` are removed; a child from `createClient()` now inherits the `transport` of `client` (it used to get its own `axios.create()`); native interceptors for a custom transport go on the instance passed to `createAxiosTransport` (6.0.0 CHANGELOG and migrate-to-v6)
- Source: https://kubb.dev/extensions/kubb-labs/plugin-axios/guides/transport (`packages/plugin-axios/docs/guides/transport.md` of `@kubb/plugin-axios@6.10.1`, retrieved 2026-12-26)
- Source: https://kubb.dev/extensions/kubb-labs/plugin-axios/guides/configure-requests#several-security-schemes (`packages/plugin-axios/docs/guides/configure-requests.md` of `@kubb/plugin-axios@6.10.1`, retrieved 2026-12-26)
- Source: https://kubb.dev/extensions/kubb-labs/plugin-axios/guides/configure-requests#mutual-tls (`packages/plugin-axios/docs/guides/configure-requests.md` of `@kubb/plugin-axios@6.10.1`, retrieved 2026-12-26)
- Source: https://kubb.dev/extensions/kubb-labs/plugin-axios/guides/configure-requests#credentials-with-axios (`packages/plugin-axios/docs/guides/configure-requests.md` of `@kubb/plugin-axios@6.10.1`, retrieved 2026-12-26)

## Related

- [axios-interceptors](./axios-interceptors.md)
- [axios-calling-operations](./axios-calling-operations.md)
- [fetch-transport](./fetch-transport.md)
- [axios-migrate-to-v6](./axios-migrate-to-v6.md)
