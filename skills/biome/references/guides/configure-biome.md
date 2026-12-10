# Configure Biome

Source: https://biomejs.dev/configuration/configure-biome

## 設定ファイル

- ファイル名: `biome.json` または `biome.jsonc`
- 配置場所: プロジェクトルート（package.json の隣）

## 3つのツール

Biome は以下の3つのツールを中心に構成される:

1. **Formatter** -- コードフォーマッター
2. **Linter** -- 静的解析
3. **Assist** -- インポート整理などの補助機能

## 基本構造

```json
{
  "$schema": "https://biomejs.dev/schemas/2.6.10/schema.json",
  "formatter": { "enabled": true },
  "linter": { "enabled": true }
}
```

## 言語別設定

`<language>.<tool>` パターンで言語ごとにツールの挙動を制御できる。

```json
{
  "javascript": {
    "formatter": {
      "quoteStyle": "single"
    }
  }
}
```

3 ツールは既定で全て有効。`<tool>.enabled` で個別に無効化できる。複数言語共通のオプションはツール直下、言語固有は `<language>.<tool>` に置き、言語側で共通オプションを上書きできる（TypeScript / JSX / TSX も `javascript`）。言語側でツールを無効にすることもできる（例: `json.formatter.enabled`。例は `formatter/introduction.md`「Configure the formatter」）。

## ファイル探索順序

サポートする設定ファイル名（優先順）: `biome.json` → `biome.jsonc` → `.biome.json` → `.biome.jsonc`

Biome は設定ファイルを以下の順序で探索する:

1. カレントディレクトリ（CLI は実行ディレクトリ、エディタはプロジェクトルート）
2. 親フォルダ（再帰的に上方向へ）
3. ホームディレクトリ（Linux: `$XDG_CONFIG_HOME` または `$HOME/.config/biome`、macOS: `/Users/$USER/Library/Application Support/biome`、Windows: `C:\Users\$USER\AppData\Roaming\biome\config`）

見つからなければ既定設定を使う。ネストした `biome.json` もサポート（`big-projects.md` 参照）。設定内のパス・グロブは設定ファイルのあるフォルダ基準。別の設定が `extends` した場合は、extends した側の設定ファイルのあるフォルダ基準になる。プラグインはこの規則から外れる指定ができる（`plugins.md` の「Load a plugin from a shared configuration」）。

ファイル構成の例: `app/backend/biome.json` がある場合、`app/backend/` で実行したコマンドはそれを使い、`app/frontend/legacy/` と `app/frontend/new/` は親の `app/frontend/biome.json` を使う。

## ファイル処理の制御

- `files.includes` -- 処理対象ファイルの指定
- `<tool>.includes` -- ツールごとの対象ファイル指定
- `!` プレフィックス -- ファイルを除外
- `!!` プレフィックス -- ファイルを完全除外（オーバーライド不可。モジュールグラフ構築・型推論などプロジェクト関連処理からも除外され、index されない）
- 否定グロブの前には `**` パターンが必要（例: `["**", "!**/*.generated.js", "!!**/dist"]`）
- `files.includes` はグローバルで、これに一致しないファイルは全ツールで対象外。ツール別 `<tool>.includes` は絞り込みのみ可能
- protected files（常に無視。診断は出ない）: `composer.lock` / `npm-shrinkwrap.json` / `package-lock.json` / `pnpm-lock.yaml` / `yarn.lock`
- CLI に渡すファイル・フォルダは再帰的に走査される（例: `biome format file1.js src/`）。CLI のグロブは Biome ではなく shell が展開する（シェルによって `**` が使えない）。グロブでの絞り込みは設定の `files.includes` で行う
- ファイルの除外にはグロブの `!`（lint・フォーマットから除外）と `!!`（プロジェクト関連処理からも除外）を使う。`!!` で除外していないファイルは「index」され、モジュールグラフ・型推論に使われる（`internals/architecture.md` の Scanner）
- VCS が無視するファイルは `integrate-in-vcs.md` の `vcs.useIgnoreFile` で無視できる

## ファイルごとに設定を変える

`overrides` の項目で `includes` に対象ファイルを指定し、変更したいオプションだけを書く。複数の項目が同じファイルに一致して同じオプションを設定する場合は最後の項目が優先される。

```json
{
  "overrides": [
    {
      "includes": ["scripts/**"],
      "formatter": {
        "lineWidth": 120
      },
      "javascript": {
        "formatter": {
          "quoteStyle": "single"
        }
      }
    }
  ]
}
```

## Notes

- 公式の `/guides/configure-biome` は `/configuration/configure-biome` へ移動した（ページ名は「Configure your project」）
- 2.6 の公式ページから「Well-known files」節が消えた。同じ一覧は `introduction/language-support.md`（`internals/` 配下）の「Well-known ファイル」に移動している（`pnpm-lock.yaml` を protected files に追加した点も 2.6 の記載）
- Source: https://biomejs.dev/configuration/configure-biome/ (website commit 7e55b3de, 2.6.10, 取得 2026-12-10)
