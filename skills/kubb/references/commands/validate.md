# kubb validate

Kubb config のアダプターで spec を検証するコマンド（生成は実行しない）。CI やコミット前に spec の誤りを早期検出するために使う。config が無い場合、OpenAPI / Swagger 用に `@kubb/adapter-oas` を使う。

## Signature / Usage

```shell
kubb validate ./petStore.yaml
```

成功時の出力:

```text
✓ Validation passed  84ms

  1 specification validated
  Input    ./petStore.yaml
  Adapter  oas
```

入力は URL（例: `https://petstore3.swagger.io/api/v3/openapi.json`）や git リポジトリ内のファイル（`git+https://github.com/org/api.git#main:specs/openapi.yaml`）も可。git 入力は `git` で一時フォルダーに取得して検証後に削除する。形式は config の `input` を参照。

サマリーは結果と所要時間の後に入力とアダプター名を表示する。generator plugin は実行されず、生成ファイルも書かれない。失敗時は検証エラーを含み、デフォルトの OpenAPI アダプターが無い場合はインストールコマンドも示す。

コマンドはプロジェクトの config を探すか `--config <path>`（`-c`）を受け取る。各 config のアダプターが入力を検証し、ローカルパスはその config の `root`（無ければカレントディレクトリ）から解決する。URL と git 入力はそのまま渡される。アダプターの無い config は OpenAPI アダプターに置き換えず失敗する。

```shell
kubb validate ./schema.graphql --config ./kubb.config.ts
```

## Arguments

| Name | Required | Description |
| --- | --- | --- |
| `<input>` | `true` | 検証する spec のパス・URL・git 入力（`git+<repo>#<ref>:<path>`） |

## Options / Props

| Name | Default | Description |
| --- | --- | --- |
| `--config <path>`, `-c` | | Path to the Kubb config. If omitted, it is searched for the same way as in `kubb generate` |
| `--reporter <name>` | `cli` | `cli` or `json` |

```shell
kubb validate ./openapi.yaml --reporter json
```

`--reporter json` prints one JSON document to stdout. Each diagnostic has the same fields as the `kubb generate` report. In non-interactive terminals (CI, pipes, AI agent runs), the `cli` reporter prints a `✓ kubb validate` / `✗ kubb validate failed` line and `at:` / `why:` / `fix:` / `docs:` lines for each problem.

```json
{
  "status": "failed",
  "input": "./openapi.yaml",
  "adapters": ["oas"],
  "durationMs": 88,
  "diagnostics": [
    {
      "code": "KUBB_INVALID_SPEC",
      "severity": "error",
      "message": "API definition schema validation failed.",
      "title": "Invalid spec",
      "help": "Fix each problem listed in the spec, then validate again.",
      "docsUrl": "https://kubb.dev/docs/5.x/reference/diagnostics#kubb-invalid-spec"
    }
  ]
}
```

### Exit codes

| Code | When |
| --- | --- |
| `0` | The spec is valid |
| `1` | The spec is invalid, the config entry has no adapter, or the adapter is not installed |
| `2` | The input argument is missing, or an unknown flag or invalid value was given |

## Notes

- spec が無効な場合は非ゼロの終了ステータスを返す。pre-commit フックや CI ステップとしてビルドを失敗させる用途に使える。
- Migration (5.11 → 5.20): `kubb validate` accepts git inputs (5.12.0 changelog, @kubb/cli, #4375). The config-adapter behaviour and `--config` option above are from the 5.20.0 docs; the changelog does not record when they were introduced.
- Migration (5.20 → 5.40): `kubb validate` prints the line and column of a problem in the form `at: openapi.yaml:8:9` and names it with a JSON pointer. The JSON report gets `position` (5.32.0, #4896). OpenAPI 3.2 is validated (5.29.0, #4833). Plain output in CI, pipes, and AI agents (5.32.0 #4895 / 5.33.0 #4904). `adapterOas` validates the spec only when `validate: true`, so use `kubb validate` for standalone validation (5.29.3, #4856).
- Source: https://kubb.dev/docs/5.x/reference/commands/validate (docs/5.x/reference/commands/validate.md of kubb@5.40.0, retrieved 2026-12-10)

## Related

- [generate](./generate.md)
