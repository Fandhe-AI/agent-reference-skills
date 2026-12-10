# Telemetry

Kubb CLI が収集する匿名使用データについての説明（Kubb 5.40.0 / docs 5.x reference/telemetry）。CLI は各実行について、どのコマンドか・どの plugin とそのオプションの形・所要時間・成功したかを匿名で送る。

Telemetry is on by default. Set `DO_NOT_TRACK` or `KUBB_DISABLE_TELEMETRY` to `1` or `true` to turn it off.

## 送信のタイミング

デタッチしたプロセスがリクエストを送るため、CLI は待たずに終了する。リクエストは 5 秒で黙って失敗し、オフラインでも実行は中断されない。

| Command | Sends one event |
|------|------|
| `kubb generate` | 実行ごとに、全 config の終了後に各 config の plugin 付きで 1 回。`--watch` は最初のビルドのみ |
| `kubb validate` | 検証の完了または失敗時 |
| `kubb studio` | Studio コマンドの完了または失敗時 |

各コマンドは開始時に stderr へテレメトリー通知を出す。`--json` と、Claude Code / Cursor / Codex などの AI コーディングエージェントによる実行は通知を出さないが、テレメトリーは有効のまま。`--help` / `-h` / `--version` / `-v` は通知も送信もしない。

## 収集される情報

各イベントは 1 つの span を持つ OpenTelemetry OTLP トレースで、JSON として `https://otlp.kubb.dev/v1/traces` に送られる。span はコマンドを名前とし、開始・終了時刻、OK / エラー状態、ランダムな trace / span id を持つ。

| Span attribute | Value | Example |
|------|------|------|
| `kubb.command` | The command | `"generate"` |
| `kubb.version` | The Kubb CLI version | `"5.0.0"` |
| `kubb.node_version` | The Node.js major version | `"22"` |
| `kubb.runtime` | The JavaScript runtime | `"node"`, `"bun"`, `"deno"` |
| `kubb.runtime_version` | The runtime major version | `"22"` |
| `kubb.platform` | The operating system | `"linux"`, `"darwin"`, `"win32"` |
| `kubb.ci` | Whether the run is in CI | `true` |
| `kubb.tty` | Whether stdin is a terminal, which usually means a person typed the command | `true` |
| `kubb.agent` | The AI coding agent that ran the command, when Kubb detects one | `"claude"` |
| `kubb.files_created` | Files generated. `0` outside `kubb generate`. | `47` |
| `kubb.status` | The outcome | `"success"`, `"failed"` |
| `kubb.plugins` | The plugin names, sorted | `["plugin-ts", "plugin-zod"]` |
| `kubb.plugin.<name>` | `true` for each plugin, such as `kubb.plugin.plugin-ts` | `true` |
| `kubb.plugin_options` | Each plugin's `name` and the shape of its options as a JSON string | `{ "name": "plugin-ts", "options": "{\"output\":{\"path\":\"string\",\"clean\":true},\"enumType\":\"asConst\"}" }` |

resource attributes は `service.name: "kubb"`、`service.version`（Kubb のバージョン）、`telemetry.sdk.language: "nodejs"`。リクエストのヘッダーは `Kubb-Telemetry-Version: 1` と `Kubb-Telemetry-Source: kubb-cli`。

`kubb.plugin_options` はオプションの値ではなく形を持つ。真偽値・数値・enum 風の文字列（英数字 1 語で 32 文字以内、`asConst` / `camelcase` など）は値を保つ。それ以外は型名になる: `output.path` / `baseURL` / `banner` などの文字列は `"string"`、配列は `"array"`、関数は `"function"`。`token` / `password` / `apiKey` など秘密を示すキー配下の文字列は常に `"string"`。オブジェクトのキーは書かれたまま送られるため、ファイルパスをキーにしたオプションオブジェクトはそのキーを送る。

## 収集されない情報

- spec の内容
- input パス、プロジェクトルート、生成ファイル名
- ソースコード・生成コード
- ユーザー・マシン・プロジェクトの識別子

唯一の例外は `kubb.plugin_options` のオブジェクトキー。Kubb はテレメトリーのために環境変数や認証情報ファイルを読まない。

## テレメトリーの無効化

`DO_NOT_TRACK` または `KUBB_DISABLE_TELEMETRY` を `1` または `true` に設定する。何も送らず通知も出さない。`DO_NOT_TRACK` は [Console Do Not Track](https://consoledonottrack.com/) に従う。

```bash
DO_NOT_TRACK=1 kubb generate
```

無効化変数を設定すると、CLI の security rules（`/docs/5.x/reference/security`）がテレメトリーのホストを拒否する。別プロセスがリクエストを送るため `net.proxy` と `net.transport` は適用されない。

## Notes

- Source: https://kubb.dev/docs/5.x/reference/telemetry （kubb@5.40.0 の docs/5.x/reference/telemetry.md、取得日 2026-12-10）
- Migration (5.20 → 5.40): ペイロードが span 属性 `kubb.*` の OTLP 形式として詳述された（`packages/cli/src/telemetry.ts` で `kubb.agent` / `kubb.plugin_options` / ヘッダー / `AbortSignal.timeout(5000)` を確認）。リクエストのタイムアウトは 1 秒ではなく 5 秒。送信は CLI の終了を待たない別プロセスで、CLI は待たずに終了する（5.21.0, #4632）。送るのはオプションの値ではなく形のみ（5.26.0, #4764）。AI コーディングエージェントによる実行で通知を出さなくなった（5.32.0, #4896）。`kubb mcp` の送信行と `mcpClient` は `kubb mcp` の削除（5.32.0）に伴い無くなった。
- 5.20.0 のページにあった `command` / `kubbVersion` 等のフィールド名は 5.40.0 の `kubb.*` 属性名に置き換わっている。

## Related

- [introduction.md](./introduction.md)
- [troubleshooting.md](./troubleshooting.md)
