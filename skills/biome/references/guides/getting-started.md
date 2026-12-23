# Getting Started

Source: https://biomejs.dev/installation/quick-start

Install Biome with a package manager such as npm / pnpm / Yarn / Bun / Deno, or with the standalone installer that does not need Node.js, and get to your first `biome check` in 3 steps. For all installation methods, see `manual-installation.md`.

## 1. インストール

Install Biome as a development dependency of the project. When using a package manager, pinning the version with the `-E` flag is recommended (so all contributors and CI use the same version).

```bash
# npm
npm install -D -E @biomejs/biome

# pnpm
pnpm add -D -E @biomejs/biome

# yarn
yarn add -D -E @biomejs/biome

# bun
bun add -D -E @biomejs/biome

# deno
deno add -D npm:@biomejs/biome
```

If you do not use Node.js, use the standalone installer (bash on macOS / Linux, PowerShell on Windows). The official docs pipe the installer straight into the shell; this skill does not reproduce that. Download, inspect, then run it as described in the "Install script" section of `manual-installation.md`.

## 2. 設定ファイルの作成

設定ファイルなしでも動作するが、`biome.json` でチームとエディタに設定を共有できる:

```bash
npx @biomejs/biome init
```

生成されるファイルは formatter・linter・assist を推奨設定で有効化し、`$schema` を参照する（`linter.rules.preset: "recommended"`、vcs 既定値、assist の `organizeImports` on）:

```json
{
  "$schema": "https://biomejs.dev/schemas/2.6.12/schema.json",
  "vcs": { "enabled": false, "clientKind": "git", "useIgnoreFile": false },
  "files": { "ignoreUnknown": false },
  "formatter": { "enabled": true, "indentStyle": "tab" },
  "linter": { "enabled": true, "rules": { "preset": "recommended" } },
  "javascript": { "formatter": { "quoteStyle": "double" } },
  "assist": { "enabled": true, "actions": { "source": { "organizeImports": "on" } } }
}
```

## 3. チェック

formatter・linter・assist を 1 回で実行。未整形のファイルと診断が列挙される。`--write` で整形・安全な lint 修正・assist を適用（残る診断は修正なし、または unsafe な修正のため要対応）。

```bash
npx @biomejs/biome check
npx @biomejs/biome check --write
```

## 基本コマンド

| コマンド | 説明 |
|---|---|
| `biome format --write` | フォーマットを実行し、ファイルに書き込む |
| `biome lint --write` | リントを実行し、安全な修正を適用する |
| `biome check --write` | フォーマット + リント + インポート整理をまとめて実行 |

## CI 環境

CI では `biome ci` を使用する。読み取り専用モードで動作し、ファイルへの修正は行わない。フォーマットやリントの問題があればエラーとして報告される。

```bash
biome ci
```

## Next steps

- Show your Biome usage with a badge in the README -> `recipes/badges.md`
- エディタ設定 → `reference/vscode.md` / `reference/zed.md`
- 設定の変更 → `configure-biome.md`
- VCS integration (reusing `.gitignore`, checking only changed files, running before commit) -> `integrate-in-vcs.md`
- CI → `recipes/continuous-integration.md`

## Notes

- 公式の `/guides/getting-started` は `/installation/quick-start` へリダイレクトされる
- The output of `biome init` (`$schema` is 2.6.12) was confirmed by running the 2.6.12 CLI (2026-12-23). The message shown after running still displays the old URL `https://biomejs.dev/guides/getting-started/` in 2.6.12
- Source: https://biomejs.dev/installation/quick-start/ (website commit 7e55b3de, 2.6.10, retrieved 2026-12-10)
