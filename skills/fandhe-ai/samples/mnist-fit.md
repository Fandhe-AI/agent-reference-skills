---
source: https://fandhe-ai.github.io/fandhe-ai/examples/mnist-fit/
---

# MNIST Fit

`compat::Sequential` の `compile` / `fit` / `evaluate` / `predict` で 784→128→10 の MLP を学習し、`save_model` / `load_model` で保存・復元した `predict` 出力が bit 一致することまでを 1 本で通す。合成データ（既定）か展開済み MNIST IDX を使う。

## Signature / Usage

### 実行

```sh
# 合成データ（既定。ネットワークに出ない）
cargo run -p fandhe-ai --example mnist_mlp --release

# 実 MNIST（展開済み IDX ディレクトリを位置引数で渡す。直前の合成データ実行で既定の保存先が残るため --save-dir で別の未作成パスを指定する）
cargo run -p fandhe-ai --example mnist_mlp --release -- '/path/to/mnist-idx' --save-dir '/path/to/another-new-model-dir'

# 保存先の指定（IDX ディレクトリと併用できる）
cargo run -p fandhe-ai --example mnist_mlp --release -- --save-dir '/path/to/new-model-dir'
```

- debug ビルドでも動くが遅いため `--release` を推奨する。
- 保存先は**まだ存在しないパス**に限る。既に何かがある場合は非 0 終了し、何も削除しない。保存先の親ディレクトリは既に存在している必要がある（example が作成するのは最終ディレクトリだけ。`check_save_dir_absent`）。省略時はカレント直下の `mnist_mlp_model` で、2 回目の実行は失敗する（保存物は残るので削除するか別の `--save-dir` を指定する）。
- 保存先とその祖先は利用者が管理する信頼できるローカルのものにする。他ユーザーが書き込める共有ディレクトリ（`/tmp` 等）は指定しない。

### 対応環境

終了コード 0 になるのは、公開判定 `compat::model_save_supported()` と `compat::model_load_supported()` がともに `true` の環境で、学習・保存・読み込み・出力一致の確認がすべて成功した場合に限る。起動直後にこの判定を確かめ、`false` ならデータの読み込み・学習・保存先の作成の前に非 0 終了する。対応範囲の正は公開関数の rustdoc（現時点は Linux x86_64 / aarch64 と macOS）。

### 実データ（MNIST）で試す

example 自身はネットワークに出ず、取得元の URL も sha256 値も同梱しない（取得と検証は利用者の責務）。

1. 信頼できる配布元から MNIST の 4 ファイル（`.gz`）を取得する。
2. `sha256sum` 等で、配布元が示す値と照合してデータの真正性を確かめる。
3. `gunzip` で展開する。
4. 次の固定ファイル名で 1 つのディレクトリに置く: `train-images-idx3-ubyte` / `train-labels-idx1-ubyte` / `t10k-images-idx3-ubyte` / `t10k-labels-idx1-ubyte`
5. そのディレクトリを位置引数で渡して実行する。

IDX は magic・次元・件数・長さを先に検証し、不正な入力は型付きエラーで非 0 終了する。

### 主要部分の抜粋

IDX 読み込み・引数解析・合成データ生成・テスト用モジュールは省略し、学習と保存往復に関わる関数だけを元の順序で抜粋する（各ブロックは原文の連続範囲、ブロック間の `// ...（省略）...` は編集者の省略表記）。全文は Source の example を参照。

```rust
/// `dir` を新規作成して `save_model` → `load_model` し、復元後のモデルの `predict(x)` を
/// 保存前の出力 `before` と比較する。
///
/// `run` と単体テストから呼ばれる。`before` は保存する `model` で同じ入力 `x` を `predict` した
/// 結果を渡す（`run` は `train_and_report` が正解率の計算で得た予測〈[`Report::test_logits`]〉を
/// 再利用し、推論を重ねない）。追加の推論は復元後の 1 回だけ。
/// `dir` が既にあれば何も書かずに Err を返す。
/// 保存したファイルは削除しない（失敗時も、作成した `dir` は空または書きかけのまま残る）。
fn save_and_verify(
    model: &Sequential,
    x: &Tensor<f32>,
    before: &Tensor<f32>,
    dir: &Path,
) -> Result<RoundTripDiff, DynError> {
    create_save_dir(dir)?;
    save_model(model, dir)?;
    let loaded = load_model(dir)?;
    let after = loaded.predict(x)?;
    compare_outputs(before, &after)
}

// ...（省略）...

/// 784→128→10 の MLP を組んで Adam + CrossEntropy で compile する。
fn build_model() -> Result<Sequential, AutodiffError> {
    let mut model = Sequential::new()
        .add_linear(IMAGE_LEN, HIDDEN, 1)?
        .add_relu()
        .add_linear(HIDDEN, NUM_CLASSES, 2)?;
    model.compile(
        Optimizer::Adam(AdamConfig {
            lr: LR,
            ..AdamConfig::default()
        }),
        Loss::CrossEntropy,
    )?;
    Ok(model)
}

// ...（省略）...

/// `fit` → `evaluate` → `predict` を実行し、結果を標準出力へ表示する。
fn train_and_report(
    model: &mut Sequential,
    train: &Dataset,
    test: &Dataset,
) -> Result<Report, DynError> {
    let history = model.fit(
        &train.x,
        &train.y,
        FitConfig::new(EPOCHS, BATCH_SIZE).shuffle(true),
    )?;
    for (i, loss) in history.loss.iter().enumerate() {
        println!("epoch {}/{}: loss = {loss:.4}", i + 1, EPOCHS);
    }
    let test_loss = model.evaluate(&test.x, &test.y, BATCH_SIZE)?;
    let logits = model.predict(&test.x)?;
    let metrics = MetricsResult::compute(&[Metrics::Accuracy], &logits, &test.y)?;
    let test_acc = metrics.accuracy.ok_or("accuracy が計算されなかった")?;
    println!("test loss = {test_loss:.4}, test accuracy = {test_acc:.4}");
    Ok(Report {
        epoch_loss: history.loss,
        test_loss,
        test_acc,
        test_logits: logits,
    })
}

// ...（省略）...

/// 健全性検査。失敗すると非 0 終了にする。
fn check_result(r: &Report) -> Result<(), DynError> {
    let (Some(&first), Some(&last)) = (r.epoch_loss.first(), r.epoch_loss.last()) else {
        return Err("学習履歴（history）が空である".into());
    };
    if !r.epoch_loss.iter().all(|l| l.is_finite()) || !r.test_loss.is_finite() {
        return Err("loss が有限でない".into());
    }
    if !r.test_acc.is_finite() {
        return Err("accuracy が有限でない".into());
    }
    if last.partial_cmp(&first) != Some(std::cmp::Ordering::Less) {
        return Err(format!("loss が減少していない（初回 {first}, 最終 {last}）").into());
    }
    if r.test_acc.partial_cmp(&MIN_ACCURACY) != Some(std::cmp::Ordering::Greater) {
        return Err(format!("test accuracy {} が下限 {MIN_ACCURACY} 以下", r.test_acc).into());
    }
    Ok(())
}

// ...（省略）...

/// 引数解析後の本体。[`run_from_args`] から呼ばれる。`round_trip_supported` はテストで非対応環境を
/// 再現するために注入する（本番は [`round_trip_supported`]）。
fn run_with(args: &Args, round_trip_supported: bool) -> Result<RunOutcome, DynError> {
    check_round_trip_supported(round_trip_supported)?;
    check_save_dir_absent(&args.save_dir)?;
    println!("保存先: {}", args.save_dir.display());
    fandhe_ai::manual_seed(SEED_GLOBAL);
    let (train, test, kind) = load_datasets(&args.source)?;
    let (n_train, n_test) = (train.x.shape()[0], test.x.shape()[0]);
    println!("== MLP 784→{HIDDEN}→10 / {kind}（train={n_train}, test={n_test}） ==");
    let mut model = build_model()?;
    let report = train_and_report(&mut model, &train, &test)?;
    check_result(&report)?;
    let diff = save_and_verify(&model, &test.x, &report.test_logits, &args.save_dir)?;
    println!(
        "save_model → load_model: predict 出力の最大差 = {:e}（bit 不一致 {}/{} 要素。保存先 {} は残す）",
        diff.max_abs_diff,
        diff.bit_mismatches,
        diff.len,
        args.save_dir.display()
    );
    check_round_trip(&diff)?;
    Ok(RunOutcome {
        kind,
        n_train,
        n_test,
        report,
        diff,
    })
}
```

## Options / Props

| 引数 | 型 | 既定 | 説明 |
| --- | --- | --- | --- |
| 位置引数（`<mnist-idx-dir>`） | パス | なし（合成データ） | 展開済み MNIST IDX 4 ファイルを置いたディレクトリ |
| `--save-dir <path>` | パス | `mnist_mlp_model` | `save_model` の保存先。まだ存在しないパスに限る |

## Notes

- モデルは 784→128→10 の MLP、Adam（lr=1e-3）、バッチ 64、3 epoch、`shuffle(true)`。再現性のため `run_with` が対応環境と保存先を確認した後、データ準備の前に `manual_seed(SEED_GLOBAL)` を呼んで固定する
- 合成データでの実行結果（サイト原稿の記載）: epoch 1/3 loss = 0.6468、epoch 2/3 loss = 0.0126、epoch 3/3 loss = 0.0054、`test accuracy = 1.0000`、往復の bit 不一致 0。下位桁は CPU・コンパイラ・並列実行順序に依存しうる
- 0.17.2 で追加された example。`fit` の CPU 学習の例で、GPU 学習は `gpu-fit.md`。学習ループを自分で書く版は `training-loop.md`
- `save_model` / `load_model` の契約は `references/api/compat-model-io.md`
- Source: https://fandhe-ai.github.io/fandhe-ai/examples/mnist-fit/ と https://raw.githubusercontent.com/Fandhe-AI/fandhe-ai/v0.18.3/site/examples/mnist-fit.md（v0.18.3。取得日 2026-12-10 は v0.17.2 時点。コードは `crates/facade/examples/mnist_mlp.rs` の抜粋）

## Related

- [GPU Fit](./gpu-fit.md)
- [Training Loop](./training-loop.md)
- [compat: save_model / load_model](../references/api/compat-model-io.md)
