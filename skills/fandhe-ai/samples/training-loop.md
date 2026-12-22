---
source: https://raw.githubusercontent.com/Fandhe-AI/fandhe-ai/v0.18.3/crates/facade/examples/training_loop.rs
---

# Training Loop

`compat::Sequential` と `fandhe_ai::optim::Sgd` で最小の学習ループを手書きし、loss が減少することを確認する。

```rust
use fandhe_ai::Tensor;
use fandhe_ai::compat::Sequential;
use fandhe_ai::optim::{Sgd, SgdConfig};

const BATCH: usize = 4;
const D_IN: usize = 8;
const D_HIDDEN: usize = 16;
const D_OUT: usize = 4;

const SEED_DATA: u64 = 0xC0FFEE;
const SEED_L1: u64 = 0x1111_1111;
const SEED_L2: u64 = 0x2222_2222;

const STEPS: usize = 100;
const LR: f32 = 0.05;

/// `x`（`[BATCH, D_IN]`）・`y`（`[BATCH, D_OUT]`）を `[0, 1)` の一様乱数で
/// 生成する（`manual_seed` で系列を固定してから `rand` を呼ぶ）。
fn gen_regression_data(
    seed: u64,
) -> Result<(Tensor<f32>, Tensor<f32>), Box<dyn std::error::Error>> {
    fandhe_ai::manual_seed(seed);
    let x = fandhe_ai::rand(&[BATCH, D_IN])?;
    let y = fandhe_ai::rand(&[BATCH, D_OUT])?;
    Ok((x, y))
}

fn main() -> Result<(), Box<dyn std::error::Error>> {
    let mut model = Sequential::new()
        .add_linear(D_IN, D_HIDDEN, SEED_L1)?
        .add_relu()
        .add_linear(D_HIDDEN, D_OUT, SEED_L2)?;

    let (x_data, y_data) = gen_regression_data(SEED_DATA)?;
    let mut optimizer = Sgd::new(SgdConfig::new(LR))?;

    let mut initial_loss = None;
    let mut final_loss = 0.0_f32;

    for step in 0..STEPS {
        // 1 ステップ分の Tape 上で forward → backward → optimizer.step までを
        // 行い、更新後テンソル列（所有 `Vec<Tensor<f32>>`）をブロック外へ
        // 持ち出す。ブロックを抜けると `bound`（`&model` を借用）と `tape` が
        // drop され、直後の `apply_parameters`（`&mut model`）と借用が競合しない。
        let updated: Vec<Tensor<f32>> = {
            let tape = fandhe_ai::tape();
            let bound = model.bind(&tape);
            let x = tape.var(&x_data);
            let y = tape.var(&y_data);

            let pred = bound.forward(&tape, &x)?;
            let loss = pred.mse_loss(&y)?;
            let loss_value = loss
                .to_tensor()
                .get(&[])
                .ok_or("loss はスカラー shape [] のはず")?;
            if step == 0 {
                initial_loss = Some(loss_value);
            }
            final_loss = loss_value;

            // PyTorch の `loss.backward()` に相当。
            let grads = tape.backward(&loss)?;
            let grad_refs = bound.trainable_grads(&grads)?;
            let param_refs = model.trainable_parameters();

            // PyTorch の `optimizer.step()` に相当（更新後パラメータを返す）。
            optimizer.step(&param_refs, &grad_refs)?
        };
        model.apply_parameters(updated)?;
    }

    let initial_loss = initial_loss.ok_or("STEPS > 0 のため初期 loss は必ず記録される")?;
    println!("initial loss: {initial_loss}");
    println!("final loss: {final_loss}");
    let loss_decreased = final_loss < initial_loss;
    println!("loss decreased: {loss_decreased}");

    // 学習退行（勾配計算・パラメータ更新の不具合で loss が非有限化
    // する、または減少しなくなる）を表示するだけで見逃さないよう、
    // 満たさない場合は Err を返して `cargo run` を失敗終了させる。
    if !final_loss.is_finite() {
        return Err(format!("final loss が有限値ではない: {final_loss}").into());
    }
    if !loss_decreased {
        return Err(format!(
            "loss が減少しなかった（退行の可能性）: initial={initial_loss}, final={final_loss}"
        )
        .into());
    }

    Ok(())
}
```

実行: `cargo run -p fandhe-ai --example training_loop`

**Tape の再利用（reset）**: 上記の例はステップごとに `fandhe_ai::tape()` を新規生成・破棄する運用。ステップ内で `Tape` を再利用したい場合（reuse GEMM・tape 構築コストが問題になる学習ループ）は、`Tape::reset`（イシュー #1048）でノード列を葉プレフィックス（最初の演算より前に登録した葉）まで切り詰め、同一 `Tape` を使い回せる（`site/examples/training-loop.md` の節、verbatim。v0.14.0 でも差分なし）。

```rust
let mut tape = fandhe_ai::tape();
let x = tape.var(&x_data); // 演算前に登録した葉は reset を跨いで保持される
let w = tape.var(&w_data);

for _ in 0..STEPS {
    // `tape.leaf(index)` で保持済みの葉 `Var` を再取得する（コピーなし）。
    let x = tape.leaf(0).unwrap();
    let w = tape.leaf(1).unwrap();
    let y = x.matmul(&w)?.relu();
    let loss = y.mse_loss(&target)?;
    let grads = tape.backward(&loss)?;
    // ... grads を使ってパラメータを更新 ...
    tape.reset(); // 演算ノードを切り詰め、次ステップ用に再利用する
}
```

`reset` は `&mut self` を要求するため、reset 前に取得した `Var` を reset 後のスコープへ持ち越すことはコンパイル時に弾かれる（借用検査による静的な安全性）。`reset` 前に得た `Gradients` を reset 後の `Var` に対して読もうとした場合は、`Gradients::get` が `Err(AutodiffError::TapeMismatch)` を返す（世代番号による実行時 fail-closed 検査）。

## Notes

- 0.14.0 の例は `bench_harness::rng::Xorshift64Star`（未公開 crate の内部 RNG）を import し、`param - lr * grad` を自前計算する手動 SGD だった。0.17.2 の例は公開面だけで完結する: データ生成は `fandhe_ai::manual_seed` + `fandhe_ai::rand`、パラメータ更新は `fandhe_ai::optim::Sgd`（`Sgd::new(SgdConfig::new(LR))` と `optimizer.step(&param_refs, &grad_refs)`）で、`fandhe-ai` だけに依存するプロジェクトへそのまま写して動く
- Migration (v0.14 → v0.17): 上の理由でコードを差し替えた。出力例は 0.17.2 のサイト原稿で `initial loss: 0.15434094` / `final loss: 0.06244343` / `loss decreased: true`（決定的シードだが下 1〜2 桁は CPU・コンパイラ・並列実行順序に依存しうる。`loss decreased: true` は環境非依存）
- Source inconsistency: 0.17.2 のサイト原稿（`site/examples/training-loop.md`）のコードブロックは 1 行だけ example と異なり（`// 満たさない場合は Err を返して `cargo run` を失敗終了させる` の次に `// （イシュー #875 レビュー指摘）。` が続く）、example ファイルにはその行がない。本ページは example ファイル（tarball の `examples/training_loop.rs`）に合わせた
- `Sequential::bind` が返す `SequentialVars` は `&model` / `&tape` を借用するため、`apply_parameters`（`&mut model`）を呼ぶ前に必ずスコープを抜けて借用を解放する
- 重み初期化は `add_linear` の `seed` 引数、データ生成は `manual_seed` で固定し再現可能にする
- Source: https://raw.githubusercontent.com/Fandhe-AI/fandhe-ai/v0.18.3/crates/facade/examples/training_loop.rs（v0.18.3。取得日 2026-12-10 は v0.17.2 時点）
