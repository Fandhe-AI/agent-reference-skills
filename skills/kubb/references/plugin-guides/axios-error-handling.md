# plugin-axios: Error handling

生成クライアントの失敗を扱う。`ResponseError` を catch する、`throwOnError` でエラー結果の返却に切り替える、ネットワーク失敗と 4xx / 5xx を区別する。

## Signature / Usage

### What a call does

`throwOnError` に依存するのは非 2xx 応答のみ:

| 状況 | 結果 |
| --- | --- |
| 2xx 応答 | `data` で resolve |
| 非 2xx 応答 | `ResponseError` を投げる。`throwOnError: false` では `error` と `status` で resolve |
| ボディが schema に合わない（`validator` 有効） | `ValidationError` を投げる |
| JSON メディアタイプで JSON が不正 | `ValidationError` を投げる |
| ネットワーク失敗・DNS 失敗・タイムアウト | native の `AxiosError` で reject |
| `signal` の abort | signal の reason で reject |

`Error` で reject する失敗はすべて [`client.interceptors.error`](https://kubb.dev/extensions/kubb-labs/plugin-axios/guides/configure-requests#add-interceptors) にも届く。reason が `Error` でない abort（`abort('canceled')` など）は届かない。

### Catch a ResponseError

`instanceof` ではなく `ResponseError.is(error)` で絞り込む（各生成パッケージが独自の `ResponseError` クラスを同梱するため）:

```typescript
import { getPetById } from './gen/clients/getPetById'
import { ResponseError } from './gen/.kubb/client'

try {
  const { data } = await getPetById({ path: { petId: 1 } })
} catch (error) {
  if (ResponseError.is(error)) console.error(error.status, error.data) // 404, the parsed error body
}
```

```typescript
class ResponseError extends Error {
  data: TError // the parsed error body
  status: number
  statusText: string
  contentType: string | undefined
  headers: Headers // such as error.headers.get('Retry-After')
  request: AxiosRequestConfig
  response: AxiosResponse
}
```

### Narrow a thrown error by status

`isResponseError<Responses>(error)` は、catch したエラーを 1 つの operation の `ResponseError` に絞り込む。続けて `status` を調べると `data` がその status に宣言されたボディに絞られる。`4xx` のような range キーは個別エントリーを持たない status をカバーし、`default` は残りをカバーする。型引数は実行時に検査されないので `try` は 1 つの operation に絞る:

Adapted (not in the official docs): `GetPetByIdResponses` is only generated with `pluginTs({ operations: 'export' })`; the `@kubb/plugin-ts` 6 default `'inline'` does not emit it.

```typescript
import { isResponseError } from './gen/.kubb/client'
import type { GetPetByIdResponses } from './gen/types/GetPetById'

try {
  await getPetById({ path: { petId: 7 } })
} catch (error) {
  if (isResponseError<GetPetByIdResponses>(error) && error.status === 404) {
    console.error(error.data) // GetPetById404
  }
}
```

`defineConfig` が `output.barrel` を設定している場合、`isResponseError` と `ResponseError` は生成された `./gen/index.ts` からも import できる。

### Return the error instead

`throwOnError: false` を渡すと、文書化された全 status で resolve する。結果は判別共用体（成功は `data`、失敗は `error`）。ボディのない失敗呼び出しは `error` に `{ status, statusText }` を設定する。

`status` の確認で `data` と `error` の両方が絞り込まれる。operation が `default` レスポンス（status は任意の数値になり得る）を宣言している場合は絞り込まれない。

```typescript
const result = await getPetById({ path: { petId: 1 }, throwOnError: false })

if (result.error !== undefined) console.error(result.status, result.error)
else console.info(result.data)
```

### Set the generated default

プラグインの [`throwOnErrorDefault`](https://kubb.dev/extensions/kubb-labs/plugin-axios/options#throwonerrordefault) は、呼び出しが `throwOnError` を省いたときの動作を決める。`client.setConfig({ throwOnError })` は変えない:

```typescript
pluginAxios({ throwOnErrorDefault: false })

const list = await searchPets({ query: { status: 'available' } }) // resolves with an error result
const pet = await getPetById({ path: { petId: 1 }, throwOnError: true }) // throws
```

### Validation failures

[`validator`](https://kubb.dev/extensions/kubb-labs/plugin-axios/options#validator) を有効にすると、schema に合わないボディは `ValidationError`（schema の `issues` を保持）を投げる:

```typescript
import { ValidationError } from './gen/.kubb/standardSchema'

try {
  await getPetById({ path: { petId: 1 } })
} catch (error) {
  if (error instanceof ValidationError) console.error(error.issues) // [{ message, path }]
}
```

`ValidationError` は `ParseError` を置き換える（`ParseError` は非推奨のエイリアスとして export され続けるので `instanceof ParseError` も動く）。`error.name` は `'ValidationError'`。

レスポンスボディ由来の `ValidationError` は `status` / `method` / `direction`（`'response'` または `'error'`）/ `source` も持つ。非 2xx ボディがエラー schema に合わない場合も status が残る:

```typescript
if (error instanceof ValidationError && error.status === 404) return null
```

schema 失敗から復帰するには、呼び出しまたは client に `onValidationError` を渡す。`{ value }` を返すとその値を使い、何も返さなければ `ValidationError` を投げる:

```typescript
client.setConfig({
  onValidationError: (error, { direction, source, value }) => {
    console.warn(direction, source, error.issues)
    return { value }
  },
})
```

不正な JSON はハンドラーに届かない。エラーボディでは返した値が `ResponseError` の `data`（`throwOnError: false` では `error`）になる。`null` / `undefined` / `''` は空のエラーボディと同様に `{ status, statusText }` で resolve する。エラーボディを検査する schema は [Error body validation](https://kubb.dev/extensions/kubb-labs/plugin-axios/guides/serialization#error-body-validation) を参照。

### Turn validation off at runtime

`validator` は生成時に各呼び出しが持つ schema を決める。`validate` は実行時にスキップする（本番やテストの部分的な fixture など）:

```typescript
client.setConfig({ validate: import.meta.env.DEV })
client.setConfig({ validate: { response: false } }) // skip one direction
```

既定は `true`。オブジェクト形式は `false` を設定した方向だけをスキップする: `request`（ボディ）、`params`、`response`、`error`。呼び出し単位の `validate` は client 設定を上書きする。

### Less common cases

- Status ranges: `4xx` のような range キーは個別エントリーを持たない status をカバーし、`default` が残りをカバーする
- Empty error bodies and default responses: ボディのない失敗呼び出しは `error` が `{ status, statusText }`。`default` レスポンスを宣言する operation では `status` の確認で `data` / `error` は絞り込まれない。`returnType: 'full'`（既定）で成功ボディだけ得るには `.unwrap()`（`error` を rejection にする）、`returnType: 'data'` では `.unwrap()` なしの通常の promise を返す
- Where the `throwOnError` default comes from: 生成呼び出しは `client.setConfig({ throwOnError })` を無視し、各関数が呼び出しの `throwOnError`、なければ `throwOnErrorDefault` を渡す。この値は関数の `ThrowOnError` 型パラメーターの既定でもある
- Read headers with `returnType: 'data'`: 成功ボディのみ返るので、`ETag` などを読むには `throwOnError: false` を渡して `result.headers.get('etag')`

## Notes

- `request` は `AxiosRequestConfig`、`response` は `AxiosResponse`（plugin-fetch 版は native の `Request` / `Response`）
- `message` は HTTP メソッドとクエリ文字列を除いた URL を含む（例: `GET https://api.example.com/pets/1 failed with status 404 Not Found`）。`request` と `response` は完全な URL を保つので、エラー全体をログに出す前に伏せる
- 各生成パッケージは独自の `ResponseError` クラスを同梱するため、`instanceof` ではなく `ResponseError.is(error)`（error name を検査）で絞り込む
- `client.setConfig({ throwOnError })` は既定を変えない（各 operation が自身の値を渡すため）。プラグイン側で設定する
- `throwOnError` はサーバーが応答した場合のみ有効。接続断・DNS 失敗・abort は常に reject する。`ResponseError` は非 2xx 応答、`ValidationError`（旧 `ParseError`）はボディの検証失敗または JSON として不正であること、それ以外は通常リクエスト未完了を意味する。これらはすべて `client.interceptors.error` に届く
- 非 2xx レスポンスのエラーボディは、その status の schema、次に `5xx` などの range、次に `default` の順で検査される。schema に合わないエラーボディは（`throwOnError: false` でも）`ResponseError` の代わりに `ValidationError` を投げる。ドキュメントに無い status（ゲートウェイの `502` など）のボディは未検査のまま
- `throwOnError: false` の呼び出しに `.unwrap()` すると同じ `error` が reject になり `try`/`catch` で扱える
- A network error reaches `client.interceptors.error` handlers as the native `AxiosError`
- Migration (5.x → 6.0): `client.interceptors.error` handlers now also receive network errors, aborts, and validation errors, so narrow with `ResponseError.is` before reading `status`; an aborted call rejects with the signal's reason; a failed call without a body reports `{ status, statusText }` as `error`; invalid JSON under a JSON media type throws a `ParseError`; `ResponseError.data` holds the validated body; every result and thrown `ResponseError` carries `headers` (6.0.0 CHANGELOG and migrate-to-v6)
- Migration (6.0.1 → 6.8.4): 6.3.0 で `ParseError` が `ValidationError` に改名（旧名は非推奨エイリアス）された（`onValidationError` は 5.4.0 から）。6.6.0 で JSON Lines の不正レコードは `SyntaxError` ではなく `ValidationError`。6.7.5 の CHANGELOG は `isResponseError` の import 元を `./gen/.kubb/client` から `./gen`（barrel）へ変える例を示すが、6.8.4 の docs はどちらも載せる（Source inconsistency）（`@kubb/plugin-axios` CHANGELOG.md）
- Source: https://kubb.dev/extensions/kubb-labs/plugin-axios/guides/error-handling （`@kubb/plugin-axios@6.8.4`、`kubb-labs/plugins` タグ `@kubb/plugin-axios@6.8.4`（commit `6ad1803`）の `packages/plugin-axios/docs/guides/error-handling.md`、取得日 2026-12-10）

## Related

- [axios-calling-operations](./axios-calling-operations.md)
- [axios-serialization](./axios-serialization.md)
- [axios-interceptors](./axios-interceptors.md)
- [fetch-error-handling](./fetch-error-handling.md)
- [axios-migrate-to-v6](./axios-migrate-to-v6.md)
