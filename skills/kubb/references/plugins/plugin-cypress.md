# @kubb/plugin-cypress

OpenAPI 仕様から operation ごとの型付き `cy.request()` ヘルパーを生成するプラグイン（plugin-cypress 5.5.12 の docs に準拠）。

各ヘルパーは仕様名どおりの grouped `path` / `query` / `headers` / `body` を取り、`Cypress.Chainable<{Operation}Response>` としてレスポンスボディを返す。

## Signature / Usage

### インストール

```bash
npm install --save-dev @kubb/plugin-cypress
```

`@kubb/plugin-ts` が必要。テストを実行するプロジェクトに `cypress` v15 または v16 を入れる。ヘルパーはグローバルの `Cypress` 名前空間を使うため、生成ファイルを含む tsconfig に `"types": ["cypress"]` を追加する。

### 設定例

```typescript
import { defineConfig } from 'kubb/config'
import { adapterOas } from '@kubb/adapter-oas'
import { pluginTs } from '@kubb/plugin-ts'
import { pluginCypress } from '@kubb/plugin-cypress'

export default defineConfig({
  input: './petStore.yaml',
  output: { path: './src/gen' },
  adapter: adapterOas({ contentType: 'application/json', integerType: 'number' }),
  plugins: [
    pluginTs(),
    pluginCypress({ output: { path: 'cypress', mode: 'directory' } }),
  ],
})
```

```typescript
import { getPetById } from '../../src/gen/cypress/getPetById'

getPetById({ path: { petId: 1 } }).then((pet) => {
  expect(pet.name).to.be.a('string')
})
```

## Options / Props

`paramsType` / `pathParamsType` / `paramsCasing` / `contentType` / `generators` は削除され、`transformers.name` は `resolver` に置き換わった。

| オプション | 型 | デフォルト | 説明 |
|-----------|-----|----------|------|
| `output` | `Output` | `{ path: 'cypress', barrel: { type: 'named' } }` | 出力先（`path` / `mode` / `barrel` / `banner` / `footer`） |
| `group` | `Group` | None | tag / path によるフォルダー分割（`output.mode: 'directory'` 必須） |
| `baseURL` | `string` | None | 各リクエストに付与するベース URL。省略時はホストを付けず spec の相対パスを使い、Cypress 自身の `baseUrl` に対して解決される。ホストは各ヘルパーの URL に埋め込まれる |
| `include` | `Array<Include>` | None | 対象を絞り込む |
| `exclude` | `Array<Exclude>` | `[]` | 対象を除外する |
| `override` | `Array<Override>` | `[]` | パターン単位のオプション上書き |
| `resolver` | `ResolverPatch<ResolverCypress>` | `resolverCypress` | 生成名・ファイルパスのカスタマイズ。独自の名前空間は持たず共通の `name` / `file` / `imports` のみ |
| `macros` | `Array<Macro>` | `[]` | 出力前の AST ノード書き換え |

## Notes

- Petstore の spec はほとんどのレスポンスで JSON と XML を宣言するため、`contentType` で JSON を残す。無いとレスポンスボディは `Pet \| string` 型になる。`petId` のような `int64` は既定のアダプターで `bigint`（例: `1n`）だが、`integerType: 'number'` では `number` になる
- `baseURL` は各ヘルパーのリクエスト URL に Kubb が書き込む値で、実行時の設定は不要。adapter の server URL は使われない（5.5.12 の docs）
- Migration (5.3.1 → 5.5.12): 5.4 系で `resolver` が patch の配列を受け付け、`cypressGenerator` を廃止して `cypressOperation` template を `addTemplate` で登録（出力は同じ）。OpenAPI 文書の文字列（パスのバッククォート・バックスラッシュ・`$` など）は生成コードでテキストのまま残る。コンパイルできなかった実仕様の生成コードを修正。Kubb `^5.27.1` が必要（`@kubb/plugin-cypress` CHANGELOG.md）
- Source: https://kubb.dev/extensions/kubb-labs/plugin-cypress/overview と https://kubb.dev/extensions/kubb-labs/plugin-cypress/options （`@kubb/plugin-cypress@5.5.12`、`kubb-labs/plugins` タグ `@kubb/plugin-cypress@5.5.12`（commit `6ad1803`）の `packages/plugin-cypress/docs/{overview,options}.md` と `.d.ts`、取得日 2026-12-10）
- Migration (v4 → v5): リクエストヘルパーは grouped `*Options` の後に変更なしの `Partial<Cypress.RequestOptions>` を取る。`dataReturnType` は削除され、ヘルパーはボディを `Cypress.Chainable<T>` として返す。HTTP メソッドは大文字、import は `*Options` / `*Response` 名。`baseURL` / `exclude` / `include` / `override` の形は変わらない。validator オプションは無い

## Related

- [@kubb/plugin-ts](./plugin-ts.md)
