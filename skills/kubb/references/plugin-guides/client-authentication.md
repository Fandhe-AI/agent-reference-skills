# plugin-client: Authentication

Authentication lives inside your own `client`. `@kubb/plugin-client` sends no credentials: each operation tells the client which schemes it needs, and the client decides what to do.

## Signature / Usage

Each generated function passes the operation's security schemes from the spec as `security`:

```typescript
apiClient<GetPetByIdResponses, ThrowOnError>({
  method: 'GET',
  url: '/pet/{petId}',
  security: [{ type: 'apiKey', name: 'api_key', in: 'header' }, { type: 'oauth2' }],
  ...config,
})
```

Each entry is one security requirement, and satisfying any one of them is enough. A requirement that needs several schemes at once, such as an API key plus a session cookie, is an array, and the client sends all of them: `security: [[{ type: 'apiKey', name: 'api_key', in: 'header' }, { type: 'apiKey', name: 'sid', in: 'cookie' }]]`.

An `oauth2` entry carries `flows` with URLs, and `metadataUrl` when the spec sets `oauth2MetadataUrl`. An `openIdConnect` entry carries the discovery `url`. The client can run the flow with these (for example the OpenAPI 3.2 `deviceAuthorization` flow) and send the result as a bearer token:

```typescript
security: [{ type: 'oauth2', flows: { deviceAuthorization: { deviceAuthorizationUrl: 'https://auth.example.com/device', tokenUrl: 'https://auth.example.com/token' } }, scopes: ['read'] }]
```

The shape of `security`:

| Shape | Meaning |
| --- | --- |
| No `security` field | The operation is public. Skip authentication |
| One entry per requirement | Satisfying any one requirement is enough |
| An array inside the list | One requirement needs all of its schemes (such as an API key plus a session cookie). Send all of them |
| `type: 'http'` with `scheme` | `'bearer'` or `'basic'`. Other HTTP schemes arrive as `'bearer'` |
| `type: 'oauth2'` with `flows` / `metadataUrl` | Flow URLs for obtaining a token |
| `type: 'openIdConnect'` with `url` | The discovery URL |

Await the token before the request. It can come from a secrets store or a refresh call. Adapted (not in the official docs): the `send()` in client-write-your-client passes a plain object to `fetch`, so the example builds a `Headers` object first and passes it (with the cookie) to `fetch`:

```typescript
// src/client.ts
type GetToken = () => Promise<string | undefined>

let getToken: GetToken | undefined

export function setAuth(resolve: GetToken) {
  getToken = resolve
}

const headers = new Headers(config.headers as Record<string, string>)
if (cookie) headers.set('Cookie', cookie)
const bearer = config.security?.flat().some((auth) => auth.type !== 'apiKey' && auth.scheme !== 'basic')
const token = bearer ? await getToken?.() : undefined
if (token && !headers.has('Authorization')) headers.set('Authorization', `Bearer ${token}`)

const response = await fetch(url, {
  method: config.method,
  headers,
  body: config.body === undefined ? undefined : JSON.stringify(config.body),
  signal: config.signal,
})
```

```typescript
// src/index.ts
import { setAuth } from './client'

setAuth(async () => readTokenFromSecretsStore())
```

For signing (such as AWS SigV4), pass a different `client` to the call:

```typescript
await getPetById({ path: { petId: 1 }, client: createSignedClient() })
```

## Notes

- An operation without security requirements gets no `security` field. This marks a public endpoint where authentication is skipped
- The examples set [`integerType: 'number'`](https://kubb.dev/extensions/kubb-labs/adapter-oas/options#integertype) on the adapter, so `int64` ids such as `petId` become `number`. The default is `bigint`, and calls then pass `1n`
- Migration (5.x → 6.0): generated functions now call `apiClient<TResponses, ThrowOnError>(...)`; a `security` entry is one scheme, or an array of schemes to send together, and `oauth2` / `openIdConnect` entries carry `flows` / `metadataUrl` / `url` (migrate-to-v6 and the 6.0 authentication guide)
- A client passed to a call replaces the default for that call only
- This is separate from the built-in `auth` resolver of plugin-fetch / plugin-axios (here you implement it in your own client)
- The official `authentication` page was merged into the Authenticate section of `write-your-client` in 6.0.4 (`@kubb/plugin-client` CHANGELOG.md). The `createSignedClient` import is also absent from the official example (undefined, as in the source)
- Adapted (not in the official docs): the bearer-token snippet defines `headers` as a `Headers` object and passes it to `fetch`, because the `send()` in client-write-your-client builds the headers as a plain object literal and defines no `headers` variable
- Source: https://kubb.dev/extensions/kubb-labs/plugin-client/guides/write-your-client#authenticate (`@kubb/plugin-client@6.7.11`, `packages/plugin-client/docs/guides/write-your-client.md` at tag `@kubb/plugin-client@6.7.11` (commit `6ad1803`) of `kubb-labs/plugins`, retrieved 2026-12-10)

## Related

- [client-write-your-client](./client-write-your-client.md)
- [client-calling-operations](./client-calling-operations.md)
- [fetch-authentication](./fetch-authentication.md)
- [client-migrate-to-v6](./client-migrate-to-v6.md)
