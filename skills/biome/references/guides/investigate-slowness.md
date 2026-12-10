# Troubleshooting (Investigate Slowness)

Source: https://biomejs.dev/guides/troubleshooting

Biome が遅い・メモリを多く使う・期待どおり動かない場合の調査手順。原因は多くの場合、見るべきでないフォルダか、ほかより多くの処理を要するルール。公式ページは 2.6 で `/guides/investigate-slowness` から `/guides/troubleshooting` に改名・拡張された（ファイル名は旧名のまま維持）。

## Signature / Usage

### Biome が遅い

Biome が必要以上に多くのファイルを処理しているか、プロジェクト全体を解析するルールが原因のことが多い。順に試し、各手順のあとに改善したか確認する。

1. ビルド出力を除外する。`dist/` / `build/` は大きな minify 済みファイルを含むことが多い。`files.includes` に force-ignore（`!!`）を使う。`!` と違い、`!!` はこれらのファイルのバックグラウンドの index も止める:

```json
{
  "files": {
    "includes": ["**", "!!**/dist", "!!**/build"]
  }
}
```

2. プロジェクトルールの有無を確認する。import の循環・未解決 import・未処理 Promise の検出などはプロジェクト全体の情報を要し、有効にすると Biome はまずプロジェクトと依存関係をスキャンするため、大規模コードベースで数倍遅くなり得る。これらは `project` / `types` ドメイン（`linter/domains.md`）のルール。無効化して原因か確認する:

```json
{
  "linter": {
    "domains": {
      "project": "none",
      "types": "none"
    }
  }
}
```

改善するがルールは残したい場合、依存関係のスキャンが原因の可能性が高い。試験的に `files.includes` に `"!!**/node_modules"` を足して `node_modules` を force-ignore する。その場合は依存関係の型情報が使えなくなるため、問題を起こしている依存だけを無視する。

3. 型推論をプロファイルする（Biome v2.6 以降）。遅さが `types` ドメイン由来なら、`lint` / `check` に `--profile-type-inference` を渡す。結果はファイル別にまとめられ、各ファイルの最も高コストな操作のみ表示される。全操作は `--verbose` を併用する。出力が長いため 1 ファイルずつプロファイルする:

```bash
biome lint --profile-type-inference
biome lint --profile-type-inference --verbose src/slow-file.ts
```

4. 遅いファイルを探す。トレースを記録する:

```bash
biome lint --log-level=tracing --log-kind=json --log-file=tracing.json
```

`tracing.json` は大きくなるため `jq` で絞る。ファイルごとの解析時間の例:

```bash
jq 'select(.span.name == "pull_diagnostics") | { path: .span.path, time_busy: .["time.busy"] }' tracing.json > slowest.json
```

`pull_diagnostics` を別のスパンに替えて調べる:

| スパン | 計測対象 |
| --- | --- |
| `pull_diagnostics` | ファイルの lint・解析 |
| `format_file` | ファイルのフォーマット |
| `open_file_internal` | ファイルを開いて解析する処理。`reason` フィールドに開いた理由 |
| `update_module_graph_internal` | プロジェクトルール用のファイルの index（モジュールグラフ構築） |

遅いファイルが分かったら除外するか、問題を報告する。

ルール単位の計測には `biome check` / `biome lint` の `--profile-rules`（セマンティックモデル構築などの準備時間は含まない）:

```bash
biome lint --profile-rules
```

### メモリ使用量が多い

エディタの Biome プロセスのメモリが多い場合、`project` / `types` ドメインのルールが有効な可能性が高い。型を理解するため Biome は依存関係（依存の依存を含む）の型定義（`.d.ts`）を読む。対策は「Biome が遅い」と同じ手順。

### Biome が見ているものを確認する

ファイルやルールが無視されるなど期待と違う場合、`rage` が Biome の実際の設定と環境を出力する:

```bash
biome rage --linter --formatter
```

処理を段階的に見るには、環境変数 `BIOME_LOG_FILE` / `BIOME_LOG_LEVEL` でログをファイルに書く:

```bash
BIOME_LOG_FILE=biome-debug.log BIOME_LOG_LEVEL=debug biome check .
```

### エディタのデバッグ

エディタでのみ起きる場合は、エディタが使う Biome プロセスのログを見る。エディタ拡張が接続するデーモンのログは `biome-logs` フォルダに保存される:

- Linux: `~/.cache/biome`
- Windows: `C:\Users\<UserName>\AppData\Local\biomejs\biome\cache`
- macOS: `/Users/<UserName>/Library/Caches/dev.biomejs.biome`

それ以外の OS ではシステムの一時ディレクトリ配下。正確なパスは `biome explain daemon-logs`。ログファイルは 1 時間ごとにローテーションされる。バグ報告にログを含めるには `rage` に `--daemon-logs` を付ける。

VS Code 拡張の問題を報告する際は LSP trace を求められることがある。`biome.lsp.trace.server` を `verbose` にして操作を再現すると、Output パネルの `Biome LSP trace (xxx)` に出る。

### 問題を報告する

解決しない場合は Biome の GitHub で issue を起票し、次を含める: `biome rage --linter --formatter` の出力、再現できるリポジトリへのリンク（共有可能なら）、性能問題ではプロジェクトのファイル数と計測した時間。

## Notes

- 2.6 の公式ページは旧版の「初期確認」を上記 1〜3 の手順に再構成した。`!!` パターンには `**` を前置する（`["**", "!!**/dist", "!!**/build"]`）。旧版の例は `["!!dist", "!!build", "!!node_modules"]`（否定グロブの前に `**` を置く規則は `configure-biome.md`）
- `--profile-type-inference` は 2.6.10 の `biome lint --help` で確認済み。`biome explain daemon-logs` と `biome rage --daemon-logs` も 2.6.10 の CLI で確認済み
- Source: https://biomejs.dev/guides/troubleshooting/ (website commit 7e55b3de, 2.6.10, 取得 2026-12-10)

## Related

- [Configure Biome](./configure-biome.md)
