# core

| Name | Description | Path |
|------|-------------|------|
| BoundServer | `Server::bind` が返す accept ループ本体 | [bound-server.md](./bound-server.md) |
| Diagnostics | ライブラリ内部の実行時診断送信先を差し替えるシンク（v0.4.2） | [diagnostics.md](./diagnostics.md) |
| Extension Points | 4 拡張点・plugin シームの全体フロー | [extension-points.md](./extension-points.md) |
| GateContext | `RequestGate::check` に渡される接続情報。accept したソケットの実 peer address を gate 実装から参照可能にする | [gate-context.md](./gate-context.md) |
| Handler | 最終応答を生成する既定ハンドラ拡張点 | [handler.md](./handler.md) |
| Interceptor | リクエスト差し替え・レスポンス書き換えフック（v0.2.0） | [interceptor.md](./interceptor.md) |
| Middleware | リクエスト/レスポンス観測専用フック | [middleware.md](./middleware.md) |
| RebindHandle | 稼働中サーバの listener を accept loop を止めずに差し替えるハンドル。`BoundServer::rebind_handle()` で取得する | [rebind-handle.md](./rebind-handle.md) |
| RouterStreamingExt | `Router` にストリーミングルートを登録する拡張 trait（v0.8.0） | [router-streaming.md](./router-streaming.md) |
| Per-core | 実験 feature `unstable-per-core` の N ワーカ起動 | [per-core.md](./per-core.md) |
| Server Limits | DoS 上限・タイムアウトと `ServerLimits` | [server-limits.md](./server-limits.md) |
| RequestGate | 早期拒否可能な拡張点（フェイルクローズ） | [request-gate.md](./request-gate.md) |
| Server | 4 拡張点・既定ハンドラを登録するビルダー | [server.md](./server.md) |
| StreamingResponse / BodyWriter | chunked ストリーミング送信の opt-in API | [streaming-response.md](./streaming-response.md) |
| UpgradeHandler | 長時間接続への委譲判定拡張点 | [upgrade-handler.md](./upgrade-handler.md) |
