# plugin-client: Write your client

## Signature / Usage

Build the client module generated functions import through `importPath`. You own its transport, auth, and error handling.

### Check the contract

Export the names the generated files import:

| Export                                                   | Needed when                                                                                                                                 |
| -------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------- |
| `client` function, `Options` type                        | Always.                                                                                                                                     |
| `RequestResult` type                                     | `returnType` is `'plain'` (default) or `'full'`.                                                                                            |
| `withUnwrap`, `resolveThrowOnError`, `Unwrappable`       | `returnType: 'full'`.                                                                                                                       |
| `unwrapResult`, `resolveThrowOnError`, `UnwrappedResult` | `returnType: 'data'`.                                                                                                                       |
| `toHeadersStandardSchema` function                       | `validator.params` is set and an operation has header parameters.                                                                           |
| `RequestConfig`, `ResponseErrorConfig` types             | A query plugin calls the generated functions.                                                                                               |
| `client.stream` and the stream types                     | An operation streams. See [Stream Server-Sent Events and JSON Lines](./client-streaming.md). |

A generated function calls `client<TResponses, ThrowOnError>(config)`, which must return `Promise<RequestResult<TResponses, ThrowOnError>>`. `RequestResult` needs `data`, because the query plugins and `@kubb/plugin-mcp` call with `throwOnError: true` and read it. Other caller keys, such as `signal`, arrive through `...config`.

Declare on `RequestConfig` each field your spec produces, or the generated files fail to compile. [Authenticate](#authenticate), [Serialize parameters](#serialize-parameters), and [Validate requests and responses](./client-validate-requests-and-responses.md) cover `security`, `styles`, and `validator`.

| Field                                         | Passed when                                      | Value                                                                           |
| --------------------------------------------- | ------------------------------------------------ | ------------------------------------------------------------------------------- |
| `method`, `url`, `throwOnError`               | Always                                           | The upper-case method, the path template, and the caller's flag or the default. |
| `path`, `query`, `headers`, `cookies`, `body` | The caller passes them                           | Typed from the spec. `cookies` holds name and value pairs.                      |
| `baseURL`                                     | The path or operation declares its own `servers` | That server's URL. Use it when set.                                             |
| `contentType`                                 | The operation has a body or streams              | `request` is the body's media type, `response` the `Accept` value.              |
| `parseAs`                                     | Every success content type is binary             | `'blob'`                                                                        |

### Write the client

Tab `From scratch`:

This client uses `fetch` and reads JSON. Replace `send` with your HTTP library.

```typescript [src/client.ts]
export type Auth = {
  type: string
  scheme?: string
  name?: string
  in?: string
  scopes?: Array<string>
  flows?: Record<string, Record<string, string>>
  metadataUrl?: string
  url?: string
}

export type RequestConfig = {
  method: 'GET' | 'PUT' | 'PATCH' | 'POST' | 'DELETE' | 'OPTIONS' | 'HEAD'
  url: string
  baseURL?: string
  headers?: object
  path?: object
  query?: object
  cookies?: object
  body?: unknown
  signal?: AbortSignal
  parseAs?: 'json' | 'text' | 'blob' | 'arrayBuffer' | 'stream'
  contentType?: string | { request?: string; response?: string }
  throwOnError?: boolean
  security?: Array<Auth | Array<Auth>>
  styles?: object
  client?: typeof client
}

type DataShape = { body?: unknown; cookies?: unknown; headers?: unknown; path?: unknown; query?: unknown }

export type Options<TData extends DataShape, ThrowOnError extends boolean = true> = Omit<RequestConfig, keyof DataShape | 'url' | 'method'> &
  TData & { throwOnError?: ThrowOnError }

export type RequestResult<TResponses, ThrowOnError extends boolean = true> = ThrowOnError extends true
  ? { data: TResponses[keyof TResponses]; error: undefined; response: Response }
  : { data: TResponses[keyof TResponses]; error: undefined; response: Response } | { data: undefined; error: {}; response: Response }

// Only needed by the query plugins: what a failed hook rejects with.
export type ResponseErrorConfig<TError = unknown> = Error & { body?: TError }

// `new URL()` needs an absolute URL.
export const settings = { baseURL: 'https://petstore3.swagger.io/api/v3' }

async function send(config: RequestConfig) {
  const path: Record<string, unknown> = { ...config.path }
  const url = new URL((config.baseURL ?? settings.baseURL) + config.url.replace(/\{(\w+)\}/g, (_, key) => encodeURIComponent(String(path[key]))))
  // Default `form` style: repeat the key per array item, one parameter per object property.
  for (const [key, value] of Object.entries(config.query ?? {})) {
    const isObject = typeof value === 'object' && value !== null && !Array.isArray(value) && !(value instanceof Date)
    for (const [name, entry] of isObject ? Object.entries(value) : [[key, value]]) {
      for (const item of Array.isArray(entry) ? entry : [entry]) {
        if (item !== undefined) url.searchParams.append(name, String(item))
      }
    }
  }
  // ... join config.cookies into a `Cookie` header
  const headers = new Headers(config.headers as Record<string, string>)
  if (config.body !== undefined && !headers.has('Content-Type')) headers.set('Content-Type', 'application/json')

  const response = await fetch(url, {
    method: config.method,
    headers,
    body: config.body === undefined ? undefined : JSON.stringify(config.body),
    signal: config.signal,
  })
  const body = await response.json().catch(() => undefined)

  if (response.ok) return { data: body, error: undefined, response }
  if (config.throwOnError ?? true) throw new Error(`Request failed with status ${response.status}`)
  return { data: undefined, error: body ?? { status: response.status }, response }
}

export const client = <TResponses, ThrowOnError extends boolean = true>(config: RequestConfig) =>
  send(config) as Promise<RequestResult<TResponses, ThrowOnError>>
```

[`examples/client/src/client.ts`](https://github.com/kubb-labs/plugins/blob/main/examples/client/src/client.ts) is a fuller client with a base URL setter and an async auth hook. Browsers drop a script-set `Cookie` header.

Tab `On the shared runtime`:

Reuse the shared runtime and write only the transport, as [`@kubb/plugin-fetch/templates/client.ts`](https://github.com/kubb-labs/plugins/blob/main/packages/plugin-fetch/templates/client.ts) does.

1. Copy `core.ts`, `auth.ts`, `mediaTypes.ts`, `retry.ts`, `serializers.ts`, `standardSchema.ts`, `sse.ts`, `types.ts`, and the `mediaTypes/` and `serializers/` files you need from `@kubb/plugin-client/templates`.
2. Export the `NativeRequest`, `NativeResponse`, and `NativeOptions` types, such as `Request`, `Response`, and `RequestInit` on fetch.
3. Write a `Transport` that sends a `ResolvedRequest` and returns a web `Response`, such as `new Response(bytes, { status, headers })`. A 204, 205, or 304 needs a `null` body, or the constructor throws.
4. Export `createLazyClient((config) => createClientCore({ defaultTransport, ...config }))` as `client`, plus `export * from './core.ts'` and `'./sse.ts'`.
5. Register what the core does not ship: `client.setConfig({ mediaTypes: { 'multipart/form-data': multipartFormData, ...streamMediaTypes }, serializer: { query: serializeQuery, path: serializePath } })`, plus `header` and `cookie` serializers when the spec has those parameters.

### Authenticate

The plugin sends no credentials. Each call passes the operation's requirements as `security`, and your client picks what to send:

| Shape                                        | Meaning                                                           |
| -------------------------------------------- | ----------------------------------------------------------------- |
| No `security` field                          | Public. Skip auth.                                                |
| One entry per requirement                    | Meeting one is enough.                                            |
| An array inside the list                     | Needs all these schemes, such as an API key and a session cookie. |
| `type: 'http'` with `scheme`                 | `'bearer'` or `'basic'`. Other HTTP schemes arrive as `'bearer'`. |
| `type: 'oauth2'` with `flows`, `metadataUrl` | The flow URLs to get a token.                                     |
| `type: 'openIdConnect'` with `url`           | The discovery URL.                                                |

Await the token, so it can come from a secrets store or a refresh call. This sends bearer tokens only:

```typescript [src/client.ts]
let getToken: (() => Promise<string | undefined>) | undefined
export const setAuth = (resolve: typeof getToken) => (getToken = resolve)

// inside send(), after `headers` and before fetch()
const bearer = config.security?.flat().some((auth) => auth.type !== 'apiKey' && auth.scheme !== 'basic')
const token = bearer ? await getToken?.() : undefined
if (token && !headers.has('Authorization')) headers.set('Authorization', `Bearer ${token}`)
```

For request signing, such as AWS SigV4, pass `client: createSignedClient()`.

### Serialize parameters

When a parameter sets `style`, `explode`, `allowReserved`, or `contentType`, the call passes `styles` by location and name, such as `{ query: { tags: { style: 'pipeDelimited', explode: false } } }`. Other parameters use `form` for query and cookie, and `simple` for path and header.

The shared runtime applies every style. A client from scratch applies them itself, or ignores `styles` when the spec uses only defaults. The [plugin-fetch serialization guide](./fetch-serialization.md) shows each style.

### Register it

Point `importPath` at the module, such as `'../../../client'` with `group: { type: 'tag' }`. The query plugins resolve it the same way. Run `npx kubb generate`, then `npx tsc --noEmit`, which reports a missing export or `RequestConfig` field in the generated files.

### Less common cases

#### Cookie parameters with the cookie style

A cookie parameter with the OpenAPI 3.2 `cookie` style passes `styles: { cookie: { session: { style: 'cookie' } } }`. Send its values without percent-encoding. `explode` defaults to `true`, and the shared runtime throws a `TypeError` for a value a cookie cannot carry.

## Notes

- Migration (5.x → 6.0): `toEventStream` / `EventStreamResult` are replaced by a `client.stream` method plus `StreamResult` / `SuccessOf` / `TypedEvent` / `ServerSentEvent` exports; a generated function now calls `apiClient<TResponses, ThrowOnError>(...)` without a cast and imports its types from `../../types/<Operation>` (previously `../../models/<tag>/<Operation>`); `RequestConfig` gains `cookies`, `parseAs`, `contentType`, and `styles`, and `security` entries become `Auth` or an array of `Auth` (6.0.0 CHANGELOG and migrate-to-v6)
- The sketch's `RequestResult` types `data` as `TResponses[keyof TResponses]`, which includes error responses and the raw `{ contentType, data }` definitions, while the client returns only the parsed body. For a correct contract, select the 2xx responses and unwrap the body as in [examples/client.md](../examples/client.md) (`SuccessOf` / `DataOf`).
- The sketch leaves the cookie join as a comment, so without it `cookies` are not sent. Snippet from the earlier official guide (`@kubb/plugin-client@6.7.11`), to put inside `send()` around the `headers` line:

  ```typescript
  const cookie = Object.entries(config.cookies ?? {})
    .filter(([, value]) => value != null)
    .map(([name, value]) => `${name}=${encodeURIComponent(String(value))}`)
    .join('; ')
  // `Headers` matches names in any case, so a caller's `content-type` or `authorization` still wins.
  const headers = new Headers(config.headers as Record<string, string>)
  if (config.body !== undefined && !headers.has('Content-Type')) headers.set('Content-Type', 'application/json')
  // On the server this adds to the caller's cookies. Browsers drop a script-set `Cookie` header and send their own.
  if (cookie) headers.set('Cookie', [headers.get('Cookie'), cookie].filter(Boolean).join('; '))
  ```
- Source: https://kubb.dev/extensions/kubb-labs/plugin-client/guides/write-your-client (`packages/plugin-client/docs/guides/write-your-client.md` of `@kubb/plugin-client@6.9.2`, retrieved 2026-12-26)

## Related

- [client-migrate-to-v6](./client-migrate-to-v6.md)
- [client-calling-operations](./client-calling-operations.md)
- [client-authentication](./client-authentication.md)
- [client-streaming](./client-streaming.md)
- [client-validate-requests-and-responses](./client-validate-requests-and-responses.md)
