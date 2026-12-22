# per-core の容量計画と切り戻し

実験 feature `unstable-per-core`（N ワーカ起動、semver 対象外・Linux だけ）を運用する人向けの、容量計画と既定構成への切り戻し。

## Signature / Usage

同じ `Server` 構成のまま、起動時の設定で入口だけを切り替えられる作りにしておく（切り戻しを再起動だけで行う前提）:

```rust
use fandhe_backend_core::Server;
use fandhe_backend_core::per_core::PerCoreConfig;

fn build() -> Server {
    Server::new()
}

fn main() -> std::io::Result<()> {
    let addr = "127.0.0.1:3000";
    if std::env::var("FANDHE_MODE").as_deref() == Ok("default") {
        let rt = tokio::runtime::Builder::new_multi_thread().enable_all().build()?;
        rt.block_on(async { build().bind(addr).await?.run().await })
    } else {
        build().bind_per_core(addr, PerCoreConfig::new())?.run()
    }
}
```

## Options / Props

| 切り戻しの条件（ADR-3 の案の段階） | 手順 |
|------|------|
| 圧縮 p99 の悪化の再現、許容差の超過、`PerCoreWorkerLoopLag` の多発、接続断・RST の増加 | 設定を既定へ切り替え（`FANDHE_MODE=default`）→ SIGTERM で graceful shutdown → 同じバイナリを再起動（再ビルド不要）→ `/health` 等で確認 |

## Notes

- 上の例の `run()` は SIGTERM で graceful shutdown しない。本番では `run_until` に配線する（フレームワークは SIGTERM を扱わない）
- ワーカあたりの飽和値は **本実装では未実測**。スパイク実測（ワーカ 2・2 コア固定）は keep-alive 小応答で約 257k RPS（2 ワーカ合計）、毎回張り直しで約 67k RPS。他の環境へ一般化しない
- 主指標は `PerCoreServer::stats_handle().snapshot()` の **最大ワーカの `busy_ratio`**（平均では見ない）。補助は `connection_imbalance()`・`busy_imbalance()`・`poll_lag`・`max_poll_lag` と診断 `PerCoreWorkerLoopLag` / `PerCoreWorkerStopped`
- 余裕（暫定）: 均等負荷で測った飽和 RPS に対して少なくとも約 4 割（偏り負荷では per-core 自身の均等負荷比 -41%、gzip で -48%）
- 統計を HTTP で公開しない。bind はループバック等に限定し、rebind のアドレスへリクエスト由来の値を渡さない
- 既定の入口との違い: 同期 API（tokio の外から呼ぶ）、`Server::webrtc` と併用不可、blocking プール既定はワーカあたり 2、`max_connections` は全体で 1 つ、ワーカ停止で fail-fast
- Source: https://github.com/Fandhe-AI/fandhe-backend/blob/285983d2d/docs/guide/per-core-capacity.md （v0.8.1、2026-12-22 取得）

## Related

- [Per-core API](../core/per-core.md)
- [build-optimization](./build-optimization.md)
