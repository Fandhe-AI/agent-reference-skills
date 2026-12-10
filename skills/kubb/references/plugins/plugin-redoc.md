# @kubb/plugin-redoc

OpenAPI 仕様を Redoc で文書化する単一 HTML ページを生成するプラグイン（plugin-redoc 5.2.19 の docs に準拠）。

仕様全体がページに埋め込まれるため、ビルド不要で任意の静的ホストに公開できる。表示にはネットワークが必要（jsDelivr から SRI ハッシュ検証付きの固定 Redoc バンドル、Google Fonts からフォントを読み込む）。

## Signature / Usage

### インストール

```bash
npm install --save-dev @kubb/plugin-redoc
```

他のプラグイン・パッケージは不要。仕様は既定の OpenAPI アダプター `adapterOas` 経由で読まれ、OpenAPI 3 / Swagger 2 の文書を返す他のアダプターからも読める（5.2.19 以降。それ以前は `adapterOas` のみ）。

### 設定例

```typescript
import { defineConfig } from 'kubb/config'
import { pluginRedoc } from '@kubb/plugin-redoc'

export default defineConfig({
  input: './petStore.yaml',
  output: { path: './src/gen' },
  plugins: [
    pluginRedoc({ output: { path: 'docs.html' } }),
  ],
})
```

`src/gen/docs.html` に 1 ファイルが書き出される。

## Options / Props

`pluginRedoc()` のオプションは `output` のみ。[共通プラグインオプション](https://kubb.dev/docs/5.x/reference/plugin-options)は受け付けない。

| オプション | 型 | デフォルト | 説明 |
|-----------|-----|----------|------|
| `output` | `{ path: string }` | `{ path: 'docs.html' }` | 生成される Redoc HTML ファイルの出力先 |
| `output.path` | `string` | `'docs.html'` | HTML のファイルパス。グローバル `output.path` からの相対。多くのプラグインと異なりディレクトリではなく単一ファイルを指す。`.html` で終えること（無いと拡張子なしの正確なパスに書かれる） |

## Notes

- `output.path` はグローバル `output.path` に対して解決される（上の例では `src/gen/docs.html`）。旧版の例のようにルートからの `./docs/index.html` ではない
- Migration (5.2.2 → 5.2.19): ページは `<!DOCTYPE html>` で始まり（quirks mode を避ける）、ファイル名は `output.path` に従う。OpenAPI 文書は `adapterOas` 以外のアダプターからも読める（文書が OpenAPI 3 / Swagger 2 でなければ `KUBB_ADAPTER_REQUIRED` で失敗する点は同じ）。`@kubb/adapter-oas` は peer dependency ではなくなった（`@kubb/plugin-redoc` CHANGELOG.md）
- Source: https://kubb.dev/extensions/kubb-labs/plugin-redoc/options （`@kubb/plugin-redoc@5.2.19`、`kubb-labs/plugins` タグ `@kubb/plugin-redoc@5.2.19`（commit `6ad1803`）の `packages/plugin-redoc/docs/options.md`、取得日 2026-12-10）。`output.path` は拡張子 `.html` で終える（無いと拡張子なしのファイルになる）

## Related

- [@kubb/plugin-ts](./plugin-ts.md)
- [adapter-oas](../adapters/adapter-oas.md)
