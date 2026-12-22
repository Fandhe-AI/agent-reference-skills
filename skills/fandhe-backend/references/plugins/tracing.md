# tracing

可観測性（サンプリング付きトレーシング）プラグイン（TASK-10.1）。REQ-10 の PoC-10 実測（サンプリングなしで RPS 最大 63.0% 劣化、非同期 I/O 化のみでも RPS 劣化 31.6%・p95 悪化 61.7%）を踏まえ、`Middleware` 拡張点上で一定割合のみ span/event を記録する。

- feature 名: `tracing`
- crate 名: `fandhe-backend-plugin-tracing`（crates/plugin-tracing）
- 配線パターン: Middleware 型（`TracingMiddleware` アダプタがコア側 `crates/core/src/server.rs` に存在、`Middleware` trait 上の実装）

## Signature / Usage

`Server::tracing(config)`（コア側 API、`tracing` feature 限定）へ `TracingConfig` を渡すと、コア既存の `middlewares: Vec<Box<dyn Middleware>>` へ `TracingMiddleware` が push される。ログ出力の初期化は `init_tracing` を利用側が呼ぶ。

```rust,ignore
let _guard = fandhe_backend_plugin_tracing::init_tracing(TracingOutput::Stdout);
// _guard はプロセス終了までスコープを保持し続ける
```

```rust,ignore
pub fn init_tracing(output: TracingOutput) -> WorkerGuard;

impl TracingLayer {
    pub fn new(config: &TracingConfig) -> Self;
    // v0.7.0 で status を追加
    pub fn record_response(&self, head: &RequestHead, status: u16, elapsed: Duration);
}

// v0.2.0 で公開
impl Sampler {
    pub const fn new(interval: NonZeroU64) -> Self;
    pub fn should_sample(&self) -> bool;
}
```

## Options / Props

`TracingConfig`（型は `TracingConfig` の `pub` フィールドに対応）。

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| `sample_interval` | `NonZeroU64` | `100`（`DEFAULT_SAMPLE_INTERVAL`、100 リクエストに 1 回記録） | サンプリング間隔。`1` で全件記録 |
| `exclude_paths` | `Vec<String>`（`exclude_path(path)` で追記） | 空（全パスがサンプリング対象） | 記録対象から除外するパスの集合（クエリ文字列除去後のパスと完全一致で照合） |

`exclude_paths` はクエリ文字列除去後のパスと完全一致（バイト単位、プレフィックス一致・glob 非対応）で照合し、サンプラーのカウンタ消費より前に判定される。

`TracingOutput`（`init_tracing` の引数）: `Stdout`（既定、唯一の選択肢。ファイル出力はスコープ外）。

## Notes

- これは Rust 製 fandhe-backend の API であり、JS/TS の `hono` や Go の `go-echo` の同名機能（トレーシングミドルウェア）とは別物
- 記録フィールドは `method`・`path`・`status`・`elapsed_ms` の 4 つに限定（`status` は v0.7.0 で追加。`Interceptor::map_response` 適用後に実際に送出した値）。ヘッダ値（`Authorization`/`Cookie` 等）・ボディ・クエリ文字列は一切記録しない。`path` はクエリ文字列（`?` 以降）を必ず除去してから記録する。制御文字（C1・U+0085 を含む）・U+2028〜U+202E・U+2066〜U+2069・`\\` は `\\u{85}` の形にエスケープする（C1・U+2028・U+2029 は v0.7.3、双方向の書式文字と `\\` は v0.8.0 で追加）
- `init_tracing` の戻り値 `WorkerGuard` はプロセス終了までスコープを保持すること。drop すると非同期 writer のフラッシュスレッドが停止し以降のログが失われる
- 非同期・バッファ済み writer は lossy（バックプレッシャ時にイベントを黙って破棄する）。欠落を許容できないログには不向き
- 記録は応答時の 1 イベントに統合済み（TASK-10.2、span は生成しない）
- `Sampler`（v0.2.0 で `pub` 公開）: `interval` 回に 1 回だけ `true` を返す単体のサンプリングカウンタ（`AtomicU64` の `fetch_add` で原子的に判定、複数スレッドから同時呼び出し可）。`TracingLayer` 内部の実装をそのまま外部から再利用したい場合に使う
- 応答が完走しなかった要求（Upgrade 委譲・書き込み失敗・ストリーミング打ち切り・パースエラー応答等）は記録されない
- Migration (v0.6 → v0.7): `TracingLayer::record_response` を直接呼ぶコードは第 2 引数に `status: u16` を足す（`Server::tracing` だけを使うコードは変更不要）。ログを行の形で解析している場合は `status` の追加に対応する
- Migration (v0.7 → v0.8): `\` を含む path の出力が `\u{5c}` に変わる。ログを照合している場合は期待値を合わせる（`exclude_paths` の照合は変わらない）
- 出典: https://docs.rs/crate/fandhe-backend-plugin-tracing/0.8.1/source/src/layer.rs（0.8.1、git 285983d2d、取得 2026-12-22）

## Related

- [cors](./cors.md)
- [hub-wiring](./hub-wiring.md)
