---
source: https://fandhe-ai.github.io/fandhe-ai/guides/from-mlx/
---

# MLX から移るときの違い

MLX で組んだモデルを fandhe-ai へ移すと、同じ設定でも結果が合わない点がいくつかあります。
このページは挙動が変わる点の一覧です。MLX のモデルを自動変換する道具は提供していません。

## Signature / Usage

### conv1d の入力の移し方

`[N, L, C]` のデータは、軸を入れ替えて `[N, C, L]` にしてから渡します。
`Tensor::permute` は zero-copy の view を返すので、メモリ上の並びを揃えたいときは続けて
`contiguous()` を呼びます。

```rust
use fandhe_ai::Tensor;

// MLX の並び [N, L, C] = [2, 5, 3]
let x = Tensor::new((0..30).map(|i| i as f32).collect::<Vec<_>>(), &[2, 5, 3])?;
// fandhe-ai の並び [N, C, L] = [2, 3, 5]
let x_ncl = x.permute(&[0, 2, 1])?.contiguous();
```

重みも同じく軸の入れ替えが要ります。MLX の `[Cout, K, Cin]` を `[Cout, Cin, K]`
（`groups = 1` のとき）へ `permute(&[0, 2, 1])` で並べ替えます。
出力 `[N, Cout, Lout]` を MLX 側の `[N, Lout, Cout]` と比べるときも逆向きに入れ替えます。

### AdamW の補正

fandhe-ai の AdamW は既定で torch と同じ補正（`lr / bias_correction1`、`sqrt(v) / sqrt(bias_correction2)`）を
掛けます。MLX の AdamW は既定で補正を掛けないため、同じ `lr`・`beta` でも学習初期の
更新量が異なり、損失の軌跡が一致しません。

`AdamW::with_bias_correction(false)` を呼ぶと MLX の `bias_correction=False` と同じ更新式になります。

```rust
use fandhe_ai::optim::{AdamW, AdamWConfig};

let opt = AdamW::new(AdamWConfig::default())?.with_bias_correction(false);
```

`AdamWConfig` のフィールドは増えていません。この設定は host 版の `AdamW` 限定で、`compat` の
`Optimizer::AdamW` やデバイス常駐の学習経路では切れません。

m・v の更新に FMA（`f32::mul_add`）を使うため、MLX と bit 一致はしません（数値一致の複合判定の範囲です）。

### weight_decay

`AdamWConfig::default()` の `weight_decay` は 0.01 です。MLX 側で別の値を使っているときは、
移した側で明示します。

```rust
use fandhe_ai::optim::AdamWConfig;

let config = AdamWConfig {
    lr: 1e-3,
    weight_decay: 0.1, // MLX 側の値に合わせる
    ..AdamWConfig::default()
};
```

## Options / Props

### 違いの一覧

| 項目 | MLX | fandhe-ai |
|---|---|---|
| `conv1d` の入力の並び | `[N, L, C]` | `[N, C, L]` |
| `conv1d` の重みの並び | `[Cout, K, Cin]` | `[Cout, Cin / groups, K]` |
| AdamW の補正（bias correction） | 既定でなし | 既定であり（`with_bias_correction(false)` で切れる） |
| AdamW の `weight_decay` 既定 | 設定による | 0.01（torch と同じ） |

fandhe-ai の `conv1d` は torch と同じ並びです（出力は `[N, Cout, Lout]`）。
`compat::Sequential::add_conv1d` も同じ並びを使います。

## Notes

- MLX 自体（`mx.array`・`mlx.nn`・`mlx.optimizers`）は `apple-silicon` スキルの担当。本ページは fandhe-ai 側の挙動差だけを扱い、MLX 側の既定値は公式サイトの記述を転記している（MLX の一次情報は未確認）
- `AdamW::with_bias_correction` は `fandhe-ai-autodiff` 0.17.2 の公開面で確認した（`fandhe_ai::optim::AdamW` はその再エクスポート）。`AdamWConfig` のフィールドは増えておらず、`compat::Optimizer::AdamW` やデバイス常駐の学習経路では補正を切れない（`../optim/optimizers.md`）
- Source: https://fandhe-ai.github.io/fandhe-ai/guides/from-mlx/ と https://raw.githubusercontent.com/Fandhe-AI/fandhe-ai/v0.18.3/site/guides/from-mlx.md（v0.18.3。取得日 2026-12-10 は v0.17.2 時点）

## Related

- [optimizers](../optim/optimizers.md)
- [compat-sequential](../api/compat-sequential.md)
- [numerical-parity](./numerical-parity.md)
