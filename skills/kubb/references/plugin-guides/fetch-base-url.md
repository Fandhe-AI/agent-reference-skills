# plugin-fetch: Base URL

`baseURL` をクライアントプラグインまたは生成クライアントに設定する。設定の適用範囲（全呼び出し / 別 client / 呼び出し単位）と、呼び出しが使う base URL の優先順位、operation 単位の `servers`、名前付き server を扱う。

## Signature / Usage

### Where settings apply

Every generated function sends through the shared `client` from `.kubb/client.ts`, unless a call passes its own:

| Scope               | How                         | Effect                                                                                                      |
| ------------------- | --------------------------- | ----------------------------------------------------------------------------------------------------------- |
| Every call          | `client.setConfig({ ... })` | Merges into the shared config. `headers`, `mediaTypes`, and `serializer` merge per key.                     |
| A separate client   | `createClient({ ... })`     | Copies the shared config at creation, without its interceptors.                                             |
| A standalone client | `createFetch({ ... })`      | Starts from `.kubb/config.ts` and sends through the global `fetch`. Takes nothing from the shared `client`. |
| A child client      | `client.extend({ ... })`    | Copies the shared config and runs the parent's interceptors first.                                          |
| One call            | The same key on the call    | Wins over the client for that call.                                                                         |

The client takes `baseURL`, `headers`, `auth`, `credentials`, `options`, `transport`, `serializer`, `mediaTypes`, `validate`, `onValidationError`, and `retry`. `headers` is a record, an array of pairs, or a `Headers` instance:

```typescript
import { client, createClient } from './gen/.kubb/client'
import { getPetById } from './gen/clients/getPetById'

client.setConfig({ baseURL: import.meta.env.VITE_API_URL, headers: { 'X-Client': 'web' } })

const tenant = createClient({ baseURL: 'https://tenant.example.com', auth: () => tenantToken })
await getPetById({ path: { petId: 1 }, client: tenant })

await getPetById({ path: { petId: 1 }, baseURL: 'http://localhost:3000' })
```

### Set the base URL

A call uses the first base URL it finds:

| Order | Source                                                                                               |
| ----- | ---------------------------------------------------------------------------------------------------- |
| 1     | `baseURL` on the call.                                                                               |
| 2     | The operation's own `servers`, then its path's `servers`.                                            |
| 3     | The client passed as `client`.                                                                       |
| 4     | `client.setConfig({ baseURL })`.                                                                     |
| 5     | The plugin's [`baseURL`](https://kubb.dev/extensions/kubb-labs/plugin-fetch/options#baseurl) option. |

> [!NOTE]
> The spec's top-level `servers` URL is never used, even with the `server` option of `adapterOas`.

See [Which server a call picks](#which-server-a-call-picks) and [Named servers](#named-servers).

### Which server a call picks

When an operation or path has its own `servers`, the [`server.index`](https://kubb.dev/extensions/kubb-labs/adapter-oas/options#server) of `adapterOas` picks the entry. Without `server.index`, Kubb uses the first one. Kubb skips a relative URL such as `/v2`, or one with `{variable}` placeholders, so the call uses the next source in [Set the base URL](#set-the-base-url).

The plugin's [`baseURL`](https://kubb.dev/extensions/kubb-labs/plugin-fetch/options#baseurl) option is written into `.kubb/config.ts`, which `.kubb/client.ts` passes to `setConfig`.

### Named servers

When an OpenAPI 3.2 server has a `name`, `.kubb/client.ts` exports its URL in `servers`:

```yaml
# petStore.yaml
servers:
  - url: https://api.example.com
    name: production
  - url: https://staging.example.com
    name: staging
```

```typescript
// src/api.ts
import { client, servers } from './gen/.kubb/client'

client.setConfig({ baseURL: servers.staging })
```

## Notes

- 公式は旧 `base-url` ガイドを `configure-requests` に統合した（kubb.dev の `/plugin-fetch/guides/base-url` は `configure-requests#set-the-base-url` へ 301 リダイレクトする）。本スキルは既存リンクを保つため、`configure-requests` の「Where settings apply」「Set the base URL」「Which server a call picks」「Named servers」をこのページに置き、認証・interceptors・retry は [fetch-authentication](./fetch-authentication.md) / [fetch-interceptors](./fetch-interceptors.md) に分けている。3 ページの元の冒頭文は "Set the base URL, credentials, shared headers, and interceptors on the generated Fetch client, for every call or for one."
- 優先順位（先に見つかったものを使う）: 1. 呼び出し時の `baseURL`、2. operation 自身の `servers`、次に path の `servers`、3. `client` として渡したクライアント、4. `client.setConfig({ baseURL })`、5. プラグインの `baseURL` オプション。6.0.1 のガイドは operation の `servers` と path の `servers` を別々の順位に数えていた
- プラグインの `baseURL` オプションに `${...}` 補間を含めると template literal になり、実行時に環境変数を読む（[`baseURL`](https://kubb.dev/extensions/kubb-labs/plugin-fetch/options#baseurl) オプションの説明）
- 6.8.0 で `createFetch` / `createAxios` / `createKy` が `.kubb/client.ts` に追加された。`createFetch({ ... })` は `.kubb/config.ts` から始まり共有 `client` から何も引き継がない（`@kubb/plugin-fetch` 6.8.0 CHANGELOG）
- Migration (5.x → 6.0): a `servers` entry on a path or operation is now that operation's default `baseURL`; a `baseURL` on the call still wins (6.0.0 CHANGELOG)
- Source: https://kubb.dev/extensions/kubb-labs/plugin-fetch/guides/configure-requests#set-the-base-url (text of the `@kubb/plugin-fetch@6.8.4` tag, `packages/plugin-fetch/docs/guides/configure-requests.md`; the live kubb.dev page was ahead of the tag when retrieved 2026-12-10)

## Related

- [fetch-calling-operations](./fetch-calling-operations.md)
- [fetch-authentication](./fetch-authentication.md)
- [fetch-interceptors](./fetch-interceptors.md)
- [axios-base-url](./axios-base-url.md)
- [fetch-migrate-to-v6](./fetch-migrate-to-v6.md)
