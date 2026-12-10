# Reporters

`--reporter` 引数で診断とサマリーの出力形式を変更。既定は `default`。

| レポーター | 説明 | コマンド例 |
|-----------|------|----------|
| default | 完全な診断とサマリー（ターミナル向け、既定） | `biome check` |
| concise | 診断 1 件 1 行。formatter 診断はまとめる（2.5.0 で追加） | `biome check --reporter=concise` |
| summary | Summarizes diagnostics by category and rule, and formatter diagnostics by file | `biome check --reporter=summary` |
| json | Machine-readable JSON (experimental) | `biome ci --reporter=json` |
| json-pretty | JSON formatted with Biome's default JSON formatter settings | `biome ci --reporter=json-pretty` |
| github | GitHub workflow commands (creates annotations) | `biome ci --reporter=github` |
| junit | JUnit XML 形式（CI/CD 統合） | `biome check --reporter=junit` |
| gitlab | GitLab Code Quality report | `biome check --reporter=gitlab` |
| checkstyle | Checkstyle XML 形式 | `biome check --reporter=checkstyle` |
| rdjson | Reviewdog 形式 | `biome check --reporter=rdjson` |
| sarif | SARIF セキュリティ分析形式 | `biome check --reporter=sarif` |

## Notes

- `json` / `json-pretty` は実験的で、patch リリースでも出力が変わりうる
- `--reporter` を繰り返すと複数出力でき、`--reporter-file=<PATH>` で出力先ファイルを指定する
- 公式の `/reference/reporters` ページは `/reference/cli/#reporter-flags` へリダイレクトされる（`cli.md` 参照）
- Official examples: `biome ci --reporter=junit --reporter-file=report.xml`, `biome ci --reporter=default --reporter=rdjson --reporter-file=report.json` (default output to the terminal, RDJSON to a file)
- Source: https://biomejs.dev/reference/cli/#reporter-flags (website commit 7e55b3de, 2.6.10, retrieved 2026-12-10). The list of values matches `biome check --help` of 2.6.10
