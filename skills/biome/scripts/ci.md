# ci

CI 環境でのコード品質検証コマンド。`biome ci` はファイルへの書き込みを行わない読み取り専用モードで動作する。

## CI 基本チェック

```sh
biome ci .
```

フォーマット・リント・インポート整理をまとめて実行し、問題があればエラーで終了する。

## GitHub Actions 向け

```sh
biome ci --reporter=github .
```

GitHub Actions のアノテーション形式で診断を出力する。

## GitLab CI 向け

```sh
biome ci --reporter=default --reporter=gitlab --reporter-file=code-quality.json
```

ターミナルに既定の出力、`code-quality.json` に GitLab Code Quality レポートを書く（2.6 の公式例。`.gitlab-ci.yml` の全体は `references/recipes/continuous-integration.md`）。

## 警告をエラーとして扱う

```sh
biome ci --error-on-warnings .
```

## 変更ファイルのみ CI チェック

```sh
biome ci --changed
```

VCS 統合（`vcs.defaultBranch`）が必要。デフォルトブランチとの比較でコミット済みの変更があるファイルのみを対象とする（staged / unstaged は含まない）。GitHub Actions では `actions/checkout` に `fetch-depth: 0` が必要。`--staged` は `biome ci` では使えない。

## スレッド数を指定して実行

```sh
biome ci --threads=4 .
```

## 特定ルールのみ実行

```sh
biome ci --only=lint/suspicious .
```

## 特定ルールをスキップ

```sh
biome ci --skip=lint/style .
```

## JSON 形式で出力

```sh
biome ci --reporter=json .
```

## JUnit 形式で出力

```sh
biome ci --reporter=junit .
```

## SARIF 形式で出力

```sh
biome ci --reporter=sarif .
```

## git hook（pre-commit）でステージング済みファイルをチェック

```sh
npx @biomejs/biome check --staged --files-ignore-unknown=true --no-errors-on-unmatched
```

pre-commit hook スクリプト内での使用例（`.git/hooks/pre-commit` に保存。Lefthook / Husky 等は `references/recipes/git-hooks.md`）。

## git hook（pre-commit）でフォーマット + 修正後に再ステージング

```sh
npx @biomejs/biome check --write --staged --files-ignore-unknown=true --no-errors-on-unmatched
git update-index --again
```

注意: ステージ済みファイルに未ステージの変更があると `git update-index --again` がそれも一緒にステージする。`git status --short | grep --quiet '^[^ ?!][^ ]'` で検出して失敗させる（公式の `'^MM'` は `AM` / `RM` / `MT` を拾えないため広げた）（`references/recipes/git-hooks.md`）。
