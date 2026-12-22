# BoundServer

`Server::bind` が返す、リスニングソケットを保持した状態のサーバ。accept ループを回し、コネクションごとに接続処理タスクを spawn する。

## Signature / Usage

```rust
let bound = server.bind("127.0.0.1:3000").await?;
bound.run().await
```

graceful shutdown 付き:

```rust
use std::time::Duration;

let bound = server.bind("127.0.0.1:3000").await?;
bound.run_until(async {
    tokio::signal::ctrl_c().await.ok();
}).await
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `local_addr()` | `-> io::Result<SocketAddr>` | バインドしたローカルアドレスを返す（`0` ポート指定時の実ポート確認用） |
| `run()` | `fn(self) -> impl Future<Output = io::Result<()>>` | shutdown 手段を持たない `run_until(std::future::pending())` の薄いラッパー |
| `run_until(shutdown)` | `fn(self, F: Future<Output = ()>) -> impl Future<Output = io::Result<()>>` | `shutdown` 完了まで accept ループを回し、その後 graceful shutdown シーケンスを実行する |
| `rebind_handle()` | `-> RebindHandle`（v0.3.0 で新設、issue #485） | 稼働中の listener を無停止で差し替えるためのハンドルを返す |

## Notes

- 同時接続数は `Server::max_connections` の `Semaphore` で強制する。上限中は新規 `accept` 自体を保留し、あふれた接続は listen backlog に滞留させる（あふれた分は OS 側で拒否）
- accept エラー（`EMFILE`/`ENFILE` 等の一過性エラー）ではループを終了させず、`ACCEPT_ERROR_BACKOFF`（10ms）待って次の accept を再試行する
- `run_until` の graceful shutdown シーケンス: 1) accept 停止（shutdown フラグを立てリスナーを drop）、2) in-flight 完了待ち（`shutdown_grace_period` を上限に全 permit の解放を待つ）、3) 上限超過時は残存タスクを強制 abort
- shutdown_flag 受信後は `UpgradeHandler` がマッチする新規リクエストも 503 で拒否する
- `run_until` の Future 自体が外部キャンセルされても in-flight 接続は abort されず、独立タスクとして完走する（`CancelSafeJoinSet` による）
- v0.3.0（#491/#493）で解消: Upgrade 委譲済みの WebSocket タスクも、コアが配線した世代キャンセルシグナルにより shutdown 時に close code 1001 の正常 Close ハンドシェイクと有界ドレインで終端する。grace 超過時の強制 abort 対象外という既知の限界は撤廃された
- v0.4.0（issue #518）で drain 中の idle keep-alive 接続（次リクエスト待ちで読み取りブロック中の接続）の扱いが公開契約化された: (a) drain 開始を理由に idle 接続を強制クローズしない（shutdown フラグを立てるのみで read 待ち自体は中断しない）。(b) grace 期限内に到着した後続リクエストは拒否せず受理し完走を待つ（応答には `Connection: close` を付与）が、grace 超過時は上記シーケンス 3) の強制 abort が優先され中断され得る。(c) `UpgradeHandler` がマッチする Upgrade リクエストは例外として 503 で拒否する。(d) 上記いずれの経路でも接続は `shutdown_grace_period` + ε 以内に必ず閉じる（有界クローズのフェイルセーフ）
- accept ループは multi_thread ランタイムでは tokio の worker タスクで回る（v0.7.0）。呼び出し側の `task_local!` / tracing span は引き継がれない
- `run` / `run_until` は呼び出した時点（await 前）を開始とみなす。開始前の `RebindHandle::rebind` は `Err`
- 終了時に accept キューで待つ接続は、受け付けて `Connection: close` で応答してから閉じる（最大 1,024 件、v0.8.0）
- 正常応答で閉じる際に未読入力が残れば、`linger_timeout` / `linger_max_bytes` の範囲で読み捨てる（[Server Limits](./server-limits.md)）
- 外部キャンセル（drop）では graceful shutdown のシーケンスは動かない（[graceful shutdown ガイド](../guides/graceful-shutdown.md)）
- Migration (v0.6 → v0.7): accept ループが呼び出し側とは別タスクになった
- Migration (v0.7 → v0.8): `run` / `run_until` は `async fn` から `impl Future` を返す fn になった（`.await` 側は変更不要）。`tokio::spawn(async move { bound.run().await })` の直後に `rebind` する形は `tokio::spawn(bound.run())` に書き換える
- Source: https://docs.rs/crate/fandhe-backend-core/0.8.1/source/src/server.rs （0.8.1 / git `285983d2d`、2026-12-22 取得）

## Related

- [Server](./server.md)
- [Handler](./handler.md)
- [RebindHandle](./rebind-handle.md)
