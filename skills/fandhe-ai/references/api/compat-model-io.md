---
source: https://docs.rs/fandhe-ai/0.18.3/fandhe_ai/compat/fn.save_model.html
---

# compat: save_model / load_model

`compat::Sequential`（および Functional モデル）を層構成ごとディレクトリへ保存・復元する入口 4 本と `ModelIoError`。`dir/manifest.json`（層構成・キー・shape・参照する safetensors 名を持つ手書き JSON）と `dir/model.<gen>.safetensors`（F32 の重み）の 2 ファイル構成。

## Signature / Usage

```rust
use fandhe_ai::compat::{load_model, save_model};

save_model(&model, "ckpt/run1")?;            // ckpt/run1/manifest.json + model.<gen>.safetensors
let restored = load_model("ckpt/run1")?;     // 重みは bit のまま復元
```

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| `save_model(model: &Sequential, dir: impl AsRef<Path>) -> Result<(), ModelIoError>` | 関数 | `Sequential` を `dir` へ保存。検証（未対応の層・層モードの不一致・上限超過等）は `dir` を作る前にすべて終えるため、`UnsupportedModel` / `TooLarge` で失敗しても `dir` には何も残らない。保存前に manifest を描画し、load と同じ厳格パーサで読み戻して確認する |
| `model_save_supported() -> bool` | 関数 | `save_model` / `save_functional_model` がこの環境で動作するかを返す（対応環境は unix。`#[must_use]`。0.17.2 で追加）。`false` のときこれらは常に `ModelIoError::Io`（`ErrorKind::Unsupported`）を返し `dir` には触れない。`true` は実装があることだけを意味し保存の成功は保証しない。値はコンパイル時に決まり実行中に変わらない |
| `model_load_supported() -> bool` | 関数 | `load_model` / `load_functional_model` がこの環境で動作するかを返す（対応環境は Linux の x86_64 / aarch64 と macOS。`#[must_use]`。0.17.2 で追加）。`false` のときこれらは常に `ModelIoError::Io`（`ErrorKind::Unsupported`）を返し何も読まない。往復ができるかは `model_save_supported() && model_load_supported()` で判定する。`ModelRegistry` の保存・読み込みは対象外（条件が別） |
| `load_model(dir: impl AsRef<Path>) -> Result<Sequential, ModelIoError>` | 関数 | `save_model` が書いたディレクトリから復元。重みと BatchNorm の running stats は safetensors の値を bit のまま設定し、`training` フラグも復元する。途中で失敗しても部分的に構築したモデルは返さない |
| `save_functional_model(model: &FunctionalModel, dir: impl AsRef<Path>) -> Result<(), ModelIoError>` | 関数 | Functional モデル（多入力・多出力グラフ）を同じ 2 ファイル構成で保存。manifest の `format` は `fandhe-ai.compat.functional`（`format_version = 1`）で、`Sequential` 形式とは相互排他（互いに相手の形式を `Manifest` で拒否する） |
| `load_functional_model(dir: impl AsRef<Path>) -> Result<FunctionalModel, ModelIoError>` | 関数 | Functional モデルを復元。`training` と compile 状態も復元。グラフの構造検証は safetensors を開く前に完了する |
| `ModelIoError` | `#[non_exhaustive] enum` | 下表の variant |

`ModelIoError` の variant（`Debug` / `Display` / `std::error::Error` を実装。`source()` は `Io` / `Autodiff` のみ）:

| Name | Type | Description |
| --- | --- | --- |
| `Io(std::io::Error)` | variant | ファイル I/O の失敗、no-follow 手順の拒否（シンボリックリンク・非通常ファイルは `ErrorKind::InvalidInput`）、非対応プラットフォーム（`ErrorKind::Unsupported`） |
| `Manifest { message: String }` | variant | manifest の構文・スキーマ違反（未知キー・重複キー・不正な `safetensors_file` 等） |
| `Safetensors(String)` | variant | safetensors のエンコード・デコード失敗 |
| `UnsupportedModel { reason: String }` | variant | 本バージョンで保存・復元できないモデル（`add_module` の利用者定義層・層モードの不一致・状態を記録できない `compile` 構成〈AMP を伴う `Lbfgs` 等〉・内部の整合性違反） |
| `Mismatch { message: String }` | variant | manifest と safetensors の内容の不一致（バイト数・キー集合・shape） |
| `Autodiff(AutodiffError)` | variant | 層の構築・`load_state_dict` の失敗 |
| `TooLarge { what: &'static str, limit: u64 }` | variant | 固定上限の超過 |

## Notes

- 対応範囲: 層が `add_*` 85 種（0.14.0 は 82 種。0.17.2 で `add_permute` / `add_transpose` / `add_mean` が kind `permute` / `transpose` / `mean` として加わった。`add_linear`・活性化・`add_softmax` 系・`add_flatten`・`add_dropout`・conv・正規化・embedding・MHA・TE・pooling 等）だけのモデル。0.14.0 は、0.11.0 では `UnsupportedModel` だった `selu` / `softsign` / `hardsigmoid` / `log_sigmoid` / `tanhshrink` / `celu` / `softmin` / `threshold` / `rrelu` / `conv_transpose1d` / `unflatten` に加え、3D 系（`conv_transpose3d` / `max_pool3d` / `avg_pool3d` / `adaptive_avg_pool3d` / `adaptive_max_pool3d` / `batch_norm3d`）・`lp_pool1d`〜`3d`・`fractional_max_pool2d` / `3d`・`unfold` / `fold` / `local_response_norm`・`hardshrink` / `softshrink`・`upsample_scale_factor`・`channel_shuffle` などの kind を持つ。`kind` は文字列 allowlist で、`add_*` の引数（`seed` を除く）を記録し、load が同じ `add_*` を呼んで再構築する
- `compile` / `compile_with_amp` 済みのモデルは、loss 種別・optimizer 種別と現在の config・optimizer 内部状態（safetensors の `optimizer.` 接頭辞）・AMP の GradScaler 状態を manifest の `compiled` 節へ記録し、bit 一致で復元する（対象は `Sgd` / `AdamW` / `Adam` / `RmsProp` / `Adagrad` / `Lamb` / `Adadelta` / `Adamax` / `NAdam` / `RAdam`、および AMP を伴わない `Lbfgs`）。param groups（`compile_with_param_groups` 系。groups が空でない compile 状態）は manifest の `compiled.param_groups`（任意キー。groups が空ならキーなし・`format_version` 据え置き）で往復する。`Callback::LrSchedule` で lr が compile 時から変わった後の保存は `UnsupportedModel`（groups は絶対値で保存され、読込後に倍率が 1 へ戻って学習率が黙って変わるため）。groups 付きファイルは 0.13.0 以前のリーダーでは読めない（fail-closed。rustdoc が参照する `docs/migration/0.14.0.md`）。読み込み時の拒否: 形式違反・負値・非有限・重複・`offsets` の不整合は `Manifest`、スロットが訓練対象パラメータ数以上なら `Mismatch`、`Lbfgs` との組み合わせは `UnsupportedModel`、`format_version` 1 に groups があれば `Manifest`
- `parametrize_weight_norm` / `parametrize_spectral_norm` で再パラメータ化した `Linear`・Conv 6 種は、14 kind（`{linear,conv1d,conv2d,conv3d,conv_transpose1d,conv_transpose2d,conv_transpose3d}_{weight_norm,spectral_norm}`）で保存・復元する。`params` は基底層の固定キーに weight_norm は `dim`、spectral_norm は `spectral`（`"<n>:<eps>"`。`n` は 1〜4096）を足した集合で、load は基底を `add_*` で組み直して同じ `parametrize_*` を再適用する。spectral_norm の `u` / `v` は buffer（`{i}.parametrizations.weight.0._u` / `._v`）として保存し、再正規化せず bit のまま復元する。旧形式（`format_version` 1）の manifest に再パラメータ化層が含まれていれば拒否する
- `save_functional_model` / `load_functional_model` は `FunctionalBuilder` の `max_pool{1,2,3}d_with_indices` / `max_unpool{1,2,3}d` ノード（manifest の op 6 種）を往復する。unpool の `inputs` は `[特徴量, 索引元 pool]` の 2 件で、索引元は同次元の pool ノードでなければならない（safetensors を開く前に検証）。`format_version` は 1 のまま（旧リーダーは未知 op を `UnsupportedModel` で fail-closed に拒否する）
- Source: https://docs.rs/fandhe-ai/0.18.3/fandhe_ai/compat/fn.load_model.html（0.18.3。取得日 2026-12-10 は 0.17.2 時点）
- 保存を拒否する（`UnsupportedModel` / `TooLarge`）もの: `add_module` の利用者定義層、dropout・BatchNorm の層モードがモデル全体と食い違うモデル、f32 引数が非有限の層、manifest が固定上限（配列長・サイズ等）を超えるモデル（パラメータ数の多いモデルは `optimizer_state_keys` も配列長上限に数えられる）
- BatchNorm1d / 2d の running stats は `{i}.running_mean` / `{i}.running_var` として保存（manifest の `buffer_keys`）。`num_batches_tracked` は保存も復元もしない（load 後は 0 から再開。forward の数値には影響しない）。現行の `format_version` は 2。旧形式（`format_version` 1）に限り `buffer_keys` の欠落を初期 running stats で補って読み込む。現行版で期待 buffer が欠落した manifest は `Mismatch`
- 書き込みの契約（世代コミット）: `model.<gen>.safetensors`（`<gen>` は 32 桁 16 進）は `create_new` で最終名へ直接書き、`manifest.json` は `create_new` の一時ファイルへ書いて `rename` する。この `rename` が唯一のコミット点で、途中で失敗しても既存の manifest は無傷
- 既存ファイルは読まず削除もしない。再保存すると旧世代の `model.*.safetensors` が孤立ファイルとして残る。manifest の `safetensors_file` が指していないものは、その `dir` に対する save / load が実行中でないことを確認した上で手動で削除してよい。異常終了で残った `.manifest.json.tmp-*` も削除してよい
- 並行する save / load は非サポート。耐久性（fsync）は保証しない（`Ok` 後でも電源断・OS クラッシュで内容が失われうる。保証するのはコミット順序のみ）
- 非信頼入力: `dir` の中身は非信頼として読む。`manifest.json` / `model.<gen>.safetensors` とも no-follow 手順（シンボリックリンク・非通常ファイル・`(dev, ino)` 差し替えの拒否）で開き、実ファイル長を固定上限（manifest 1 MiB、モデルファイル 1 GiB）と比べてから読む。manifest の記載値は一致確認にだけ使い、確保量の根拠にしない。JSON は serde を使わない手書きの厳格パーサ（未知キー・重複キー・過深ネスト・エスケープ・先頭ゼロ等を拒否）。層数上限は 4096
- プラットフォーム: Windows（非 unix）では `save_model` / `load_model` とも `ErrorKind::Unsupported` で fail-closed（`save_model` は `dir` への副作用より前に判定）。`load_model` の対応範囲は Linux x86_64 / aarch64 と macOS で unix 全体より狭く、それ以外の unix では `save_model` が成功しても `load_model` は拒否される
- `ModelCheckpoint::to_file` による safetensors 保存（重みのみ）とは別物で、本機能は層構成と compile 状態も保存する

## Related

- [compat-sequential](./compat-sequential.md)
- [compat-functional](./compat-functional.md)
- [compat-callbacks](./compat-callbacks.md)
- [compat-training](./compat-training.md)
