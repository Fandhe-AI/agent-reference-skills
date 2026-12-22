---
source: https://docs.rs/fandhe-ai-backend-cpu/0.18.3/fandhe_ai_backend_cpu/
---

# backend-cpu

`tensor-core` の計算グラフノードを CPU カーネルへ変換して実行するバックエンド。Rayon による並列化を利用する。

- crate 名: `fandhe-ai-backend-cpu`（docs.rs `fandhe-ai-backend-cpu/0.18.3`）

## Signature / Usage

```rust
use fandhe_ai_backend_cpu::CpuBackendOps;
use fandhe_ai_tensor_core::BackendOps;

let ops: &dyn BackendOps = &CpuBackendOps;
```

## Options / Props

モジュール構成:

| Module | Description |
| --- | --- |
| `gemm` | naive / blocked / parallel の 3 種の GEMM 実装 |
| `gemm_blis` | BLIS/GotoBLAS2 5-loop モデル。実行時 CPU 機能検出（NEON/AVX2/AVX-512） |
| `gemm_blis_bias_act` | bias 加算・活性化関数を融合した epilogue 付き GEMM |
| `fused_elementwise` | レジスタベースの単一パス elementwise 演算チェーン実行 |
| `memory` | CPU メモリ操作（確保・アップロード/ダウンロード・統計） |
| `reduction` | sum / max / mean の軸指定 reduction 演算 |
| `rmsnorm` | NEON + Rayon 並列化による融合 RMSNorm forward |
| `softmax` | NEON + Rayon 並列化による融合 softmax forward（0.11.0 で `run_log_softmax_f32` も再エクスポート） |
| `layer_norm` | LayerNorm forward（`LayerNormError` / `run_layer_norm_f32`。0.3.0 には無かった公開モジュール） |
| `linalg` | 線形代数（`LinalgError`。0.3.0 には無かった公開モジュール） |
| `gemm_blis::infer_scope`（`gemm_blis` の公開サブモジュール） | 0.14.0 → 0.17.2 で追加。推論経路の中だけ `jobs_per_worker = 1` を効かせる opt-in ゲート（`enter_inference_scope` / `InferenceScopeGuard`・`infer_scope_jpw1_report`・`override_infer_scope_jpw1_for_scope`。facade の推論本体〈`Sequential::predict` 系〉が使い、学習は対象外）。同版で `gemm_blis::microkernel::{avx2, avx512, sme}` の公開 `kernel_unchecked` / `kernel_unchecked_with_ldc` は公開面から外れた |
| `conv_pool_fused` | 0.18.0 で追加。`Var::conv1d_relu_masked_max` の CPU 実装（im2col なしの 1 パス順伝播と疎な逆伝播。eager 合成と `to_bits` 一致する契約） |
| `conv_bwd_dx_fused` | 0.18.0 で追加。conv 逆伝播の入力側勾配を、`d_col` 全体を確保せず小さなスクラッチで求める（従来の経路と bit 一致） |
| `parity` | バックエンド間の数値精度検証ユーティリティ。0.11.0 → 0.14.0 で許容誤差定数 `RELATIVE_TOLERANCE` / `ABSOLUTE_RESCUE_THRESHOLD` を `tensor-core::tolerance` から再エクスポートする |

0.14.0 のクレートルートには、このほか `BatchNormError` / `run_batch_norm_infer_f32` / `run_batch_norm_train_f32`、診断用のレポート型（`Gb10AffinityReport` / `SmallShapeCapReport` / `SmeReport` / `ThreadLimitReport` と対応する `*_report` 関数）が再エクスポートされている。`batch_norm` / `pooling` / `rnn_cell` / `sort_topk` / `unique` / `gather_scatter` などの実装モジュールは非公開。0.14.0 の公開モジュールは 0.11.0 と同じ 10 個（0.18.3 は上の 2 件を足して 12 個）で、`gemm_blis` に内部モジュール（`prepack`・`small_m`・`jobgrid_probe` ほか）が、クレート直下に非公開の `paged_kv`（デバイス常駐 KV の CPU 参照実装）が加わった。

主要な型:

| Name | Kind | Description |
| --- | --- | --- |
| `CpuBackendOps` | struct | `BackendOps` のゼロサイズ実装 |
| `CpuDeviceProvider` | struct | `std::thread::available_parallelism` 経由で論理コア数を公開するデバイスプロバイダ |
| `CpuMemory` | struct | `Arc<AllocationTracker>` を使うメモリ操作トラッカー |

## Notes

- 0.18.x では非公開の実装として、conv 逆伝播の dW・db の f64 縮約の並列化（逐次版と bit 一致）と、記録と再生の encode-only 部品（`BackendOps::*_tracked`。非公開・既定 OFF の機能向け）が加わった
- 公式が非サポートと明言する内部 crate。アプリケーションからは `fandhe-ai` 公開 API を使う
- CUDA/Metal との数値一致は複合許容誤差（相対誤差 <1e-3 または絶対誤差 <1e-5）で検証される（`parity` モジュール）
- Source: https://docs.rs/fandhe-ai-backend-cpu/0.18.3/fandhe_ai_backend_cpu/（0.18.3, 取得日 2026-12-22）
- 境界チェックは最適化のための省略対象にしない方針（すべての実装で FMA ベースの GPU 互換演算を維持）

## Related

- [tensor-core](./tensor-core.md)
- [backend-cuda](./backend-cuda.md)
- [backend-metal](./backend-metal.md)
