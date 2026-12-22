# Server Limits（DoS 上限・タイムアウト）

`Server` の上限・タイムアウトを設定するビルダーメソッドと、現在値を読む `Server::limits` / `ServerLimits`。

## Signature / Usage

```rust
use std::time::Duration;
use fandhe_backend_core::{Server, ServerLimits};

let server = Server::new()
    .max_connections(64)
    .body_read_timeout(Duration::from_secs(120))
    .linger_timeout(Duration::from_millis(500));
let limits: ServerLimits = server.limits();
assert_eq!(limits.max_connections, 64);
assert_eq!(limits.listen_backlog, 1024);
```

## Options / Props

ビルダーメソッド（すべて `self` を消費して返す）:

| Name | Default | Description |
|------|---------|-------------|
| `max_connections(usize)` | 10,000 | 同時接続数上限。`0` は `1` に切り上げ、`u32::MAX`（32-bit では `Semaphore::MAX_PERMITS`）で切り詰め |
| `listen_backlog(u32)` | 1024 | v0.7.0 で追加。`bind` と `rebind`（per-core 含む）に効く。実効値は `net.core.somaxconn` で頭打ち |
| `max_connection_lifetime(Duration)` | 300s | 1 接続の総生存期間。応答の送信中に達しても閉じる（まとめて送る応答は送信開始から `min(30 秒, この値)` を必ず残す） |
| `max_requests_per_connection(usize)` | 1,000 | keep-alive 1 接続あたりの最大リクエスト数 |
| `max_body_bytes(usize)` | 1 MiB | 超過は 413 |
| `max_chunk_count(usize)` | 16,384 | v0.7.3 で追加。chunked 本文のチャンク数上限（終端は数えない）。超過は 400。`max_body_bytes` を変えても変わらない |
| `read_timeout(Duration)` | 30s | keep-alive の次リクエスト待ちとヘッド読み取りの期限。本文の段階では「1 バイトも届かない時間」の上限 |
| `body_read_timeout(Duration)` | 未設定 | v0.8.0 で追加。本文の期限をヘッドと分ける（ヘッド読了から数え、延びない） |
| `read_timeout_resets_at_first_byte(bool)` | `false` | v0.8.0 で追加。使い回し接続で次の要求の最初のバイトが届いた時点で期限を 1 回取り直す |
| `linger_timeout(Duration)` | 2s | v0.7.1 で追加。エラー応答などの後、残りの入力を読み捨てる時間の上限。`ZERO` で無効 |
| `linger_max_bytes(usize)` | 16 MiB | v0.7.1 で追加。読み捨てる最大バイト数。`0` で無効 |
| `keep_alive(bool)` | `true` | `false` は常に `Connection: close` |
| `shutdown_grace_period(Duration)` | 30s | graceful shutdown の in-flight 完了待ち上限 |
| `streaming_write_resets_on_progress(bool)` | `false` | v0.7.3 で追加。ストリーミング書き込み 1 回ごとの 30 秒を「30 秒間 1 バイトも書けないとき」に変える |

`ServerLimits`（`Server::limits` の戻り値、`#[non_exhaustive]`）の公開フィールド: `max_connections: usize`、`listen_backlog: u32`、`max_connection_lifetime: Duration`、`max_requests_per_connection: usize`、`max_body_bytes: u64`、`max_chunk_count: u64`、`read_timeout: Duration`、`body_read_timeout: Option<Duration>`、`read_timeout_resets_at_first_byte: bool`、`linger_timeout: Duration`、`linger_max_bytes: usize`、`keep_alive: bool`、`shutdown_grace_period: Duration`、`write_timeout: Duration`、`rebind_backlog_drain_limit: usize`、`streaming_channel_capacity: usize`、`streaming_write_resets_on_progress: bool`。

## Notes

- 本文が期限内に読み終わらない、または `read_timeout` の間 1 バイトも届かないと 408 + `Connection: close`。`body_read_timeout` 未設定時は 408 を待たずに 1 回だけ書き、読み捨てない。ヘッド・待機の期限切れは無応答で閉じる
- 読み捨て（linger）の対象: 読み取り誤り（400・408・413・431・501・505）への応答後、未読入力が残る `Connection: close` 応答、Upgrade への 503 / 501。実効値は `read_timeout` と生存期間の残りとの最小。読み捨て中も `max_connections` の枠を 1 つ使う
- `read_timeout_resets_at_first_byte(true)` では、待機とヘッドで枠を握れる時間が最大約 2 × `read_timeout` になる
- まとめて送る応答の送信にも時間の上限がある（v0.7.2）。接続の残り生存期間内に送り終えなければ接続を閉じるため、遅い回線への大きな応答は途中で切れることがある
- ストリーミング応答の期限は [StreamingResponse](./streaming-response.md)
- Migration (v0.6 → v0.7): 本文を読み切らないエラー応答の後は最大 `linger_timeout` 接続が残る（旧動作は `linger_timeout(Duration::ZERO)`）。まとめて送る応答に送信期限が付いた
- Migration (v0.7 → v0.8): 本文の期限切れは無応答の切断から 408 に変わった。`ServerLimits::body_read_timeout` は `Option<Duration>`
- Source: https://docs.rs/crate/fandhe-backend-core/0.8.1/source/src/server.rs （0.8.1 / git `285983d2d`、2026-12-22 取得）

## Related

- [Server](./server.md)
- [BoundServer](./bound-server.md)
