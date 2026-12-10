# kubb generate

`kubb.config.ts` を読み込みコード生成パイプラインを実行するコマンド。デフォルトコマンドのため、引数なしの `kubb` も同じ動作になる。

## Signature / Usage

```shell
kubb generate                  # input from the config
kubb generate ./petStore.yaml  # this spec instead
```

## Arguments

| Name | Description |
| --- | --- |
| `[input]` | Swagger/OpenAPI ドキュメントのパス・URL・git 入力（`git+<repo>#<ref>:<path>`）（任意）。config の `input` を上書きする |

## Options / Props

| Name | Default | Description |
| --- | --- | --- |
| `--config <path>`, `-c` | | 設定ファイルのパス（例: `./kubb.staging.ts`） |
| `--log-level <level>`, `-l` | `info` | `silent` / `info` / `verbose`。`verbose` でプラグインのタイミングを表示 |
| `--silent`, `-s` | `false` | `--log-level silent` と同じ |
| `--verbose` | `false` | `--log-level verbose` と同じ |
| `--reporter <names>` | `cli` | レポーターをカンマ区切りで指定（`cli` / `json` / `file` / `html`）。`config.reporters` を上書き |
| `--watch`, `-w` | `false` | ローカルの `input` ファイルが変わるたびに再生成 |
| `--dry-run` | `false` | 実行をプレビュー。ファイルを書かず、フォーマット・lint・`output.postGenerate` を行わない |
| `--check` | `false` | 何も書かず、ディスク上の生成ファイルが古ければ終了コード `1`。CI で spec / config の変更に再生成が伴っているかを検査 |
| `--force` | `false` | 実行が up to date でも生成・フォーマット・lint を行う |
| `--no-lockfile` | `false` | `kubb-lock.json` を読み書きせずに生成 |

`--watch` はローカルの `input` ファイルのみ監視する。URL や git 入力は 1 回だけ生成される。対話ターミナルでは `r` で再ビルド、`q` で終了。`$ref` で参照されるファイル（`schemas/Pet.yaml` など）は監視されないため、編集後は `r` を押すか再実行する。再ビルドが終わると対話ターミナルでは所要時間と増減した schema / operation 数の 1 行、続いて変更ファイルを表示する。`SIGINT` / `SIGTERM` では監視を止めてレポートを書き、終了コード 130 / 143 で終わる。レポーターは監視終了時に 1 回だけ書くため、`--watch --reporter json` は全ビルドをまとめた 1 つの JSON を出す。

### Check mode

```shell
kubb generate --check   # exit 1 when a file is out of date
```

メモリ上で生成してディスクのファイルと比較し、フォーマッターや linter は実行しない。次のどちらかなら up to date: ディスクのファイルが生成テキストと一致する、または `kubb-lock.json` がそのファイルを載せていてハッシュが生成テキストとディスクのファイルの両方に一致する。`output.format` / `output.lint` / `output.postGenerate` が無ければ `kubb-lock.json` は不要。`--check` は `--watch` と併用できず、config は既定の `fs` ストレージが必要。フォーマッターのバージョン変更や設定変更では失敗しないため、変更後は `kubb generate --force` を実行する。`--dry-run` との違いは、ファイルが変わるときの終了コード（`--dry-run` は `0`、`--check` は `1`）と、古いファイルをパス付きで列挙するか（`--dry-run` は列挙しない）。`--reporter json` のレポートには `check.changed` / `check.files` / `check.lockfile` が入る。

### Up-to-date runs と `kubb-lock.json`

前回実行以降に読み込むものが何も変わっていなければビルドをスキップし、`kubb-lock.json is up to date, generation is skipped`（プレーン出力では `✓ kubb generate · up to date`）を表示して `0` で終了する。次がすべて `kubb-lock.json` と一致すると up to date: config（関数のソース含む）、spec と `$ref` で参照するローカルファイル、`root` からワークスペースルートまでの各 `package.json` の `dependencies` / `devDependencies` と Kubb のバージョン、ディスク上の全生成ファイル。入力が URL / git の場合、`--watch` / `--check` / `--dry-run` / `cli` 以外のレポーター指定時、`output.postGenerate` や `fs` 以外のストレージ使用時は常に生成する。config が import するヘルパーモジュールやフォーマッター / linter の設定ファイルの変更は検知されないため、編集後は `--force` を使う。

`kubb generate` はファイルを書く実行のたびに `root` へ `kubb-lock.json` を書く（生成ファイルごとに 1 エントリ）。生成ファイルと一緒にコミットする。手で編集せず、マージ衝突後は `kubb generate` を実行してコミットし直す。`--check` / `--dry-run` もこれを読む。

```json
{
  "lockfileVersion": 1,
  "inputs": {
    "src/gen": {
      "hash": "0c3bf1dc…",
      "sources": ["openapi.yaml"]
    }
  },
  "files": {
    "src/gen/types/Pet.ts": {
      "source": "647596c2…",
      "output": "002220b7…"
    }
  }
}
```

`--no-lockfile` では `kubb-lock.json` を読み書きせず、毎回生成・フォーマット・lint を行う。フォーマット済みファイルは毎回書き直され、`output.format` などがある場合の `--check --no-lockfile` は通常 `1` で終わる。

## Reporters

レポーターは実行結果の出力方法を決める。config の `reporters` で 4 つが既定登録されており、`--reporter` が名前で選ぶ（`--reporter cli,file`）。

| Reporter | Output |
| --- | --- |
| `cli` | 対話ターミナルでは実行終了時のサマリー、CI・パイプ・AI エージェント実行時はプレーン出力 |
| `json` | 機械可読レポートを stdout に出力し、実行ログは stderr。JSON 形状は Diagnostics の Machine-readable output を参照 |
| `file` | サマリー・plugin タイミング・問題を `.kubb/kubb[-<name>]-<timestamp>.log` に書き出す。`<name>` は config の `name`（設定時のみ） |
| `html` | 生成ファイルと diagnostics の閲覧用レポートを `.kubb/kubb[-<name>]-<timestamp>/index.html` に書き出す |

```shell
kubb generate --reporter file       # write a log file
kubb generate --reporter json       # print a JSON report for CI
kubb generate --reporter cli,html   # run two reporters
```

### Plain output

`cli` レポーターは、CI・パイプ・Claude Code / Cursor / Codex などの AI コーディングエージェントによる実行時にプレーンテキストを出す（バナー・スピナー・色・ステップ行・更新通知なし）。変更ファイルは最大 50 件、問題は最大 20 件（エラー優先）で、残りは件数のみ。失敗時の出力:

```text
✗ kubb generate failed · 1 error · 19ms
output: ./src/gen
versions: kubb 5.31.0, @kubb/plugin-ts 5.31.0, @kubb/plugin-zod 5.31.0

error KUBB_REF_NOT_FOUND: Could not find a definition for #/components/schemas/Pet.
  at: openapi.yaml:14:15 (#/components/schemas/Pet)
  why: A `$ref` could not be resolved in the source document.
  fix: Add the schema under `components.schemas`, or fix the `$ref`. Run `kubb validate` to check the spec.
  docs: https://kubb.dev/docs/5.x/reference/diagnostics#kubb-ref-not-found

next: fix the errors above, then run `kubb generate` again
```

成功時は `✓ kubb generate · 3 files changed · +11 -7 · 412ms` の行と、`modified  src/gen/types/Pet.ts  +8 -5` のようなファイルごとの行が続く。AI エージェントは `AI_AGENT` / `CLAUDECODE` / `CURSOR_AGENT` / `CODEX_SANDBOX` などの環境変数で検出され、ターミナルでもプレーン出力になる（ライブ表示は `env -u CLAUDECODE kubb generate`）。JSON レポートは `--reporter json`。

対話ターミナルのサマリーは `Finished in` 行（所要時間・出力パス・plugin 数）で終わる。

```text
✓ Generated 18 files · 54 unchanged (12 via kubb-lock.json)
  14 added · 3 modified · 1 deleted · +312 −47
  Finished in 466ms · ./src/gen · 4 plugins
```

`--dry-run` ではサマリーの verdict が `◇ Dry run:` で始まり、末尾に “Nothing was written.” が付く。

### Exit codes

| Code | `--check` なし | `--check` あり |
| --- | --- | --- |
| `0` | 成功 | ディスクのファイルが up to date |
| `1` | config の読み込み失敗、またはいずれかの config の生成失敗 | ファイルが追加・変更・削除される |
| `2` | フラグ・引数が不正（未知のフラグなど） | config 読み込み失敗・生成失敗・フラグ / 引数不正 |

1 つの config が失敗しても他は止まらない。Ctrl+C は `130`、`SIGTERM` は `143`（watch mode でも同じ）。

## Notes

- Source: https://kubb.dev/docs/5.x/reference/commands/generate （kubb@5.40.0 の docs/5.x/reference/commands/generate.md、取得日 2026-12-10）
- Migration (5.20 → 5.40): `--check`（5.26.0, #4787）、`kubb-lock.json`・up-to-date スキップ・`--force`（5.27.0, #4791）、`--no-lockfile`（5.27.0, #4802）が追加された。ターミナル出力は「詳細 → サマリー 1 行 → `Finished in`」に変更（5.28.0, #4811）。AI エージェント実行時のプレーン出力と JSON レポートの `files` / `versions`（5.32.0, #4895）、CI / パイプでのプレーン出力（5.33.0, #4904）。不正なフラグ・引数・環境変数は終了コード 2（5.33.0, #4905）。`adapterOas` は `validate: true` のときだけ spec を検査する（5.29.3, #4856）。
- Migration (5.20 → 5.40): camelCase フラグ（`--logLevel` / `--dryRun`）は 5.34.0 で削除された（#4921）。kebab-case（`--log-level` / `--dry-run`）を使う。
- 公式未確認 / 実測: 5.26.0 の changelog (#4787) には `--check` と並んで `--diff` が載るが、5.40.0 の docs の `generate` ページに `--diff` は無く、`packages/cli/src/commands/generate.ts` の `args` にも `diff` は無い（`--diff` を使う記述は書かない）。
- `kubb-lock.json` の `lockfileVersion` が異なるファイルは無視される。

## Related

- [validate](./validate.md)
- [init](./init.md)
