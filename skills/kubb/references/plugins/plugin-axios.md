# @kubb/plugin-axios

OpenAPI 仕様から type-safe な Axios クライアントを生成するプラグイン。operation ごとに 1 つの async 関数を生成する（plugin-axios 6.8.4 の docs に準拠）。

## Signature / Usage

### インストール

```bash
npm install --save-dev kubb @kubb/plugin-axios
npm install axios
```

`@kubb/plugin-ts`（または `inferred: true` の `@kubb/plugin-zod`）が必須。`validator` を使う場合は、指定したライブラリのスキーマプラグインが必要: `@kubb/plugin-zod`（`zod` v4）または `@kubb/plugin-valibot`（`valibot` 1.2 以降）。プラグインが無いと生成が失敗する。`axios` 1.20 以降の v1 を利用側アプリに入れる。

### 設定例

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
    pluginAxios({ baseURL: 'https://petstore.swagger.io/v2' }),
  ],
})
```

## Options / Props

| オプション | 型 | デフォルト | 説明 |
|-----------|-----|----------|------|
| `output` | `Output` | `{ path: 'clients', barrel: { type: 'named' } }` | 生成ファイルの出力先（`path` / `mode` / `barrel` / `banner` / `footer`） |
| `group` | `Group` | None | tag / path 単位でのフォルダ分割（`type` / `name`） |
| `baseURL` | `string` | None | 各リクエストに付与するベース URL。省略時は spec の相対パスのみ（トップレベル server URL へのフォールバックなし）。path または operation が独自の `servers` を宣言する場合はその URL を使う |
| `importPath` | `string` | `.kubb/client.ts` | 生成された operation・SDK クラス・query hook が client を import するモジュール（そのまま使われる）。Kubb は `config.ts` を含む `.kubb/` runtime を引き続き書き出す。モジュールは `.kubb/client.ts` の export をすべて export する必要があり、`export *` から始める |
| `throwOnErrorDefault` | `boolean` | `true` | 呼び出しが `throwOnError` を指定しないときに生成関数・SDK メソッドが使う `throwOnError`。`false` で文書化済みエラーレスポンスを値として返す。`override` と `client.setConfig({ throwOnError })` では変更できない。query hook は常に `throwOnError: true` を渡す |
| `validator` | `false \| 'zod' \| 'valibot' \| { request?; params?; response? }` | `false` | `@kubb/plugin-zod` または `@kubb/plugin-valibot` のスキーマでリクエスト・レスポンスを検証する（オブジェクト形式は全パートで 1 つのライブラリ）。不正な値は `ValidationError` を throw |
| `auth` | `{ mode?: 'optional' \| 'required' }` | None（`mode` は `'optional'`） | 生成関数が `auth` を取る方式。`'required'` では security scheme を要求する operation の呼び出しで `auth` が必須になる（`security` なし・`{}` 許可の operation は optional、SDK クラスは constructor で `auth` を取りこの設定を無視する） |
| `sdk` | `{ mode?: 'tag' \| 'flat'; name?: string }` | None | クラスを生成する。`mode: 'tag'`（既定）はタグごとに 1 クラス（`name` を設定すると全タグで 1 つの client を共有する root クラスも生成）、`'flat'` は `name` の単一クラス（`name` 省略時は `sdk.ts` の `Sdk`） |
| `returnType` | `'full' \| 'data'` | `'full'` | 生成呼び出しの戻り値の形。`'full'` は `{ status, data, error, contentType, headers, request, response }`（`headers` はレスポンスの `Headers`）、`'data'` は `throwOnError: true` のとき成功ボディ |
| `include` | `Array<Include>` | None | マッチする operation のみ生成 |
| `exclude` | `Array<Exclude>` | `[]` | マッチする operation をスキップ |
| `override` | `Array<Override>` | `[]` | パターン別にオプションを上書き（`throwOnErrorDefault` を除く） |
| `resolver` | `ResolverInput<ResolverClient>` | `resolverClient` | 生成される名前・ファイルパスのカスタマイズ。共通メンバーに `className(name)`（root / flat / タグなしクラス、例 `PetStore`）・`groupName(name)`（タグクラス、例 `PetClient`）・`propertyName(name)`（root クラス上のタグフィールド、例 `pet`）が加わる。patch の配列は左から右へ `resolverClient` に merge |
| `macros` | `Array<Macro>` | `[]`（ビルトインのクライアント macro の後に実行） | 出力前に AST ノードを書き換え |

## Notes

- `group` を使う場合、`output.mode` は `'directory'` である必要がある（`'file'` との併用はビルドエラー）
- `baseURL` は spec のトップレベル `servers` URL を使わない。`${...}` を含む値をテンプレートリテラルとして出力する（例: `'${process.env.API_URL}'` は実行時に環境変数を読む）。省略時は `client.setConfig({ baseURL })` で実行時に設定できる
- `sdk.mode: 'tag'` は 1 タグ 1 ファイルが必要で、単一ファイル出力では `KUBB_INVALID_PLUGIN_OPTIONS` を throw する。単一ファイルには `mode: 'flat'`
- React/Vue Query・SWR・`@kubb/plugin-mcp` はスタンドアロン関数を呼ぶため、これらを使う場合は `sdk` を未設定にする
- 実行時ファイルが出力ルートの `.kubb/` にコピーされる。クライアントは `.kubb/client.ts` から import する
- 例は adapter に [`integerType: 'number'`](https://kubb.dev/extensions/kubb-labs/adapter-oas/options#integertype) を設定しており、`int64` の id は `number` になる。既定では `bigint` で、呼び出しには `1n` を渡す
- `validator` の `params` は生成された `<operation>PathSchema` / `QuerySchema` / `HeadersSchema` / `CookiesSchema` を通し、schema が返す値を送る（`Date` などの codec パラメーターは wire 形式で送られ、不正なパラメーターはリクエスト前に失敗する）。`auth` が足した値は検証されない。spec が宣言したパラメーターだけが送られ、宣言の無い path / query キーは取り除かれる（宣言するか `params` を外す）。client レベルの `headers` は検証前に呼び出しの `headers` とマージされ、未宣言ヘッダーはそのまま通り、宣言済みヘッダーは大文字小文字を問わず照合される。schema が codec を使う場合は `pluginZod({ inferred: 'codec' })` と組み合わせる
- `sdk` の各クラスは client を読み取り専用の `client` フィールドとして公開する。root クラスの `client` に付けた interceptor は全タグに適用され、タグクラスは既存の client も受け取れる（`new PetClient(api.client)`）。`sdk.name` を設定した root クラスは全タグで 1 つの client を共有する
- Migration (5.x → 6.0): `@kubb/plugin-axios` 6 runs on the shared client core from `@kubb/plugin-client` (see axios-migrate-to-v6): `templates/axios.ts` is gone and `AxiosOptions` is now `NativeOptions`, `client.interceptors` handlers receive the core objects (native handlers go on `getAxiosInstance().interceptors`), an axios instance is wrapped with `createAxiosTransport`, `validateStatus` / `AxiosTransport` / `InterceptorFn` / `InterceptorChannel` are removed, `sdk` tag classes are named like `PetClient` instead of `pet`, a `servers` entry on a path or operation becomes that operation's default `baseURL`, and `returnType: 'plain'` is no longer accepted (6.0.0 / 6.0.1 CHANGELOG)
- Migration (6.0.1 → 6.8.4): 6.1.0 adds the `auth` option (`mode: 'required'`). 6.2.0 accepts `'valibot'` in `validator` (`@kubb/plugin-zod` / `@kubb/plugin-valibot` become optional peer dependencies of `@kubb/plugin-client`; Studio and `kubb add` offer it since 6.8.1). 6.3.0 adds an opt-in `retry` setting on `client.setConfig` and per call (transport errors and 408 / 429 / 500 / 502 / 503 / 504; `POST` and `PATCH` only when `retry.methods` names them), renames `ParseError` to `ValidationError` (`ParseError` stays as a deprecated alias; `error.name` is `'ValidationError'`; it carries `status`, `method`, `direction`, `source`). 6.4.0 lets `resolver` take an array of patches. 6.4.1: a resolver `name` override renames TanStack hooks and msw handlers but no longer their files (named from the `operationId`). 6.5.0 adds `importPath`. 6.6.0: the generated client throws a `TypeError` for a missing path parameter, a `.` / `..` path parameter, or a cookie API key containing a character a cookie cannot carry; `.kubb/core.ts` is split into `core.ts` / `types.ts` / `auth.ts` / `retry.ts` (`.kubb/client.ts` exports the same names); regenerate to get them. 6.7.0 names options types after the plugin (`PluginAxiosOptions` / `PluginFetchOptions`, `ClientResolvedOptions`; `Options` and `ResolvedOptions` are deprecated until v6). 6.7.5: import `isResponseError` and `ResponseError` from the generated index (`./gen`), not `./gen/.kubb/client`. 6.8.0 adds `createFetch` / `createAxios` / `createKy` to `.kubb/client.ts`. 6.8.2: `kubb add` / `kubb init` / `kubb update` install the library the generated code imports (such as `zod`) when `package.json` lacks it. Kubb `^5.27.1` is required since 6.7.1 (source: `@kubb/plugin-axios` CHANGELOG.md)
- v5: `pluginClient({ client: 'axios' })` は `pluginAxios()` に置き換え（migration-guide.md 参照）。旧版の `@beta` タグ配布は不要
- 詳細ガイドは plugin-guides の axios 系ページ（calling-operations / configure-requests 相当の base-url・authentication・interceptors など）を参照
- Source: https://kubb.dev/extensions/kubb-labs/plugin-axios/overview と https://kubb.dev/extensions/kubb-labs/plugin-axios/options（`@kubb/plugin-axios@6.8.4`、`kubb-labs/plugins` タグ `@kubb/plugin-axios@6.8.4`（commit `6ad1803`）の `packages/plugin-axios/docs/{overview,options}.md` と `.d.ts`、取得日 2026-12-10）

## Related

- [@kubb/plugin-fetch](./plugin-fetch.md)
- [@kubb/plugin-ts](./plugin-ts.md)
- [@kubb/plugin-zod](./plugin-zod.md)
- [axios-migrate-to-v6](../plugin-guides/axios-migrate-to-v6.md)
- [axios-calling-operations](../plugin-guides/axios-calling-operations.md) / [axios-base-url](../plugin-guides/axios-base-url.md) / [axios-authentication](../plugin-guides/axios-authentication.md) / [axios-error-handling](../plugin-guides/axios-error-handling.md) / [axios-interceptors](../plugin-guides/axios-interceptors.md) / [axios-serialization](../plugin-guides/axios-serialization.md) / [axios-server-sent-events](../plugin-guides/axios-server-sent-events.md) / [axios-transport](../plugin-guides/axios-transport.md)
