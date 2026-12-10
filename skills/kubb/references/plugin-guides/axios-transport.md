# plugin-axios: Transport

実行時に transport を設定して、ネットワーク送信を置き換える。クライアントは引き続き URL 構築・パラメーター serialize・認証解決・結果処理を行う。transport は、解決済みリクエストを受け取り native の axios config / response 付きの web `Response` を返す関数（`@kubb/plugin-fetch` と同じ）。既定は `getAxiosInstance()` 経由で送る `defaultTransport`。`createAxiosTransport(instance)` で任意の axios instance を transport にできる。リクエストヘッダーやレスポンスログには interceptor を使う。

## Signature / Usage

transport は、解決済みリクエストを受け取りボディ未読の web `Response` を返す関数:

```typescript
type Transport = (request: ResolvedRequest) => Promise<Response | TransportResult>

type ResolvedRequest = {
  url: string // built, with the query
  method: string
  headers: Record<string, string> // auth headers included
  body?: RequestBody // already encoded
  signal?: AbortSignal
  credentials?: RequestCredentials
  options?: NativeOptions // AxiosRequestConfig
  stream?: boolean // the call streams the response, so do not buffer the body
  retry?: boolean // the client retries this call, so turn off the library's own retry
}

type TransportResult = { webResponse: Response; request: AxiosRequestConfig; response: AxiosResponse }
```

`TransportResult` を返すと、結果とエラーが持つ native の `request` / `response` を設定できる。plain な `Response` を返した場合、結果とエラーはそれを `response` として持ち、`request` はボディを除く解決済みリクエストから作った `Request`（Node.js の相対 URL など `Request` が URL を解釈できないときは解決済みリクエスト自体）になる。

### Send through a pre-configured instance

`createAxiosTransport(instance)` は任意の axios インスタンスを、その既定値・adapter・interceptor ごと transport にする。timeout・既定ヘッダー・ログ interceptor を持つインスタンスをラップする:

```typescript
import axios from 'axios'
import { client, createAxiosTransport } from './gen/.kubb/client'

const instance = axios.create({
  timeout: 10_000,
  headers: { 'X-Client': 'kubb' },
})

instance.interceptors.response.use((response) => {
  console.info(`${response.config.method?.toUpperCase()} ${response.config.url} -> ${response.status}`)
  return response
})

client.setConfig({ transport: createAxiosTransport(instance) })
```

以降、生成された全関数がこのインスタンス経由で送信し、timeout・headers・axios interceptor が各呼び出しに適用される。`client.interceptors` 経由で登録したハンドラーは transport によらず動き続ける。

### Wrap the default transport

`defaultTransport` は `getAxiosInstance()` が返すインスタンスで送信する。そのインスタンスを設定するか、transport をラップしてトレースや計測を足す:

```typescript
import { client, defaultTransport, getAxiosInstance } from './gen/.kubb/client'

getAxiosInstance().defaults.timeout = 10_000

client.setConfig({
  transport: (request) => withSpan(request, () => defaultTransport(request)),
})
```

### Mock the network in tests

別の client から固定の `Response` を返し、呼び出しまたは query プラグインに渡す:

```typescript
import { createClient } from './gen/.kubb/client'
import { getPetById } from './gen/clients/getPetById'

const testClient = createClient({ transport: async () => Response.json({ id: 1, name: 'Fluffy' }) })

const { data } = await getPetById({ path: { petId: 1 }, client: testClient })
//      ^ { id: 1, name: 'Fluffy' }
```

`createClient()` のインスタンスは、独自の `transport` を渡さない限り作成時に `client` の `transport` をコピーする。後からの `client.setConfig({ transport })` は届かない。どちらにも `transport` が無ければ `getAxiosInstance()` 経由で送る。

## Notes

- Kubb は独自の serialization とステータス処理のため `url` / `method` / `headers` / `data` / `transformRequest` / `transformResponse` / `responseType` / `validateStatus` を設定する。これらのフィールドには触れない。timeout・retry・interceptor はインスタンスに設定する。1 呼び出しだけなら新インスタンスを作らず `options`（`{ timeout }` や `{ onUploadProgress }`）を渡す
- 設定場所: 共有は `client.setConfig({ transport })`、独立インスタンスは `createClient({ transport })`、1 呼び出しだけの上書きは operation に `transport` を渡す
- plugin-fetch では transport は `(request: ResolvedRequest) => Promise<Response | TransportResult>` 関数（別ページ参照）
- Migration (5.x → 6.0): `transport` no longer takes an `AxiosInstance` directly — wrap it with `createAxiosTransport(instance)`, and set defaults on `getAxiosInstance()` in place of `defaultTransport.defaults` (`defaultTransport` is now a function that sends through `getAxiosInstance()`); `validateStatus`, `AxiosTransport`, `InterceptorFn`, and `InterceptorChannel` are removed; a child from `createClient()` now inherits the `transport` of `client` (it used to get its own `axios.create()`); native interceptors for a custom transport go on the instance passed to `createAxiosTransport` (6.0.0 CHANGELOG and migrate-to-v6)
- Source: https://kubb.dev/extensions/kubb-labs/plugin-axios/guides/transport （`@kubb/plugin-axios@6.8.4`、`kubb-labs/plugins` タグ `@kubb/plugin-axios@6.8.4`（commit `6ad1803`）の `packages/plugin-axios/docs/guides/transport.md`、取得日 2026-12-10）。`ResolvedRequest` の `stream` / `retry` は 6.x で追加。`createAxios()`（共有 `client` を引き継がない client）は 6.8.0

## Related

- [axios-interceptors](./axios-interceptors.md)
- [axios-calling-operations](./axios-calling-operations.md)
- [fetch-transport](./fetch-transport.md)
- [axios-migrate-to-v6](./axios-migrate-to-v6.md)
