# plugin-client: Authentication

## Signature / Usage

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

## Notes

- Migration (5.x → 6.0): generated functions now call `apiClient<TResponses, ThrowOnError>(...)`; a `security` entry is one scheme, or an array of schemes to send together, and `oauth2` / `openIdConnect` entries carry `flows` / `metadataUrl` / `url` (migrate-to-v6 and the 6.0 authentication guide)
- This is separate from the built-in `auth` resolver of `@kubb/plugin-fetch` / `@kubb/plugin-axios`: here you implement authentication in your own client.
- Source: https://kubb.dev/extensions/kubb-labs/plugin-client/guides/write-your-client#authenticate (`packages/plugin-client/docs/guides/write-your-client.md` of `@kubb/plugin-client@6.9.2`, retrieved 2026-12-26)

## Related

- [client-write-your-client](./client-write-your-client.md)
- [client-calling-operations](./client-calling-operations.md)
- [fetch-authentication](./fetch-authentication.md)
- [client-migrate-to-v6](./client-migrate-to-v6.md)
