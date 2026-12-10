# CI/CD

## biome check と biome ci の使い分け

両方とも全チェックを実行するが、`biome ci` は CI 環境向け。`biome check` と比べて `ci` は:

- `--write` / `--fix` オプションが無い（読み取り専用）
- 特定のランナーとの統合が良い（GitHub では診断を GitHub annotations として出力）
- `--threads` でスレッド数を制御できる
- `--changed` は使えるが `--staged` は使えない（リモートリポジトリにステージ済みファイルは無い）

全オプションは `reference/cli.md`。

## GitHub Actions

### 公式 Action

Biome は first-party の GitHub Action（`biomejs/setup-biome`）を提供する。push と pull request で実行する workflow:

Adapted (not in the official docs): third-party actions are pinned to commit SHAs (tag in a trailing comment) instead of the mutable tags in the official example.

```yaml
name: Code quality

on:
  push:
  pull_request:

jobs:
  quality:
    runs-on: ubuntu-latest
    permissions:
      contents: read
    steps:
      - name: Checkout
        uses: actions/checkout@fbc6f3992d24b796d5a048ff273f7fcc4a7b6c09 # v5
        with:
          persist-credentials: false
      - name: Setup Biome
        uses: biomejs/setup-biome@77af1e9ce0cc32955e83b0c3e30c28ae3b81cab7 # v2
      - name: Run Biome
        run: biome ci .
```

Action は lockfile・`package.json`・Biome 設定の `$schema` フィールドから `@biomejs/biome` の版を探してインストールするため、CI はプロジェクトと同じ版で動く。版が見つからなければ最新版。特定の版は Action の `version` 入力で指定する。

### 依存関係のインストール

Biome 設定がパッケージに依存する場合（`node_modules/` の設定を extends するなど）は、`Run Biome` の前に Node.js のセットアップと依存インストールを行う:

Adapted (not in the official docs): third-party actions are pinned to commit SHAs (tag in a trailing comment) instead of the mutable tags in the official example.

```yaml
- name: Setup Node.js
  uses: actions/setup-node@49933ea5288caeca8642d1e84afbd3f7d6820020 # v4
  with:
    node-version: 22 # or your preferred version
    cache: "npm" # or 'yarn', 'pnpm'
- name: Install dependencies
  run: npm ci # or yarn install --frozen-lockfile, pnpm install --frozen-lockfile
```

### 変更ファイルのみ検査

VCS 統合（`guides/integrate-in-vcs.md`）を有効にすると、`--changed` でデフォルトブランチとの比較でコミット済みの変更があるファイルだけを対象にできる（staged / unstaged の変更は含まない）。`actions/checkout` は既定で最新コミットだけを取得するため比較先のデフォルトブランチが無い。`fetch-depth: 0` で全履歴を取得する:

Adapted (not in the official docs): third-party actions are pinned to commit SHAs (tag in a trailing comment) instead of the mutable tags in the official example.

```yaml
- name: Checkout
  uses: actions/checkout@fbc6f3992d24b796d5a048ff273f7fcc4a7b6c09 # v5
  with:
    fetch-depth: 0
    persist-credentials: false
- name: Setup Biome
  uses: biomejs/setup-biome@77af1e9ce0cc32955e83b0c3e30c28ae3b81cab7 # v2
- name: Run Biome
  run: biome ci --changed .
```

### reviewdog によるレビュー

コミュニティ保守の `reviewdog-action-biome`（GitHub Marketplace の「Run Biome with reviewdog」）は、診断を pull request のレビューコメント（修正の commit suggestion 付き）として追加する。公式ページの例は第三者 Action を可変タグ（`mongolyy/reviewdog-action-biome@v1`）で参照するため、使う場合はコミット SHA に固定すること（本ページには workflow 例を載せない）。

## GitLab CI

公式 Docker イメージ（`guides/manual-installation.md`）で job を実行する。全ブランチと merge request で実行する例:

```yaml
stages:
  - quality

biome:
  stage: quality
  image:
    name: ghcr.io/biomejs/biome:latest
    entrypoint: [""]
  script:
    - biome ci --reporter=default --reporter=gitlab --reporter-file=code-quality.json
  artifacts:
    reports:
      codequality:
        - code-quality.json
  rules:
    - if: $CI_COMMIT_BRANCH
    - if: $CI_MERGE_REQUEST_ID
```

プロジェクトの Biome 版に合わせるには `latest` を `2.4.0` のような版タグに置き換える。`gitlab` reporter が GitLab の Code Quality レポートを作り、merge request に診断が表示される。

## Notes

- 公式の `/recipes/continuous-integration` は `/configuration/continuous-integration` に移動した（ページ名は「Add to your CI pipeline」）。旧版の GitLab 例は `--reporter=gitlab --colors=off > code-quality.json` のリダイレクトだったが、2.6 の公式例は `--reporter=default --reporter=gitlab --reporter-file=code-quality.json`
- Adapted from the official docs: the official examples use mutable tags (`actions/checkout@v5`, `biomejs/setup-biome@v2`, `actions/setup-node@v4`); the examples here pin each action to the commit SHA the tag pointed to on 2026-12-10, with the tag in a trailing comment
- Source: https://biomejs.dev/configuration/continuous-integration/ (website commit 7e55b3de, 2.6.10, 取得 2026-12-10)
