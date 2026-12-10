# Big Projects

Source: https://biomejs.dev/configuration/big-projects

## モノレポでの Biome 設定

大規模プロジェクトやモノレポで Biome を効果的に設定する方法。

## 複数の設定ファイル

Biome は最も近い `biome.json` を使う。実行したフォルダから親フォルダへ辿って最初に見つかったものが対象。プロジェクトやフォルダごとに別の設定を適用できる。例えば `app/backend/biome.json` と `app/frontend/biome.json` があり、`app/frontend/legacy-app` / `app/frontend/new-app` は設定を持たない場合、`app/backend` で実行すると前者を、`legacy-app` / `new-app` で実行すると `app/frontend/biome.json` を使う。

## ルート設定

プロジェクト直下に `biome.json` を配置する。全パッケージ共通の設定（例: linter の `preset: "recommended"`、formatter の `lineWidth: 120` / `indentStyle: "space"` / `indentWidth: 4`）を記述する。ネスト設定がこの設定に従うかは各ネスト設定が選ぶ。

## ネスト設定

各パッケージに独自の `biome.json` を配置し、ルート設定を継承する。

```json
{
  "root": false,
  "extends": "//"
}
```

- `"root": false` -- このファイルがルート設定ではないことを示す（ネスト設定では必須）
- `"extends": "//"` -- ルート設定（ネスト設定の場所によらずプロジェクトのルートの biome.json）を継承する。`"//"` を使うとき `"root": false` は暗黙のため省略できる

例: `packages/logger` は `noConsole` を off に、`packages/generate` は生成ファイルなので formatter を無効にする:

```json
{
  "root": false,
  "extends": "//",
  "linter": {
    "rules": {
      "suspicious": {
        "noConsole": "off"
      }
    }
  }
}
```

ルートまたは各パッケージのどこから `biome` を実行しても、両方の設定ファイルの設定が適用される。

ベンダリングしたフォルダや Git サブモジュールに `"root": false` を持たない別の Biome プロジェクトがある場合、Biome はそのネスト設定を見つけ得る。その場合は `files.includes` でネストしたプロジェクトごと無視する。
## 独立設定

`extends` を省略すると、ルート設定を継承せず完全に独立した設定になる（例: 別チームが別の規約で保守する `packages/analytics` は `{ "root": false, "formatter": { "lineWidth": 100 } }`）。

## 共有設定

`extends` は設定を複数ファイルに分割して共有する仕組み。`"extends": "//"` はネスト設定からルート設定を継承するショートカットで、それ以外は配列でほかの設定へのパスを指定する。エントリは `biome.json` のパス基準で解決され、列挙順に処理され後のファイルが前を上書きする。`extends` されたファイルがさらに `extends` してもよい。共有設定内の相対パスは、共有ファイルではなくそれを `extends` した設定のあるディレクトリ基準で解決される（プラグインのパスも既定で同様）。共有設定に同梱されたプラグインの読み込みは `linter/plugins.md`。

### 相対パスで共有

```json
{
  "extends": ["./common.json"]
}
```

### NPM パッケージで共有

```json
{
  "extends": ["@org/shared-configs/biome"]
}
```

NPM パッケージ側の `package.json` で exports を設定する:

```json
{
  "exports": {
    "./biome": "./biome.json"
  }
}
```

2.6 以降は `biome-manifest.json` による配布が推奨される（`publish-packages.md`）。上記の `exports` 直接指定は 2.6 より前の Biome をサポートする場合の方法。

### `common.json` を `backend/` と `frontend/` で共有する例

`common.json` を repo ルートに置き、各 `biome.json` が `{ "extends": ["../common.json"] }` で継承する。`common.json` の内容（`files.includes: ["src/**/*.js", "test/**/*.js"]`、`linter.includes: ["**", "!test/**"]`）は `frontend/` から実行すると `frontend/src` と `frontend/test` を format し、`frontend/src` のみ lint する（パスは `biome.json` のあるフォルダ基準で解釈される）。この構成では両方がルート設定で、`--config-path` で一方を指さない限り repo ルートからは実行できない。

## Notes

- 公式の `/guides/big-projects` は `/configuration/big-projects` へ移動した（ページ名は「Use in big projects」）。2.6 で共有設定の npm 配布は `/guides/publish-packages`（`publish-packages.md`）に分離された
- Source: https://biomejs.dev/configuration/big-projects/ (website commit 7e55b3de, 2.6.10, 取得 2026-12-10)
