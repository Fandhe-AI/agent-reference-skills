# guides

| Name | Description | Path |
| --- | --- | --- |
| バックエンド構成 | cfg ベースの CPU / CUDA / Metal / ROCm 切替、fail-fast 設計、API 入口 `tape()` / `tape_for(Device)` | [backends.md](./backends.md) |
| 数値一致契約 | バックエンド間の相対誤差/絶対誤差の複合判定、FMA 契約の統一、許容誤差の運用方針 | [numerical-parity.md](./numerical-parity.md) |
| 性能の考え方 | REQ-8 段階的下限、カーネル境界検査、計測規約（5 回計測の中央値 / criterion） | [performance.md](./performance.md) |
| ONNX・safetensors 相互運用 | 相互運用層の設計と現在のサポート境界（safetensors F32 / dtype 混在・`*_from_path`、ONNX 学習・export 9 層、prost 手書き derive） | [interop.md](./interop.md) |
| GPU での学習 | `Sequential::fit_on` / `fit_on_with_callbacks` による GPU 学習、対応範囲・未対応構成・エラー優先順位 | [gpu-training.md](./gpu-training.md) |
| 長さの違う系列の conv1d と最大値プーリング | `Var::conv1d_relu_masked_max` の書き方・mask の向き・エラー・速さ（0.18.0 以降） | [masked-max-pool.md](./masked-max-pool.md) |
| MLX から移るときの違い | conv1d の軸順、AdamW の補正（`with_bias_correction`）、`weight_decay` の既定値 | [from-mlx.md](./from-mlx.md) |
