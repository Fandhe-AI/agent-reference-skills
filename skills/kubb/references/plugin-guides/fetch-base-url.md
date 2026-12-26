# plugin-fetch: Base URL

## Signature / Usage

A call uses the first base URL it finds. The spec's top-level `servers` URL is never used, even with the `server` option of `adapterOas`.

| Order | Source                                                                                                                 |
| ----- | ---------------------------------------------------------------------------------------------------------------------- |
| 1     | `baseURL` on the call.                                                                                                 |
| 2     | The operation's own `servers`, then its path's `servers`. See [Which server a call picks](#which-server-a-call-picks). |
| 3     | The client passed as `client`.                                                                                         |
| 4     | `client.setConfig({ baseURL })`.                                                                                       |
| 5     | The plugin's [`baseURL`](../plugins/plugin-fetch.md#baseurl) option.                   |

Snippet taken from https://kubb.dev/extensions/kubb-labs/plugin-fetch/options#baseurl:

```typescript
pluginFetch({ baseURL: '${process.env.API_URL}' })
```

### Which server a call picks

For an operation or path with its own `servers`, the [`server.index`](../adapters/adapter-oas.md#server) of `adapterOas` picks the entry, else the first. Kubb skips a relative URL such as `/v2`, or one with `{variable}` placeholders, and falls through to the next source.

### Named servers

When an OpenAPI 3.2 server has a `name`, `.kubb/client.ts` exports its URL in `servers`, so `client.setConfig({ baseURL: servers.staging })` picks the one named `staging`.

### Where settings apply

Generated functions send through the shared `client` from `.kubb/client.ts`, unless a call passes its own:

| Scope               | How                         | Effect                                                                                                                                                      |
| ------------------- | --------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Every call          | `client.setConfig({ ... })` | Merges into the shared config. `headers`, `mediaTypes`, and `serializer` merge per key. Header names match case-insensitively, and the later spelling wins. |
| A separate client   | `createClient({ ... })`     | Copies the shared config, without its interceptors.                                                                                                         |
| A standalone client | `createFetch({ ... })`      | Starts from `.kubb/config.ts` only, and sends through the global `fetch`.                                                                                   |
| A child client      | `client.extend({ ... })`    | Follows the shared config and runs the parent's interceptors first.                                                                                         |
| One call            | The same key on the call    | Wins over the client.                                                                                                                                       |

The client takes `baseURL`, `headers`, `auth`, `credentials`, `options`, `transport`, `serializer`, `mediaTypes`, `validate`, `onValidationError`, and `retry`. `headers` is a record, an array of pairs, or a `Headers` instance:

```typescript
client.setConfig({ baseURL: import.meta.env.VITE_API_URL, headers: { 'X-Client': 'web' } })

const tenant = createClient({ baseURL: 'https://tenant.example.com', auth: () => tenantToken })
await getPetById({ path: { petId: 1 }, client: tenant })
```

A child client keeps only its own settings and reads the rest from the parent on each call. A child made at module load still gets the base URL and auth that the app sets later. Its own `setConfig` changes only the child:

```typescript
export const uploads = client.extend({ validate: { response: false } })

// Later, at app startup or after login
client.setConfig({ baseURL: 'https://api.example.com', auth: () => getAccessToken() })

uploads.getConfig().baseURL // 'https://api.example.com'
uploads.setConfig({ headers: { 'X-Upload': '1' } }) // client keeps its own headers
```

## Notes

- A `${...}` interpolation in the plugin `baseURL` option becomes a template literal in the generated code, so it reads the environment at runtime ([plugin options](../plugins/plugin-fetch.md#baseurl)).
- Migration (5.x → 6.0): a `servers` entry on a path or operation is now that operation's default `baseURL`; a `baseURL` on the call still wins (6.0.0 CHANGELOG)
- Source: https://kubb.dev/extensions/kubb-labs/plugin-fetch/guides/configure-requests#set-the-base-url (`packages/plugin-fetch/docs/guides/configure-requests.md` of `@kubb/plugin-fetch@6.10.1`, retrieved 2026-12-26)
- Source: https://kubb.dev/extensions/kubb-labs/plugin-fetch/guides/configure-requests#which-server-a-call-picks (`packages/plugin-fetch/docs/guides/configure-requests.md` of `@kubb/plugin-fetch@6.10.1`, retrieved 2026-12-26)
- Source: https://kubb.dev/extensions/kubb-labs/plugin-fetch/guides/configure-requests#named-servers (`packages/plugin-fetch/docs/guides/configure-requests.md` of `@kubb/plugin-fetch@6.10.1`, retrieved 2026-12-26)
- Source: https://kubb.dev/extensions/kubb-labs/plugin-fetch/guides/configure-requests#where-settings-apply (`packages/plugin-fetch/docs/guides/configure-requests.md` of `@kubb/plugin-fetch@6.10.1`, retrieved 2026-12-26)

## Related

- [fetch-calling-operations](./fetch-calling-operations.md)
- [fetch-authentication](./fetch-authentication.md)
- [fetch-interceptors](./fetch-interceptors.md)
- [axios-base-url](./axios-base-url.md)
- [fetch-migrate-to-v6](./fetch-migrate-to-v6.md)
