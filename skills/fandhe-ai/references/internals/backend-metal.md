---
source: https://docs.rs/fandhe-ai-backend-metal/0.18.3/fandhe_ai_backend_metal/
---

# backend-metal

`tensor-core` の計算グラフノードを Metal カーネルとして実行する macOS 専用バックエンド。`wgpu` のような抽象層を経由せず `objc2-metal` を直接バインドする。

- crate 名: `fandhe-ai-backend-metal`（docs.rs `fandhe-ai-backend-metal/0.18.3`）
- 依存: `fandhe-ai-tensor-core`, `half`, `objc2`, `objc2-foundation`, `objc2-metal`

## Signature / Usage

```rust
use fandhe_ai_backend_metal::MetalContext;
use fandhe_ai_tensor_core::BackendOps;

// cfg(target_os = "macos") を要求。objc2 FFI バインディングのため
let ctx = MetalContext::new();
```

## Options / Props

モジュール構成:

| Module | Description |
| --- | --- |
| `pad` | 行列を 8 の倍数へパディングするユーティリティ（`simdgroup_matrix` の 8x8 ハードウェア行列命令向け）。FFI 非依存の純粋関数のため Linux CI でもコンパイル可 |
| `tile` | GEMM カーネルの動的タイル選択（BM/BN/BK/WM/WN、occupancy を考慮）。同じく FFI 非依存。0.11.0 では `GemmRoute` / `SplitKParams` / `SplitKPlan` / `select_route_for_device` / `should_split_k` も再エクスポートされる |

0.3.0 の公開モジュールは `buffer` / `context` / `device` / `elementwise` / `error` / `gemm` / `half_buffer` / `memory` / `ops` / `pad` / `pipeline` / `rmsnorm` / `softmax` / `tile` だった。0.11.0 では次が追加され、0.14.0 には 0.11.0 に無い 5 モジュール（`linalg` / `linalg_model` / `linalg_kernel` / `paged_kv_model` / `relu_mask_model`。計 60 モジュール）がある（`lib.rs` の `pub mod`）。

| Module 群 | Description |
| --- | --- |
| `bce` / `huber` / `kl_div` / `mse` / `nll` / `log_softmax_backward` / `layer_norm` / `batch_norm` / `norm_backward` / `rnn_cell` | 損失・正規化・RNN セルのカーネル（`MetalBce` / `MetalHuber` / `MetalKlDiv` / `MetalMse` / `MetalNll` / `MetalLogSoftmaxBackward` / `MetalLayerNorm` / `MetalBatchNorm` / `MetalNormBackward` / `MetalRnnCell` として再エクスポート） |
| `reduce` / `scan` / `sort` / `unique` / `gather_scatter` / `pooling` / `im2col` / `interpolate` / `constant_pad` / `cast` | 縮約・scan・ソート・unique・gather/scatter・pooling・im2col・補間・パディング・dtype 変換（`MetalReduce` / `MetalSort` / `MetalUnique` / `MetalGatherScatter` / `MetalPooling` など） |
| `*_model` / `layout` / `index_buffer` / `cast_buffer` | 各カーネルのモデル（形状・ディスパッチ計画）とバッファ補助 |
| `split_k_runtime` / `fixed_cost_diag` / `soft_f64` / `typed_bf16_convert` / `adam_model` / `fused_elementwise` | split-K 実行時・固定コスト診断・f64 ソフト実装・bf16 変換・Adam モデル・融合 elementwise |
| `linalg` / `linalg_model` / `linalg_kernel` | 0.11.0 → 0.14.0 で追加。GPU 線形代数（`solve` / `inv` / `det` / `cholesky` / `qr`）の内部 opt-in ゲート（`set_gpu_linalg_enabled` / `gpu_linalg_enabled`。既定 OFF で、OFF のときは `BackendError::Unsupported` を返し `Var` 側がホスト f64 参照実装へフォールバックする）・入力検証・ホスト後処理（`linalg`）、`shaders/linalg.metal` 4 カーネルの f32 ホスト逐語モデル（`linalg_model`）、MSL ソース保持・パイプライン構築・起動（`linalg_kernel`。`cfg(target_os = "macos")` 限定）。facade の `set_metal_gpu_linalg_enabled` / `metal_gpu_linalg_enabled`（macOS 限定）の実体 |
| `paged_kv_model` / `relu_mask_model` | 0.11.0 → 0.14.0 で追加。デバイス常駐 KV の Metal 起動パラメータ計算・シェーダソース不変条件、`BackendOps::relu_backward_mask_device` の検証とカーネルのホストモデル。`objc2` 系 FFI に触れないため `cfg(target_os = "macos")` を付けず Linux でも単体テストが回る |

0.17.2 の `lib.rs` の `pub mod` は 75（0.14.0 は 60）。0.14.0 → 0.17.2 で増えたのは、デバイス常駐の学習チェーン（`fit_on` の Metal 実装）向けの次の 15 モジュールで、`*_model` は GPU に触れない純関数モデルのため Linux でも単体テストが回る。

| Module 群 | Description |
| --- | --- |
| `activation_chain` / `activation_device_model` / `activation_soft_model` | 常駐チェーンの活性化（Sigmoid・Tanh・GELU 誤差関数版）の起動 API と、検査・dispatch 計画、ホスト（Tape 参照）と bit 一致させる soft-f64 のホストモデル |
| `conv_forward_model` / `conv_backward_model` / `gemm_batch_model` | Conv2d の forward / backward が積む dispatch 列の純関数モデルと、バッチ軸を grid の z に載せた 1 dispatch の GEMM（`gemm_tiled_strided_batched`）のホストモデル |
| `embedding_device_model` / `embedding_backward_csr_model` / `layer_norm_device_model` / `max_pool_device_model` / `broadcast_elementwise_model` / `buffer_arg_model` | Embedding・LayerNorm・MaxPool2d の検査・dispatch 計画、Embedding backward の CSR 構築、二項要素演算の broadcast 起動計画、offset 付きバッファ結線の検査 |
| `mha` / `mha_backward` / `mha_device_model` | MultiheadAttention の forward・backward の起動 API（`MetalMha` / `MetalMhaBackward`）と dispatch 計画 |

GEMM は `gemm` モジュールの `SplitKFallbackReason` / `SplitKRoute` が加わっている。

主要な型:

| Name | Kind | Description |
| --- | --- | --- |
| `MetalContext` | struct | デバイス・コマンドキュー・バッファのライフサイクル管理 |
| GEMM 系（naive / tiled / simdgroup） | struct | f32/f16 対応の複数カーネル実装 |
| デバイスプロバイダ | trait 実装 | 実行時 GPU 選択 |
| メモリ操作 | — | `StorageModeShared`（UMA）を用いたバッファ管理 |
| 融合カーネル | — | RMSNorm・online softmax の融合実装 |

### 0.18.x の追加

0.18.3 の `lib.rs` の `pub mod` は 82（0.17.2 は 75）。

増えた `pub mod` は次の 7 件。

| Module 群 | Description |
| --- | --- |
| `conv_simdgroup_runtime` | conv の順伝播と dX を k-major im2col と simdgroup GEMM で流す経路の切り替え（既定 ON）と診断カウンタ |
| `exact_sum` | f32 項の binary64 逐次和を、途中の和が正確な間は整数で求める加算器（MSL のホスト側逐語モデル） |
| `replay_encode_runtime` / `replay_small_model` / `replay_fused_model` / `replay_residual_add_model` / `replay_nonfinite_model` | 学習 step の「記録と再生」（非公開・既定 OFF）の encode 補助と起動計画モデル |

`Var::conv1d_relu_masked_max` の順伝播（1 dispatch）と疎な逆伝播のカーネルは `conv_pool_fused*`（`pub(crate)`）にある。

## Notes

- 0.18.x で relu → マスク → 時間軸 max の 1 dispatch 融合、im2col・broadcast 二項演算の添字の 32bit 化、常駐チェーンの Embedding 逆伝播の行走査カーネルが入った（性能改善。conv の simdgroup 経路は `../guides/numerical-parity.md` の Migration を参照）
- 0.18.3 の facade（`compat`）の `metal_fit_caps` は `TransformerEncoderLayer` を受理する（`../guides/gpu-training.md`）
- Source: https://docs.rs/fandhe-ai-backend-metal/0.18.3/fandhe_ai_backend_metal/（0.18.3, 取得日 2026-12-22）
- 公式が非サポートと明言する内部 crate。アプリケーションからは `fandhe-ai` 公開 API を使う
- MSL 言語仕様 / MPSGraph / MLX などの Apple Silicon GPU コンピュートスタック自体は apple-silicon スキルが担当。本ページは fandhe-ai の Rust バックエンド実装（`objc2` 経由の呼び出し構造）のみを扱う
- `cfg(target_os = "macos")` を要求するのは `objc2` FFI バインディングを使うモジュールのみ。`pad` / `tile` は純粋関数のため macOS 以外の CI でもビルド・テスト可能

## Related

- [tensor-core](./tensor-core.md)
- [backend-cpu](./backend-cpu.md)
- [backend-cuda](./backend-cuda.md)
