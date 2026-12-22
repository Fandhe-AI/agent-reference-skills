# graceful shutdown

fandhe-backend は `BoundServer::run_until(shutdown)` により graceful shutdown を提供する。シャットダウンシグナルを受けると新規接続の受理を止め、処理中（in-flight）のリクエスト・接続の完了を上限時間まで待ってから終了する。

## Signature / Usage

```rust,ignore
use fandhe_backend_core::Server;

let server = Server::new()
    .handler(router)
    .shutdown_grace_period(std::time::Duration::from_secs(10));
let bound = server.bind("127.0.0.1:3001").await?;

bound
    .run_until(async {
        tokio::signal::ctrl_c()
            .await
            .expect("Ctrl-C シグナルハンドラの登録に失敗しました");
        println!("シャットダウンシグナルを受信しました");
    })
    .await
```

```bash
cargo run --example graceful_shutdown -p fandhe-backend-core
curl -v http://127.0.0.1:3001/    # 200 応答
# Ctrl-C を送ると新規接続の受理を止め、in-flight 完了を待って終了する
```

## Options / Props

| API | 役割 |
|-----|------|
| `BoundServer::run_until(shutdown)` | `shutdown` Future が完了するまで accept ループを回し、完了後に graceful shutdown シーケンスを実行する |
| `Server::shutdown_grace_period(grace)` | in-flight 完了待ちの上限時間を設定する（既定 30 秒） |
| `BoundServer::run()` | 従来 API。`run_until(std::future::pending::<()>())` への薄い委譲（後方互換） |

## Notes

- `run` / `run_until` は呼び出した時点を開始とみなす。rebind する場合は `tokio::spawn(bound.run())` の形にする（開始前の `rebind` は `Err`）
- shutdown シーケンス: (1) accept 停止（shutdown フラグを立てリスニングソケットを drop、以降の新規接続は OS レベルで拒否） → (2) in-flight 完了待ち（`shutdown_grace_period` 既定 30 秒を上限に全 in-flight 接続の完了を待ち、処理中のリクエストは完走させつつ以後の応答には `Connection: close` を付ける） → (3) 上限超過時は残存接続を強制クローズ（フェイルクローズ）し、その後に `DiagnosticEvent::ShutdownGraceExceeded { grace }` を `Server::diagnostics` のシンクへ通知する（既定シンクは stderr への警告 1 行）
- v0.4.2（イシュー #720）で grace 超過の通知経路が変わった。v0.4.0 以前は警告ログ（`eprintln!`）を出してから強制クローズしていたが、v0.4.2 では強制クローズの確定後に診断シンクへ通知する。利用側シンクの異常・遅延が有界時間でのクローズを妨げない。rebind による旧世代 drain の grace 超過も同様に、強制クローズ後に `DiagnosticEvent::RebindDrainGraceExceeded { grace }` を通知する。`grace` はいずれも `Server::shutdown_grace_period` の値。イベント・シンクの詳細は [Diagnostics](../core/diagnostics.md) を参照
- `ShutdownGraceExceeded` の通知待ち: 既定シンク（`Server::diagnostics` 未呼び出し）は `run_until` の返却前に同期的に通知を完了する。カスタムシンクは OS スレッドへ切り離して最大 200ms だけ完了を待ち、超過時は待たずに返る。このため通知直後にプロセスが終了すると通知が失われうる。シンクは非ブロッキングで実装すること
- どちらの経路でも `run_until` は `shutdown_grace_period` + ε 以内に必ず `Ok(())` で戻る
- `shutdown` は `Future<Output = ()>` であれば何でもよい。シグナル源（Ctrl-C・SIGTERM・管理エンドポイント等）はコアで扱わず利用者が任意の Future として渡す設計（`tokio` の `signal` feature をコアの依存に持ち込まないための pay-for-what-you-use）
- shutdown フラグ受信後に到着した WebSocket 等の Upgrade リクエストは委譲せず 503 で拒否する（grace 強制クローズの管理外となる detached セッションを増やさないため）
- v0.3.0（#491/#493）で、shutdown 前に委譲済みの WebSocket セッションが grace 超過時の強制 abort 対象外だった既知の限界は解消済み。コアが世代キャンセルシグナル（最終 shutdown・rebind 世代 drain）を Upgrade 委譲済みの WS タスクへ配線し、close code 1001 の正常 Close ハンドシェイクと有界ドレイン（`WebSocketConfig::with_close_grace`、既定 10 秒）で終端する
- v0.4.0（issue #518）で drain 中の idle keep-alive 接続（次リクエスト待ちで読み取りブロック中の接続）の扱いが公開契約化された: (a) drain 開始を理由に強制クローズしない（shutdown フラグを立てるのみで read 待ちは中断しない） (b) grace 期限内に到着した後続リクエストは拒否せず受理し完走を待つ（応答には `Connection: close` を付与）が、grace 超過時は上記 (3) の強制クローズ（および診断通知）が優先され中断され得る (c) Upgrade リクエストは例外として 503 で拒否する（(b) の対象外） (d) いずれの経路でも `shutdown_grace_period` + ε 以内に必ず閉じる（有界クローズのフェイルセーフ）
- 稼働中の listener をダウンタイムなしで差し替える `BoundServer::rebind_handle()` / `RebindHandle::rebind(addr)`（#485）も同じ世代キャンセルシグナルの仕組みに乗る。rebind 時は旧世代の in-flight 接続・WS タスクが上記の有界ドレインで片付けられてから新 listener に切り替わる
- accept エラー（`ECONNABORTED`・fd 枯渇等）は一過性として扱い、`run_until` を終了させず短い待機の後に accept を再試行する（1 件のエラーでリスナー全体が停止しない可用性設計）
- `run()` は `run_until` への薄い委譲として残っており既存の `run()` 利用箇所は無変更のまま動作する。新規コードでは `run_until` の利用を推奨する
- `run` / `run_until` の Future 自体を `tokio::select!` 等で外部キャンセル（drop）した場合、graceful shutdown のシーケンスは動かない（ランタイムごと終わる場合を除く）。WebSocket の委譲済みセッションは 1001 を送り `close_grace` を上限に閉じる。HTTP の接続タスクは独立して続き `Connection: close` にもならない。WebRTC の `PeerConnection` は閉じずレジストリに残る。grace 上限の強制クローズも働かない。確実に片付けるには `shutdown` Future の完了で止める
- エラー応答の後や `Connection: close` で閉じる際に未読入力が残る接続は、読み捨て（`Server::linger_timeout`、既定 2 秒以内）も待つ
- 終了時に accept キューで待っていた接続は、受け付けて `Connection: close` で応答してから閉じる（v0.8.0、最大 1,024 件）
- 利用側アプリで `tokio::signal` を使う場合は自分の `Cargo.toml` で tokio の `signal` feature を有効にする（fandhe-backend 側では dev-dependencies 限定でコアの依存グラフには現れない）
- Source: https://github.com/Fandhe-AI/fandhe-backend/blob/285983d2d/docs/guide/graceful-shutdown.md （v0.8.1、2026-12-22 取得）

### Cloud Run での猶予

Cloud Run では `PORT`（`1..=65535`、未設定のみ 8080）を `0.0.0.0` で待ち受け、停止の合図は SIGTERM（`tokio::signal::unix::signal(SignalKind::terminate())`）で、10 秒後に SIGKILL される。`shutdown_grace_period` に猶予超過時の診断通知待ち（最大 200ms）と出力完了待ちを足して 10 秒未満にする（公式 example は 8 秒）。`StderrDiagnostics` の同期 `eprintln!` が終了を塞がないよう、`Server::diagnostics` で有界チャネルへ `try_send` するシンクを登録する。SIGTERM は PID 1 に届くため、Dockerfile は exec 形式で起動する。実行可能な完全例は `crates/core/examples/cloud_run.rs`。

```dockerfile
CMD ["/app/server"]
```

## Related

- [streaming](./streaming.md)
- [extension-points](./extension-points.md)
- [RebindHandle](../core/rebind-handle.md)
- [Diagnostics](../core/diagnostics.md)
