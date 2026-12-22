---
source: https://raw.githubusercontent.com/Fandhe-AI/fandhe-ai/v0.18.3/crates/facade/examples/text_cnn_masked_max.rs
---

# Text CNN Masked Max

融合 Op `Var::conv1d_relu_masked_max` で C3 型のテキスト CNN（3 枝の conv1d → relu → 詰め物を除く時間方向 max → concat → dropout → linear → 交差エントロピー）を手組みし、`AdamW` で学習する。データは決定的な合成で、外部ファイルは要らない。

## Signature / Usage

```rust
use fandhe_ai::nn::loss::Reduction;
use fandhe_ai::optim::{AdamW, AdamWConfig};
use fandhe_ai::{Device, Tape, Tensor, Var};

type Err = Box<dyn std::error::Error>;

const BATCH: usize = 16;
const SEQ_LEN: usize = 24;
const VOCAB: usize = 32;
const EMB: usize = 8;
/// 出力チャネル数。Metal の専用カーネルは `O` と `C * k` が 8 の倍数のときに使われる。
const CH: usize = 8;
const KERNELS: [usize; 3] = [3, 5, 7];
const CLASSES: usize = 3;
const DROPOUT: f32 = 0.2;
const LR: f32 = 0.02;
const STEPS: usize = 60;

/// 決定的な xorshift64*。暗号用途ではない。
struct Rng(u64);
impl Rng {
    fn next(&mut self) -> u64 {
        self.0 ^= self.0 >> 12;
        self.0 ^= self.0 << 25;
        self.0 ^= self.0 >> 27;
        self.0.wrapping_mul(0x2545_F491_4F6C_DD1D)
    }
    fn unit(&mut self) -> f32 {
        (self.next() >> 40) as f32 / (1u64 << 24) as f32
    }
    fn below(&mut self, n: usize) -> usize {
        (self.next() % n as u64) as usize
    }
}

fn uniform(rng: &mut Rng, shape: &[usize], bound: f32) -> Result<Tensor<f32>, Err> {
    let n: usize = shape.iter().product();
    let v: Vec<f32> = (0..n).map(|_| (rng.unit() * 2.0 - 1.0) * bound).collect();
    Ok(Tensor::from_slice(&v, shape)?)
}

/// 順序: emb、(conv w, conv b) x 3、fc w、fc b。emb の 0 行目（詰め物 id）は 0。
fn init_params(rng: &mut Rng) -> Result<Vec<Tensor<f32>>, Err> {
    let mut emb = uniform(rng, &[VOCAB, EMB], 0.3)?
        .as_slice()
        .ok_or("emb が非 contiguous")?
        .to_vec();
    emb[..EMB].iter_mut().for_each(|x| *x = 0.0);
    let mut p = vec![Tensor::from_slice(&emb, &[VOCAB, EMB])?];
    for k in KERNELS {
        let bound = 1.0 / ((EMB * k) as f32).sqrt();
        p.push(uniform(rng, &[CH, EMB, k], bound)?);
        p.push(uniform(rng, &[CH], bound)?);
    }
    let fb = 1.0 / ((CH * KERNELS.len()) as f32).sqrt();
    p.push(uniform(rng, &[CH * KERNELS.len(), CLASSES], fb)?);
    p.push(uniform(rng, &[CLASSES], fb)?);
    Ok(p)
}

struct Batch {
    ids: Tensor<i32>,
    /// `[B, T]`。`true` が本物のデータ（有効位置）。
    valid: Tensor<bool>,
    targets: Tensor<i32>,
}

/// 長さがばらつく系列を詰め物 id 0 で `SEQ_LEN` に揃える。クラス `c` の系列には目印 id `1 + c` を 1 つ埋める。
fn make_batch(rng: &mut Rng) -> Result<Batch, Err> {
    let mut ids = vec![0i32; BATCH * SEQ_LEN];
    let mut valid = vec![false; BATCH * SEQ_LEN];
    let mut targets = vec![0i32; BATCH];
    for b in 0..BATCH {
        let len = SEQ_LEN / 2 + rng.below(SEQ_LEN / 2 + 1);
        let class = rng.below(CLASSES);
        for j in 0..len {
            ids[b * SEQ_LEN + j] = (1 + CLASSES + rng.below(VOCAB - 1 - CLASSES)) as i32;
            valid[b * SEQ_LEN + j] = true;
        }
        ids[b * SEQ_LEN + rng.below(len)] = (1 + class) as i32;
        targets[b] = class as i32;
    }
    Ok(Batch {
        ids: Tensor::from_slice(&ids, &[BATCH, SEQ_LEN])?,
        valid: Tensor::from_slice(&valid, &[BATCH, SEQ_LEN])?,
        targets: Tensor::from_slice(&targets, &[BATCH])?,
    })
}

fn make_tape(device: &str) -> Result<Tape, Err> {
    match device {
        "cpu" => Ok(fandhe_ai::tape()),
        #[cfg(target_os = "macos")]
        "metal" => Ok(fandhe_ai::tape_for(Device::Metal)?),
        "cuda" => Ok(fandhe_ai::tape_for(Device::Cuda(0))?),
        other => Err(format!("このビルドで使えない device: {other}").into()),
    }
}

/// 1 step 学習して loss を返す。`params` は更新後の値へ置き換わる。
fn train_step(
    device: &str,
    params: &mut Vec<Tensor<f32>>,
    opt: &mut AdamW,
    batch: &Batch,
) -> Result<f32, Err> {
    let tape = make_tape(device)?;
    let leaves: Vec<Var<'_>> = params.iter().map(|p| tape.var(p)).collect();

    // [B, T, E] → [B, E, T]（conv1d の入力は [N, C, T]）。
    let x = leaves[0].embedding(&batch.ids, Some(0))?.transpose(1, 2)?;
    let mut pooled = Vec::new();
    for (i, k) in KERNELS.iter().enumerate() {
        // padding = k / 2（k は奇数）なので T_out == T で、系列の有効位置マスクをそのまま渡せる。
        let (w, b) = (&leaves[1 + 2 * i], &leaves[2 + 2 * i]);
        pooled.push(x.conv1d_relu_masked_max(w, Some(b), k / 2, Some(&batch.valid))?);
    }
    let feat = Var::cat(&pooled, 1)?.dropout(DROPOUT, true)?;
    let n = leaves.len();
    let logits = feat.matmul(&leaves[n - 2])?.add(&leaves[n - 1])?;
    let loss = logits.cross_entropy_loss(&batch.targets, 1, Reduction::Mean)?;

    let grads = tape.backward(&loss)?;
    let mut g = Vec::with_capacity(leaves.len());
    for l in &leaves {
        g.push(grads.get(l)?.ok_or("勾配が None")?.clone());
    }
    let pairs: Vec<(&Tensor<f32>, &Tensor<f32>)> = params.iter().zip(g.iter()).collect();
    let updated = opt.step(&pairs)?;
    let loss_value = loss.to_tensor().get(&[]).ok_or("loss がスカラーでない")?;
    drop((grads, loss, logits, feat, pooled, x, leaves));
    *params = updated;
    Ok(loss_value)
}

/// `steps` step 学習し、step ごとの loss を返す。
fn run(device: &str, steps: usize) -> Result<Vec<f32>, Err> {
    fandhe_ai::manual_seed(0);
    let mut rng = Rng(0x9E37_79B9_7F4A_7C15);
    let mut params = init_params(&mut rng)?;
    let mut opt = AdamW::new(AdamWConfig {
        lr: LR,
        ..AdamWConfig::default()
    })?;
    let mut losses = Vec::with_capacity(steps);
    for _ in 0..steps {
        let batch = make_batch(&mut rng)?;
        losses.push(train_step(device, &mut params, &mut opt, &batch)?);
    }
    Ok(losses)
}

/// 先頭・末尾 5 step の loss の平均。
fn head_tail_mean(losses: &[f32]) -> (f32, f32) {
    let mean = |s: &[f32]| s.iter().sum::<f32>() / s.len() as f32;
    (mean(&losses[..5]), mean(&losses[losses.len() - 5..]))
}

fn main() -> Result<(), Err> {
    let device = std::env::args().nth(1).unwrap_or_else(|| "cpu".into());
    let losses = run(&device, STEPS)?;
    for (i, l) in losses.iter().enumerate().filter(|(i, _)| i % 10 == 0) {
        println!("step {i:>3}  loss {l:.4}");
    }
    let (head, tail) = head_tail_mean(&losses);
    println!("loss 平均: 先頭 5 step {head:.4} → 末尾 5 step {tail:.4}");
    if !losses.iter().all(|l| l.is_finite()) || tail >= head {
        return Err("loss が有限のまま下がらなかった".into());
    }
    Ok(())
}
```

実行（既定は CPU。引数は `cpu` / `metal` / `cuda`）:

```bash
cargo run --release -p fandhe-ai --example text_cnn_masked_max -- cpu
```

## Notes

- 0.18.3 の tarball に追加された example。`Var::conv1d_relu_masked_max` は 0.18.0 から
- `metal` は macOS、`cuda` は CUDA 搭載機のみ。使えなければエラーで終了コード 1（暗黙の CPU フォールバックはしない）
- 学習 step の「記録と再生」は非公開で、この例は使わない
- Metal の専用カーネルは `O` と `C * k` が 8 の倍数のときに使われる。引数・エラー・速さは [masked-max-pool ガイド](../references/guides/masked-max-pool.md)
- Source: https://raw.githubusercontent.com/Fandhe-AI/fandhe-ai/v0.18.3/crates/facade/examples/text_cnn_masked_max.rs（v0.18.3, 取得日 2026-12-22。モジュール doc の `//!` とテストモジュールは省略）

## Related

- [masked-max-pool](../references/guides/masked-max-pool.md)
- [var-nn-ops](../references/api/var-nn-ops.md)
