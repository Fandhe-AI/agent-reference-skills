# validation

ROCm Validation Suite (rvs) commands for GPU listing, configuration-driven stress tests, and stress-level runs. Source: ROCmValidationSuite/ug1main

## GPU 一覧の表示

```sh
./rvs -g
```

マシンにある対応 GPU を一覧表示する。`./rvs` は RVS の実行ファイルがあるディレクトリで実行する形（公式例のまま）。

> **警告**: 以下のテストは GPU に高い負荷をかける。他のワークロードが動いている GPU や、電源・冷却に余裕のない環境では実行しない。レベル 5 は数時間かかり、ピーク TDP を狙う電力ストレス試験を含む。

## 設定ファイルによるテスト実行

```sh
./rvs -c ../share/rocm-validation-suite/conf/MI300X/gst_single.conf
```

`-c` で指定した設定ファイル（GPU Stress Test 等のモジュール定義）に従ってテストを実行する。設定ファイルは `/opt/rocm/share/rocm-validation-suite/conf/` にあり、GPU 別の設定はその下の `MI300X/` などのサブフォルダーにある。公式は、GPU 別の設定があれば必ずそれを使うよう求めている。`conf/` 直下のファイルは汎用のサンプルで、しきい値が実機に合わないことがある。

## ストレスレベル指定実行

```sh
./rvs -r 3
```

`-r` は 1〜5 のストレスレベルを指定する定義済みテストを実行する（5 が最大負荷）。
