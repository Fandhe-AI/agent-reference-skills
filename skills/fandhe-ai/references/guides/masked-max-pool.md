---
source: https://fandhe-ai.github.io/fandhe-ai/guides/masked-max-pool/
---

# 長さの違う系列の conv1d と最大値プーリング

文字やバイトの列を 1 次元の畳み込みで読む小さな CNN では、`conv1d` → `relu` → 詰め物（padding）の位置を除く → 時間方向の最大値、という 4 つの計算が続きます。`Var::conv1d_relu_masked_max` は、この 4 つを 1 回の呼び出しで求めるメソッドです（0.18.0 から。0.17.3 以前には入っていません）。

## Signature / Usage

```rust
pub fn conv1d_relu_masked_max(
    &self,
    weight: &Var<'t>,
    bias: Option<&Var<'t>>,
    padding: usize,
    valid_mask: Option<&Tensor<bool>>,
) -> Result<Var<'t>, AutodiffError>
```

### 書き換え方

4 つの計算を順に書くと、次のようになります。`valid` は、本物のデータがある位置を `true` にした `[N, T]` の真偽値です。

```rust
use fandhe_ai::{Device, Tensor, tape_for};

// N = 2、C = 1、T = 4。2 行目は先頭の 2 つだけが本物のデータ。
let valid = vec![true, true, true, true, true, true, false, false];
let tape = tape_for(Device::Cpu)?;
let x = tape.var(&Tensor::new(vec![1.0, -2.0, 3.0, 0.5, 2.0, 1.0, 0.0, 0.0], &[2, 1, 4])?);
let w = tape.var(&Tensor::new(vec![0.5, 1.0, -0.5], &[1, 1, 3])?);
let b = tape.var(&Tensor::new(vec![0.1], &[1])?);

let add: Vec<f32> = valid.iter().map(|&v| if v { 0.0 } else { -1.0e9 }).collect();
let add = tape.var_no_grad(&Tensor::new(add, &[2, 1, 4])?);
let y = x
    .conv1d(&w, Some(&b), 1, 1, 1, 1)? // stride 1、padding 1、dilation 1、groups 1
    .relu()
    .add(&add)?
    .max(Some(2))?; // [N, O]
```

新しいメソッドでは、加算用の値を作る 2 つの文と `y` を求める文が、次の形になります。

```rust
let mask = Tensor::new(valid, &[2, 4])?;
let z = x.conv1d_relu_masked_max(&w, Some(&b), 1, Some(&mask))?; // [N, O]
```

`y` と `z` は、同じバックエンドで計算すれば 1 ビットも違いません。`x`・`w`・`b` の勾配も同じです。これはこのメソッドの契約で、CPU・Metal・CUDA のテストで確かめています。バックエンドどうしの比較は、ほかの演算と同じ[数値一致契約](./numerical-parity.md)に従います。

### C3 型のモデルを手組みする

テキスト分類の小さな CNN（幅の違う `conv1d` を 3 本並べ、それぞれ時間方向の最大値を取り、`concat` して `dropout`・`linear`・交差エントロピーへ進むモデル）は、このメソッドを枝ごとに 1 回呼んで組めます。

```rust
// x: [N, C, T]。valid: [N, T] の bool（true が本物のデータ）。k は奇数、padding は k / 2。
let mut pooled = Vec::new();
for (i, k) in [3, 5, 7].iter().enumerate() {
    let (w, b) = (&leaves[1 + 2 * i], &leaves[2 + 2 * i]);
    pooled.push(x.conv1d_relu_masked_max(w, Some(b), k / 2, Some(&valid))?);
}
let feat = Var::cat(&pooled, 1)?.dropout(0.2, true)?; // [N, 3 * O]
```

- **mask の渡し方**: `valid` は系列ごとの有効位置を `true` にした `[N, T]` の `bool` です。`padding` が `k / 2`（`k` は奇数）なら `T_out` が `T` に等しいので、3 本の枝で同じ mask を使い回せます。
- **使いどころ**: 長さの違う系列を詰め物で揃えて最大値プーリングするとき。mask を足す側の `-1e9` を自分で作る必要がなくなり、CPU と Metal では専用の計算で速くなります。
- **対象外**: 二階微分は使えません。
- **前提が崩れたとき**: 専用の計算に合わない形や CUDA では、エラーにせず 4 つの計算を順に行う合成へ戻ります。結果は同じで、速さだけが変わります。

最後まで動く例は `crates/facade/examples/text_cnn_masked_max.rs`（[Text CNN Masked Max](../../samples/text-cnn-masked-max.md)）です。公開面だけで合成データを数 step 学習し、loss が下がることを表示します。引数に `metal`（macOS）か `cuda` を渡すと、その機材で動かします。

```bash
cargo run --release -p fandhe-ai --example text_cnn_masked_max
```

## Options / Props

| 引数 | 形 | 説明 |
|---|---|---|
| `self` | `[N, C, T]` | 入力 |
| `weight` | `[O, C, k]` | 畳み込みの重み |
| `bias` | `[O]` | 要らなければ `None` |
| `padding` | 整数 | 入力の両端に足す 0 の数 |
| `valid_mask` | `[N, T_out]` の `bool` | `true` の位置だけで最大値を取る。`None` なら全位置 |

- `T_out` は `T + 2 * padding - k + 1` です。`k` が奇数で `padding` が `(k - 1) / 2` なら `T` と同じなので、入力の長さで作った mask をそのまま渡せます。
- mask は **`true` が有効**です。PyTorch の `key_padding_mask` のように `true` が「除く」を表す mask を持っているときは、反転してから渡します。
- stride・dilation・groups は 1 に固定です。ほかの値が要るときは 4 つの計算を順に書きます。

### エラーになる場合

次の場合は `AutodiffError::InvalidArgument` を返します。

- 入力・重み・bias・mask の形が合わない
- `N`・`C`・`T`・`O`・`k` のどれかが 0、または `T_out` が 1 以上にならない
- 大きすぎてメモリを確保できない
- 有効な位置が 1 つもない行がある（空文字列など。1 つ以上の位置を有効にするか、その行を除く）

別のテープの `Var` を渡すと `AutodiffError::TapeMismatch` になります。

## Notes

- **二階微分はできません。** 戻り値を通る `backward_create_graph` はエラーになります。要るときは 4 つの計算を順に書きます
- 無効な位置は内部で `-1e9` を足して除きます。畳み込みの出力が `1e9` に近い大きさになると、無効な位置が選ばれることがあります。順に書いたときと同じ限界です
- **専用の計算があるのは CPU と Metal です。** CUDA では、4 つの計算を順に行って同じ結果を返します。CPU と Metal でも、対応しない形では同じです（`N` が 1 のときや、Metal で `O` か `C * k` が 8 の倍数でないときなど）。エラーにはならず、速さは順に書いたときと同じ程度です
- 学習 step の再生による高速化は、現時点で公開していません。Metal で 1 step の計算をまとめて流す内部の仕組みはありますが、診断用でサポート対象外です

### 速さ

バイト列を読む小さな CNN の学習 1 step（順伝播・逆伝播・AdamW の更新まで）で、この部分だけを書き換えたときの時間です（公式の測定値）。

| 機材 | 順に書く | `conv1d_relu_masked_max` |
|---|---|---|
| Apple M4・CPU | 25.38 ms | 5.55 ms |
| Apple M4・Metal | 20.90 ms | 16.23 ms |
| DGX Spark（GB10）・CUDA | 47.02 ms | 47.51 ms（差は測定のばらつきの中） |

条件: バッチ 64、系列長 135、埋め込み 64 次元、出力 128 チャネルの畳み込みを 3 本（幅 3・5・7）、release ビルド、60 step の中央値を 5 回測った中央値（2026-12-12）。モデルの形や詰め物の割合が違えば、短くなる幅も変わります。0.18.1 では Metal の計算を速くしました。上の表とは別の回に同じ条件で測ると、Apple M4・Metal は 0.18.0 の 16.16 ms に対して 11.18 ms です（0.18.1 と同じ高速化を入れた開発版での値）。同じ機材では、CPU のほうが Metal より速いことは変わりません。

- Source: https://fandhe-ai.github.io/fandhe-ai/guides/masked-max-pool/ と https://raw.githubusercontent.com/Fandhe-AI/fandhe-ai/v0.18.3/site/guides/masked-max-pool.md（v0.18.3, 取得日 2026-12-22）。シグネチャは `fandhe-ai-autodiff` 0.18.3 の `src/conv_pool_fused.rs` で確認

## Related

- [var-nn-ops](../api/var-nn-ops.md)
- [numerical-parity](./numerical-parity.md)
- [Text CNN Masked Max](../../samples/text-cnn-masked-max.md)
