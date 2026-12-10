# @kubb/plugin-client

OpenAPI 仕様の各 operation を、自分で書いた client モジュールを呼ぶ型付き関数へ変換するプラグイン。生成コードは Fetch / axios / Kubb ランタイムに依存しない。

## Signature / Usage

### セットアップ

- 必須の `importPath` に自作 client モジュールを指定する。モジュールはジェネリックな `client` と、`Options` / `RequestResult` 型を export する必要がある。仕様に server-sent event または JSON Lines の operation がある場合は、`client` に `stream` メソッドも必要で、`StreamResult` / `SuccessOf` / `TypedEvent` / `ServerSentEvent` 型も export する
- operation の型として `@kubb/plugin-ts`、または `inferred: true` の `@kubb/plugin-zod` を追加する
- `validator` を設定する場合は、指定したライブラリのスキーマプラグインを追加する: `@kubb/plugin-zod`（`zod` v4）または `@kubb/plugin-valibot`（`valibot` 1.2 以降）。プラグインが無いと生成が失敗する。両方とも optional peer dependency なので、`validator` が指す方を自分でインストールする

各関数は `path` / `query` / `headers` / `cookies` / `body` をグループ化したパラメータを受け取り、operation の認証要件を `security` として client に渡す。個別の呼び出しで `client` を渡せば既定の client を置き換えられる。query 系プラグインと `@kubb/plugin-mcp` は生成された関数を呼べる。既製の client が必要なら `@kubb/plugin-fetch` / `@kubb/plugin-axios` / `@kubb/plugin-ky` を使う。

### 設定例

```typescript [kubb.config.ts]
import { defineConfig } from 'kubb/config'
import { adapterOas } from '@kubb/adapter-oas'
import { pluginTs } from '@kubb/plugin-ts'
import { pluginClient } from '@kubb/plugin-client'

export default defineConfig({
  input: './petStore.yaml',
  output: { path: './src/gen' },
  adapter: adapterOas({ integerType: 'number' }),
  plugins: [
    pluginTs(),
    pluginClient({
      output: { path: 'clients', mode: 'directory', barrel: { type: 'named' } },
      group: { type: 'tag' },
      // resolved from each generated file: src/gen/clients/<tag>/ to src/client.ts
      importPath: '../../../client',
    }),
  ],
})
```

## Options / Props

| Option | Purpose | Default |
|--------|---------|---------|
| `importPath` | 自作 client モジュールの import specifier（`string`） | Required |
| `output` | 出力先: `path` / `mode` / `barrel` / `banner` / `footer` | `{ path: 'clients', barrel: { type: 'named' } }` |
| `group` | tag または path 単位で分割: `type` / `name` | None |
| `throwOnErrorDefault` | client に渡す `throwOnError` の既定値（`boolean`） | `true` |
| `validator` | Zod または Valibot のスキーマを client に渡す（`false \| 'zod' \| 'valibot' \| { request?; params?; response? }`。オブジェクト形式は全スロットで 1 つのライブラリ） | `false` |
| `auth` | 生成関数が `auth` オプションを取る方式（`{ mode?: 'optional' \| 'required' }`） | None（`mode` は `'optional'`） |
| `returnType` | 生成された operation が resolve する値の形（`'plain' \| 'full' \| 'data'`） | `'plain'` |
| `include` | マッチする operation のみ残す | None |
| `exclude` | マッチする operation をスキップ | `[]` |
| `override` | パターン別にオプションを上書き（`returnType` と `throwOnErrorDefault` を除く） | `[]` |
| `resolver` | 生成される名前・ファイルパスのカスタマイズ（1 つの patch または patch の配列） | `resolverClient` |
| `macros` | 出力前に AST ノードを書き換え | `[]`（組み込み client マクロの後に実行） |

### importPath

生成される全 import にそのまま書き込まれるため、生成ファイルから解決できる必要がある。相対パス・パッケージ名・エイリアスのいずれも可。

```typescript
pluginClient({ importPath: '../../../client' }) // relative to src/gen/clients/<tag>/
pluginClient({ importPath: '@my-org/api-client' }) // a package
```

`group: { type: 'tag' }` かつ `output.path: 'clients'` の場合、生成ファイルは `src/gen/clients/<tag>/` に置かれるため `../../../client` が `src/client.ts` を指す。`group` なしなら `../../client`。

### throwOnErrorDefault

生成される全関数が client に渡す `throwOnError` フィールドの既定値。呼び出し側で `throwOnError` を指定した場合はそちらが優先される。フラグの意味は client 実装が決める（公式 example client は `true` で非 2xx を throw、`false` でエラーを値として返す）。プラグイン全体の設定のため `override` では設定できない。

### validator

`@kubb/plugin-zod` の Zod スキーマ、または `@kubb/plugin-valibot` の Valibot スキーマを `config.validator` として client に渡す。プラグイン自身はスキーマを実行せず、client が `config.validator` を読んで実行する。

- `false`: 何も渡さない（既定）
- `'zod'`: `@kubb/plugin-zod` の response と error のスキーマを渡す
- `'valibot'`: `@kubb/plugin-valibot` の response と error のスキーマを渡す
- `{ request?, params?, response? }`: スロットごとに opt-in し、全スロットで `'zod'` か `'valibot'` のどちらか 1 つのライブラリを使う。`request` はリクエストボディの schema、`params` は path / query / header / cookie パラメーターの schema、`response` は response と error の schema を渡す

`validator` を設定する場合は、`'zod'` なら `pluginZod()`、`'valibot'` なら `pluginValibot()` を plugins に追加すること（無いとエラーで生成が止まる）。`params: 'zod'` では生成された呼び出しが `importPath` のモジュールから `toHeadersStandardSchema` も import するので、そのモジュールが export する必要がある。

### returnType

生成された operation が resolve する値の形。プラグイン全体の設定のため `override` では設定できない。

- `'plain'`（既定）: `client` が返すものをそのまま返す
- `'full'`: 呼び出しを `withUnwrap` で包み、呼び出し側が `await` するか `.unwrap()` を呼べるようにする。モジュールは `withUnwrap` / `resolveThrowOnError` / `Unwrappable` 型を export する必要がある
- `'data'`: 呼び出しを `unwrapResult` に通す。`throwOnError` が `true` のときは本文へ、`false` のときは完全な結果へ resolve する。モジュールは `unwrapResult` / `resolveThrowOnError` / `UnwrappedResult` 型を export する必要がある

`@kubb/plugin-client/templates/core.ts` からこれらのヘルパーを再 export できる。

```typescript
pluginClient({ importPath: '../../client', returnType: 'full' })
// const pet = await getPetById({ path: { petId: 1 } }).unwrap()
// with integerType: 'number' on the adapter
```

### auth

生成関数が `auth` オプションを取る方式。

- `mode: 'optional'`（既定）: すべての生成関数が `auth` を optional オプションとして取る。部分的な config を渡す query-hook 系プラグインと併用する場合に使う
- `mode: 'required'`: operation が security scheme を要求する関数は `auth` を必須オプションとして取り、渡し忘れるとコンパイルエラーになる。`security` を持たない operation や `{}`（匿名アクセス）を許す operation は optional のまま。`mode: 'required'` では自作モジュールの `Options` 型に `auth` キーが必要で、必須の型を決める

```typescript
// with pluginClient({ importPath: '../client', auth: { mode: 'required' } })
await addPet({ body, auth: () => getToken() })
await addPet({ body }) // Type error: `auth` is missing
```

## Notes

- 既製の client が必要なら `@kubb/plugin-fetch` または `@kubb/plugin-axios` を使う。query 系プラグインと `@kubb/plugin-mcp` も本プラグインと併用でき、その場合 hooks / handlers が自作 client モジュールを呼ぶ
- `include` / `exclude` / `override` / `resolver` / `macros` / `output` / `group` の共通オプション詳細は公式の Shared plugin options を参照
- 例は adapter に [`integerType: 'number'`](https://kubb.dev/extensions/kubb-labs/adapter-oas/options#integertype) を設定しており、`int64` の id は `number` になる。既定では `bigint`
- Migration (5.x → 6.0): a generated function now calls `client<TResponses, ThrowOnError>(config)` and streams through `client.stream` (so `toEventStream` and `EventStreamResult` are no longer exported by your client); `RequestConfig` gains `contentType`, `parseAs`, `eventShape`, `cookies`, and `styles`; `returnType` is new and defaults to `'plain'`; status ranges are written in lower case (`ListPetsStatus4xx`); with `group: { type: 'tag' }` a tag whose OpenAPI 3.2 `parent` is `store` writes to `store/payment/`, so one relative `importPath` cannot serve both depths (pass `group.name` or use a package name or alias) (6.0.0 CHANGELOG; client-migrate-to-v6)
- Migration (6.0.1 → 6.7.11): `auth` option added in 6.1.0 (`mode: 'required'`). `validator` accepts `'valibot'` since 6.2.0 (Studio and `kubb add` offer it since 6.7.8). 6.3.0: opt-in `retry` setting on `client.setConfig` and per call (transport errors and 408 / 429 / 500 / 502 / 503 / 504; `POST` and `PATCH` only when `retry.methods` names them), and `ParseError` is renamed `ValidationError` (`ParseError` stays as a deprecated alias; `error.name` is now `'ValidationError'`; it also keeps `status`, `method`, `direction`, `source`). 6.6.0: the generated client throws a `TypeError` for a missing path parameter, a `.` / `..` path parameter, or a cookie API key with a character a cookie cannot carry; `.kubb/core.ts` is split into `core.ts` / `types.ts` / `auth.ts` / `retry.ts` (`.kubb/client.ts` exports the same names). 6.7.5: import `isResponseError` and `ResponseError` from the generated index (`./gen`) instead of `./gen/.kubb/client`. 6.7.7: the generated `.kubb/client.ts` adds `createFetch` / `createAxios` / `createKy`. 6.7.0: options types are named after the plugin (`PluginClientOptions`, `PluginClientResolvedOptions`; `Options` and `ResolvedOptions` are deprecated until v6). Kubb `^5.27.1` is required since 6.7.1 (source: `@kubb/plugin-client` CHANGELOG.md)
- Source: https://kubb.dev/extensions/kubb-labs/plugin-client/overview と https://kubb.dev/extensions/kubb-labs/plugin-client/options（`@kubb/plugin-client@6.7.11`、`kubb-labs/plugins` タグ `@kubb/plugin-client@6.7.11`（commit `6ad1803`）の `packages/plugin-client/docs/{overview,options}.md` と `.d.ts`、取得日 2026-12-10）

## Related

- [@kubb/plugin-fetch](./plugin-fetch.md)
- [@kubb/plugin-axios](./plugin-axios.md)
- [@kubb/plugin-ts](./plugin-ts.md)
- [@kubb/plugin-zod](./plugin-zod.md)
- [client-migrate-to-v6](../plugin-guides/client-migrate-to-v6.md) / [client-write-your-client](../plugin-guides/client-write-your-client.md) / [client-calling-operations](../plugin-guides/client-calling-operations.md) / [client-authentication](../plugin-guides/client-authentication.md)（6.0.4 で write-your-client に統合） / [client-validate-requests-and-responses](../plugin-guides/client-validate-requests-and-responses.md)
