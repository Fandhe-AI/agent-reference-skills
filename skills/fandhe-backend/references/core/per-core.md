# Per-core（実験 feature `unstable-per-core`）

接続を専用スレッド上の N ワーカへ配って動かす実験的な起動経路（v0.7.0 で追加）。API と挙動は **semver の対象外**で予告なく変わる。**動くのは Linux だけ**で、他の OS では `bind_per_core` が `ErrorKind::Unsupported` を返す。既定は無効。

## Signature / Usage

```rust
use std::num::NonZeroUsize;
use fandhe_backend_core::Server;
use fandhe_backend_core::per_core::PerCoreConfig;

// tokio ランタイムの外（同期コンテキスト）から呼ぶ
let config = PerCoreConfig::new().workers(NonZeroUsize::new(2).unwrap());
let server = Server::new().bind_per_core("127.0.0.1:3000", config)?;
server.run()?;
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `PerCoreConfig::new()` | `-> Self` | 既定（ワーカ数は自動） |
| `workers(NonZeroUsize)` | `-> Self` | ワーカ数。`MAX_WORKERS`（1024）超は `bind_per_core` が `InvalidInput` |
| `max_blocking_threads_per_worker(NonZeroUsize)` | `-> Self` | blocking プール上限（既定 2、最大 1024） |
| `loop_lag_threshold(Duration)` | `-> Self` | ループ遅延の診断閾値（既定 100ms、50ms〜60s、範囲外は `InvalidInput`） |
| `PerCoreServer::local_addr()` / `worker_count()` | `-> io::Result<SocketAddr>` / `-> &WorkerCount` | bind 先と決定したワーカ数 |
| `PerCoreServer::stats_handle()` | `-> PerCoreStatsHandle` | `snapshot()` で `PerCoreStats`。`run` の前に取る |
| `PerCoreServer::rebind_handle()` | `&mut self -> PerCoreRebindHandle` | `run` の前に取る。`rebind(addr)` は同期 API |
| `PerCoreServer::run()` / `run_until(shutdown)` | `-> io::Result<()>` | 呼び出しスレッドを塞ぐ。`run` は停止手段を持たない |
| `PerCoreStats` | `workers()` / `connection_imbalance()` / `busy_imbalance()` | ワーカごとの統計と偏り（最大 / 平均、`Option<f64>`） |

## Notes

- 有効化は `fandhe-backend-core` の `features = ["unstable-per-core"]`
- tokio ランタイムの内側からの呼び出しは `Err`。`Server::webrtc` とは併用できない
- `max_connections` は全ワーカ共通の 1 つの上限。ワーカが停止すると fail-fast で `run_until` が `Err`
- `PerCoreRebindHandle::rebind` は bind 失敗時に旧 listener へ影響せず、`run` / `run_until` 前は待たずに `Err`
- 診断は `DiagnosticEvent` の `PerCoreWorkersResolved` / `PerCoreWorkerStopped` / `PerCoreWorkerLoopLag`
- 運用は [per-core の容量計画と切り戻し](../guides/per-core-capacity.md)
- Migration (v0.7 → v0.8): `PerCoreRebindHandle::rebind` は `run` / `run_until` 前に呼ぶと `Err`
- Source: https://docs.rs/crate/fandhe-backend-core/0.8.1/source/src/per_core.rs （0.8.1 / git `285983d2d`、2026-12-22 取得）

## Related

- [Server](./server.md)
- [Diagnostics](./diagnostics.md)
