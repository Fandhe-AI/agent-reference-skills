---
source: https://fandhe-ai.github.io/fandhe-ai/guides/gpu-training/
---

# GPU での学習

`compat::Sequential` を GPU 上で学習する入口が `fit_on`／`fit_on_with_callbacks` です。
既存の `fit` 系は CPU 固定で、本入口はデバイス上に常駐させたバッファで学習し、
終了時にホスト側のモデルへ重みを書き戻します。

## Signature / Usage

### 使い方

`compile` までは既存の `fit` と同じで、`fit` の代わりに `fit_on` へデバイスを渡します。

```rust
use fandhe_ai::compat::{FitConfig, Loss, Optimizer, Sequential};
use fandhe_ai::optim::AdamConfig;
use fandhe_ai::{Device, Tensor};

let mut model = Sequential::new()
    .add_linear(2, 8, 1)?
    .add_relu()
    .add_linear(8, 1, 2)?;
model.compile(
    Optimizer::Adam(AdamConfig { lr: 1e-2, ..AdamConfig::default() }),
    Loss::Mse,
)?;
let x = Tensor::new((0..32).map(|i| i as f32 / 32.0).collect::<Vec<_>>(), &[16, 2])?;
let y = Tensor::new(vec![0.5f32; 16], &[16, 1])?;

// GPU なら Device::Cuda(0) や Device::Metal を渡す。
let device = Device::Cpu;
let history = model.fit_on(device, &x, &y, FitConfig::new(3, 4))?;
```

- `Device::Cuda(ordinal)`／`Device::Metal` を渡すと GPU で学習します。`Device::Cpu` も受け付けますが、
  CPU の `fit` へは委譲せず、同じ常駐経路で学習します。
- validation・callbacks・metrics を使う場合は
  `fit_on_with_callbacks(device, &x, &y, config, validation, &mut callbacks, &metrics)` を使います。
  引数は `fit_with_callbacks` に `device` を足した形です。
- デバイスが使えないときに CPU へ切り替える処理は、呼び出し側で `Err` を見て書きます
  （[バックエンド構成](./backends.md)の fail-fast 設計と同じです）。

### 学習後の推論（GPU）

`predict`・`evaluate` はホストの CPU で動きます。`fit_on` で GPU 学習したモデルを GPU で推論する公開の経路は、
`Linear` と活性化だけで組んだ MLP に限り、次の 3 手順です。

```rust
use fandhe_ai::compat::{FitConfig, Loss, Optimizer, Sequential};
use fandhe_ai::{Device, SgdConfig, Tensor};

let mut model = Sequential::new()
    .add_linear(8, 16, 1)?
    .add_relu()
    .add_linear(16, 3, 2)?;
model.compile(Optimizer::Sgd(SgdConfig::new(1e-2)), Loss::Mse)?;
let x = Tensor::new((0..256).map(|i| i as f32 / 256.0).collect::<Vec<_>>(), &[32, 8])?;
let y = Tensor::new(vec![0.5f32; 96], &[32, 3])?;

// GPU なら Device::Cuda(0) を渡す。
let device = Device::Cpu;
model.fit_on(device, &x, &y, FitConfig::new(3, 8))?;

// fit_on は終了時にホスト側のモデルへ重みを書き戻すので、その重みを GPU の store へ載せる。
let tape = fandhe_ai::tape_for(device)?;
let store = model.init_device_param_store(&tape)?;
let out = model.predict_resident(&store, &x)?; // 2 回目以降は常駐した重みを再利用する
```

- 出力は CPU の `predict` と REQ-2 の統一複合判定（[数値一致契約](./numerical-parity.md)）で一致します
  （`crates/facade/tests/fit_on_predict_resident_cuda_4637.rs`。CUDA 実機の検証は `#[ignore]` で、
  実行機材と結果は PR に記録します）。
  2026-12-01 のハンズオン再検証（GB10・CUDA、main `ab0d6d285`）では、ガイドの 3 手順
  （`tape_for` → `init_device_param_store` → `predict_resident`）の出力が CPU の `predict` と bit 一致しました
  （不一致 0/100000。GPU 上で動いていることは使用率で確認）。
- `init_device_param_store` は重みのコピー（H2D）を伴います。重みを更新（再学習など）したら store を作り直してください。
- 入力の H2D も窓の外へ出したい場合は、`Tape::upload_resident` で常駐化した入力を `predict_resident_input` に渡せます（上級者向け）。
- `evaluate` の GPU 版はありません。損失が要るときは、出力の `Tensor` から呼び出し側で計算します。
- 未対応の構成で暗黙の CPU フォールバックはしません。デバイスが使えないときの切替は、`fit_on` と同じく呼び出し側で `Err` を見て書きます。

#### CNN など、公開の GPU 推論経路がない構成

`Conv2d`・`MaxPool2d`・`LayerNorm`・`Embedding`・`MultiheadAttention`・`TransformerEncoder`・`PReLU`・
再パラメータ化した `Linear` を含むモデルは `init_device_param_store` が `Unsupported` を返します。
`fit_on` では GPU で学習できても、**`predict`・`evaluate` はホストの CPU で動きます**。
目安として、CNN の 10000 件の `predict` は、2026-11-30 のハンズオン検証で約 4.4 秒、
2026-12-01 のハンズオン再検証（GB10、main `ab0d6d285`）で約 3.8〜4.6 秒でした。
これは同じ CNN の CUDA 学習（12000 件・3 epoch）の 6.5 秒（2026-11-30 の値。再測していません）に近い長さです。
GPU 推論の入口を足すには新しい公開 API が要るため、別途の所有者判断になります（#4637）。

## Options / Props

### 対応範囲

| 項目 | 対応するもの |
|---|---|
| 層 | `Linear`（再パラメータ化なし）と、その直後の活性化 `ReLU`・`Sigmoid`・`Tanh`・`GELU`（誤差関数版）。p = 0 の `Dropout`・`Dropout2d`・`AlphaDropout` は恒等写像として通る。**CPU・CUDA・Metal**で、`Conv2d`・`MaxPool2d`・`Flatten`（CNN）の列にも対応する（下の「CNN の対応範囲」。CUDA・Metal は SGD だけ） |
| 損失 | `Loss::Mse`・`Loss::CrossEntropy` |
| optimizer | `Sgd`（`momentum = 0` に限る）・`Adam`・`AdamW` |
| callback | `LrSchedule`・`EarlyStopping`（`restore_best_weights = true` を含む）・`ModelCheckpoint`・`CsvLogger`・`JsonLogger`・`Lambda` |
| validation | 明示の validation・`metrics`・`FitConfig::validation_split` |

`shuffle`・`drop_last` は既存の `fit` と同じ扱いです。

#### デバイス別の差

| デバイス | 対応する活性化 |
|---|---|
| CPU・CUDA | `ReLU`・`Sigmoid`・`Tanh`・`GELU` のすべて |
| Metal | `ReLU`・`Sigmoid`・`GELU`。`Tanh` は `Unsupported` |
| ROCm（`Device::Rocm`） | 未対応（`Unsupported`） |

#### CNN の対応範囲（CPU・CUDA・Metal）

`Device::Cpu`・`Device::Cuda`・`Device::Metal` では、`Conv2d`・`MaxPool2d`・`Flatten`・`Linear` の列を `fit_on` で学習できます。
ROCm は `Unsupported` です。

- 先頭は `Conv2d`。`Conv2d`・`Linear` の直後の活性化は `ReLU` だけです
- `MaxPool2d` は `Conv2d` の並びの中にだけ置けます
- `Flatten` は `start_dim = 1`・`end_dim = 3` を 1 回だけ、`Conv2d`・`MaxPool2d` の並びの直後に置き、直後に `Linear` が要ります
- optimizer は `Sgd`（`momentum = 0`）に対応します。`Adam`・`AdamW` は CPU だけで、CUDA・Metal では `Unsupported` です
- この CNN の列（`Conv2d`・`MaxPool2d`）に `LayerNorm`・`Embedding`・`MultiheadAttention` を混ぜることは未対応です（これらの混在は次の段階 3 の列で扱います）

### 段階 3: `LayerNorm`・`Embedding`・`MultiheadAttention`（CPU・CUDA・Metal）

`Mean` を除き、Metal も CPU と同じ構成を SGD（`momentum = 0`）で学習できます（Metal の `LayerNorm` の `hidden` は 2^24 まで）。CUDA は `add_transformer_encoder`・`Mean` を除きます。

| 構成 | 対応 |
|---|---|
| `Embedding`（先頭だけ。x は ids の整数値の f32 で rank 1 `[B]` か rank 2 `[B, L]`）→ `Linear`・`LayerNorm` の列 | 対応（SGD・`Mse`。出力が rank 2 なら `CrossEntropy` も） |
| 先頭が `LayerNorm`（x は rank 2 か rank 3）→ `Linear`・`LayerNorm` の列 | 対応（同上） |
| `MultiheadAttention`（`batch_first = true`）だけの列（x・y は rank 3） | 対応（SGD・`Mse` のみ） |
| `MultiheadAttention` と `Linear`・`LayerNorm`・`Embedding`・`Flatten` の混在（例: `Embedding → MultiheadAttention → Flatten → Linear`） | 対応（SGD・`Mse`。`Flatten` は `(1, 2)` を 1 回だけ置け、`Flatten` を含むモデルは検証データなし。この列の `Linear` の活性化は `ReLU` だけ） |
| `add_transformer_encoder`（層型 `TransformerEncoderLayer`。`Mean` を含まない構成。例: `TransformerEncoder → Flatten → Linear`） | 対応（CPU・Metal。SGD の `momentum = 0`・`Mse`・検証データなし。`Flatten` の後ろには置けない。CUDA は `Unsupported`） |
| `Mean`（系列平均。`add_mean(1, false)` だけ）を含むモデル（例: `Embedding → TransformerEncoder → Mean → Linear`） | 対応（CPU だけ。`MultiheadAttention`・`add_transformer_encoder` の後ろに 1 回だけ置け、`Flatten` とは同じモデルに置けません。SGD の `momentum = 0`・`Mse`・検証データなし。`dim = 1` 以外・`keepdim = true`・`MultiheadAttention` を含まないモデルの `Mean` は未対応） |
| 系列出力（rank 3）や `MultiheadAttention` 列と `CrossEntropy` の組合せ（`Mean` を含むハンズオンの分類器の形も同じで、`CrossEntropy` での学習は未対応） | 未対応 |
| `Adam`・`AdamW` | `MultiheadAttention` を含むモデルは未対応。それ以外は CPU だけ（CUDA・Metal では未対応。SGD の `momentum = 0` だけ） |

`Linear` の直後には活性化を 1 つ置けますが、`LayerNorm`・`Embedding`・`MultiheadAttention` の直後には置けません。
ホストの `fit` が受け付けない shape（例: 系列の `Embedding` の直後の `Linear`）は、`fit` と同じエラーになります。

### 未対応（`Unsupported` になるもの）

次の構成は学習を始める前の静的な事前検査で拒否され、
`AutodiffError::Backend(BackendError::Unsupported(String))` が返ります。

- 層: 上の表にない層すべて。`Conv2d`・`MaxPool2d`・`Flatten`（段階 2）と
  `LayerNorm`・`Embedding`・`MultiheadAttention`（段階 3）は **CPU・CUDA・Metal だけ**、上の構成に限って対応しています。
  ROCm では `Unsupported` です。Metal の `Tanh` は引き続き `Unsupported` です
  `add_transformer_encoder` は CPU・Metal、`Mean` は CPU だけ、上の段階 3 の表の構成に限って対応します（`Mean` は上の表のとおり `MultiheadAttention`・`add_transformer_encoder` の後ろだけ対応）。`gelu_tanh` は対象外です
- モデルの形: 空モデル、先頭の活性化、連続する活性化、活性化のない中間 `Linear`（`Linear → Linear`）、
  最終出力幅 0 の `Linear`、再パラメータ化した `Linear`、パラメータなしの `add_module`、
  p > 0 の Dropout 系
- 損失: `Mse`・`CrossEntropy` 以外
- optimizer: `Sgd`（`momentum = 0`）・`Adam`・`AdamW` 以外（L-BFGS を含む）、`momentum != 0` の `Sgd`
- 学習設定: AMP（`compile_with_amp`）、param groups、`accumulate_steps > 1`
- callback: `Callback::Ema`・`Callback::Swa`
- 検証: 検証の評価経路を組めない構成、分類 metrics と検証データがあるときのクラス数 C が 2^24 を超える構成
- データ依存: `CrossEntropy` の有効なクラス添字が 2^24 を超える場合（既存のクラス範囲検証の後に判定します）

静的に分かる未対応（層・モデルの形・損失・optimizer・学習データと検証データの形・学習設定・callback・
検証の評価経路と分類 metrics の組合せ）は、最初の 1 件で止まらず
**まとめて 1 つの `Unsupported`** に列挙されます。メッセージの先頭は件数とこのガイドの
「対応範囲」節への案内で、続く行に番号つきで 1 行 1 件を並べます（20 件を超える分は「ほか N 件」、
同じ理由は 1 行にまとめます）。行の書き出しは原因で変わります。

- 特定の層が原因の行は `層 i（種類）` で始まります（`i` は `add_*` で足した順に 0 から数えた添字）
- 学習データ・検証データの形が原因の行は、データ名で始まります（関係する層の添字は文中に括弧で付きます）
- 損失・optimizer・学習設定・callback・検証が原因の行と、モデル全体が原因の行（空モデル・
  再パラメータ化した層・層の種類の組合せ）は、層の添字を付けず、その項目名で始まります。
  損失や optimizer の行では、原因になった層の種類が文中に書かれます
- optimizer の理由は、原因の層がいくつあっても 1 行にまとまります
  （`Adam`・`AdamW` では、使えない層の種類をその 1 行に並べます）

一度に直してから実行してください。ただし層の並びの規則（活性化の位置など）は、未対応の層が
あるあいだは評価できないため、メッセージにその旨が付いたときは、直したあとに追加で出ることがあります。

暗黙の CPU フォールバックや、演算単位のホストフォールバックはしません。
未対応なら `Err` を返します。

### エラーの種類と優先順位

| 順 | 条件 | 返るもの |
|---|---|---|
| 1 | 未 compile、`epochs == 0`、不正な `validation_split` など、既存の `fit_with_callbacks` と同じ検査 | 既存と同じ型・variant |
| 2 | `batch_first = false` の `MultiheadAttention` | `InvalidArgument`（既存の検査が先に返す） |
| 3 | デバイスの解決失敗（不在・範囲外の ordinal） | `AutodiffError::Backend(e)`（`e` は `tape_for` と同じ値） |
| 3 | デバイス能力（`MemoryOps`）の不足・初期化失敗 | 未実装のデバイスは `AutodiffError::Backend(BackendError::Unsupported(_))`。実装済みなのに `memory_ops()` が取れない（初期化失敗）場合は `AutodiffError::Backend(BackendError::DeviceUnavailable(_))` |
| 4 | 上の「未対応」の構成（静的に分かる分をまとめて 1 つに列挙。1〜3 の検査は単独で返ります） | `AutodiffError::Backend(BackendError::Unsupported(_))` |
| 5 | `batch_size == 0`、x と y の行数不一致 | 既存と同じ `InvalidArgument` |
| 6 | 上記の検査を通過したあとの実行時エラー | それぞれのエラー（`AutodiffError::Backend` などに包まれます） |

正の `validation_split` を指定した場合は、行数不一致が 4 より前に `InvalidArgument` で返ります。

## Notes

- Migration (v0.17 → v0.18): 0.18.3 から Metal の `fit_on` が `add_transformer_encoder`（`TransformerEncoderLayer`）を受け付けるようになった（対象は `Mse`・SGD の範囲だけ。`Mean`・`CrossEntropy`・Adam 系・検証データ付き・`Flatten` の後ろは拒否のまま。CUDA・ROCm は拒否のまま）。シグネチャの変更はない（`docs/migration/0.18.3.md`）
- Source: https://raw.githubusercontent.com/Fandhe-AI/fandhe-ai/v0.18.3/docs/migration/0.18.3.md（v0.18.3, 取得日 2026-12-22）
- `fit_on` 系は crates.io では 0.16.0 から提供しています（2026-12-01 公開）。 `fandhe-ai = "0.15.0"` 以前には含まれません。インストール手順は [Getting Started](../getting-started/installation.md) を参照してください。
- `fit_on` 系の導入版 0.16.0 はサイト原稿の記述で、`fandhe-ai` 0.17.2 の tarball には 0.14.0 に無い `fit_on` / `fit_on_with_callbacks` / `Verbosity` が存在する
- Source inconsistency: 本文の「引数は `fit_with_callbacks` に `device` を足した形です」は原文のまま。`metrics` 引数を取る `fit_on_with_callbacks` は `fit_with_metrics` に `device` を足した形（`../api/compat-sequential.md` の表と `fandhe-ai` 0.17.2 の `src/compat/` で確認）
- `fit_on` 系は暗黙の CPU フォールバックをしない。デバイスが使えないときの切替は呼び出し側で `Err` を見て書く（`backends.md` の fail-fast と同じ）
- ROCm（`Device::Rocm`）は `fit_on` 未対応（`Unsupported`）。ROCm の `Device` 切替自体は `backends.md`、バックエンド実装は `../internals/backend-rocm.md`
- GPU のカーネル・プログラミングモデル自体は `nvidia-cuda`・`apple-silicon`・`amd-rocm` スキルの担当。本ページは `compat::Sequential` の学習入口と対応範囲だけを扱う

### `Err` のときの状態

- モデルの重み・optimizer の状態・学習率は呼び出し前のまま残ります。ベスト重みも適用しません。
- callback の副作用（ログ・最良値）は巻き戻しません。
- `ModelCheckpoint` が書いたファイルは残り、戻されたホストモデルより新しい重みを含みます。
  分けたい場合は、呼び出しごとに新しい `ModelCheckpoint` と保存先を用意してください。

### 数値の扱い

`fit_on(Device::Cpu, ..)` と CPU の `fit` の bit 一致は契約にしません。
CPU 版との比較は REQ-2 の統一複合判定（[数値一致契約](./numerical-parity.md)）で行います。
`argmax` 系の metrics や `EarlyStopping` の停止 epoch のような離散結果は、一致を保証しません。

### 参考

- 設計判断: [`docs/compat-gpu-fit-entry-decision.md`](https://github.com/Fandhe-AI/fandhe-ai/blob/v0.18.3/docs/compat-gpu-fit-entry-decision.md)
- [compat API](../api/compat-sequential.md)（`init_device_param_store`・`predict_resident`）
- CPU の `fit` の例: [fit による MNIST 学習](../../samples/mnist-fit.md)
- [バックエンド構成](./backends.md)

- Source: https://fandhe-ai.github.io/fandhe-ai/guides/gpu-training/ と https://raw.githubusercontent.com/Fandhe-AI/fandhe-ai/v0.18.3/site/guides/gpu-training.md（v0.18.3, 取得日 2026-12-22）。`fit_on` / `fit_on_with_callbacks` / `init_device_param_store` / `predict_resident` のシグネチャは `fandhe-ai` 0.17.2 の `src/compat/` で確認

## Related

- [backends](./backends.md)
- [numerical-parity](./numerical-parity.md)
- [compat-training](../api/compat-training.md)
- [compat-sequential](../api/compat-sequential.md)
- [device-param-store](../api/device-param-store.md)
