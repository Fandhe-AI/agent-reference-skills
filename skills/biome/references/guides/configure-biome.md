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

All three tools are enabled by default. Each can be disabled individually with `<tool>.enabled`. Options shared across languages go directly under the tool, language-specific ones go under `<language>.<tool>`, and the language section can override the shared options (TypeScript / JSX / TSX also use `javascript`). A tool can also be disabled per language (e.g. `json.formatter.enabled`; for an example see "Configure the formatter" in `formatter/introduction.md`).

## ファイル探索順序

サポートする設定ファイル名（優先順）: `biome.json` → `biome.jsonc` → `.biome.json` → `.biome.jsonc`

Biome は設定ファイルを以下の順序で探索する:

1. カレントディレクトリ（CLI は実行ディレクトリ、エディタはプロジェクトルート）
2. 親フォルダ（再帰的に上方向へ）
3. ホームディレクトリ（Linux: `$XDG_CONFIG_HOME` または `$HOME/.config/biome`、macOS: `/Users/$USER/Library/Application Support/biome`、Windows: `C:\Users\$USER\AppData\Roaming\biome\config`）

If none is found, the default configuration is used. Nested `biome.json` files are supported (see [big-projects.md](./big-projects.md)). Paths and globs in a configuration are relative to the folder containing that configuration file. When another configuration is pulled in through `extends`, relative paths written inside the shared (extended) file are resolved against the folder of the extending configuration (the one that lists it in `extends`), not the folder of the shared file. Plugins can use paths that deviate from this rule (see "Load a plugin from a shared configuration" in [linter/plugins.md](../linter/plugins.md)).

Example file layout: when `app/backend/biome.json` exists, commands run in `app/backend/` use it, while `app/frontend/legacy/` and `app/frontend/new/` use the parent `app/frontend/biome.json`.

## ファイル処理の制御

- `files.includes` -- 処理対象ファイルの指定
- `<tool>.includes` -- ツールごとの対象ファイル指定
- `!` プレフィックス -- ファイルを除外
- `!!` プレフィックス -- ファイルを完全除外（オーバーライド不可。モジュールグラフ構築・型推論などプロジェクト関連処理からも除外され、index されない）
- 否定グロブの前には `**` パターンが必要（例: `["**", "!**/*.generated.js", "!!**/dist"]`）
- `files.includes` はグローバルで、これに一致しないファイルは全ツールで対象外。ツール別 `<tool>.includes` は絞り込みのみ可能
- protected files(always ignored; no diagnostics are emitted): `composer.lock` / `npm-shrinkwrap.json` / `package-lock.json` / `pnpm-lock.yaml` / `yarn.lock`
- Files and folders passed to the CLI are scanned recursively (e.g. `biome format file1.js src/`). CLI globs are expanded by the shell, not Biome (and `**` is unavailable in some shells). Narrow by glob with `files.includes` in the configuration
- To exclude files, use the glob `!` (exclude from lint and formatting) and `!!` (also exclude from project-related processing). Files not excluded with `!!` are "indexed" and used for the module graph and type inference (Scanner in `internals/architecture.md`)
- Files ignored by your VCS can be ignored via `vcs.useIgnoreFile` (see `integrate-in-vcs.md`)

## Per-file configuration

In an `overrides` entry, specify the target files in `includes` and write only the options you want to change. When multiple entries match the same file and set the same option, the last entry wins.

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

- The official `/guides/configure-biome` moved to `/configuration/configure-biome` (the page title is "Configure your project")
- The "Well-known files" section was removed from this official page in 2.6. The same list moved to the "Well-known files" section of [internals/language-support.md](../internals/language-support.md) (official URL `/introduction/language-support`). `pnpm-lock.yaml` was also added to the protected files in 2.6.
- Source: https://biomejs.dev/configuration/configure-biome/ (website commit 7e55b3de, 2.6.10, retrieved 2026-12-10)
