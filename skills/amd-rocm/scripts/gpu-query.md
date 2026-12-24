# gpu-query

rocminfo and amd-smi commands for querying and monitoring GPU state. These are AMD ROCm commands (rocminfo, amd-smi), not the same-named NVIDIA CUDA toolchain; the NVIDIA equivalent is covered by the separate nvidia-cuda skill. Source: amdsmi/amdsmi-cli-tool

## agent 一覧の表示

```sh
rocminfo
```

搭載されている CPU/GPU の agent と、GPU の gfx アーキ名を一覧表示する。

## デバイス一覧の表示

Adapted (not in the official docs): 2 行目は、公式のオプション表にある `--gpu` を付けたもの。

```sh
amd-smi list -e
amd-smi list --gpu 0
```

`list` は各 GPU の BDF・UUID・KFD_ID・NODE_ID・Partition ID を表示する。`-e` は CARD・RENDER・HSA_ID・HIP_ID・HIP_UUID・OAM_ID との対応を表示し、物理 GPU と論理 GPU ID の対応付けに使う。`--gpu` は ID・BDF・UUID で対象を絞り込む。

## 静的ハードウェア情報の照会

```sh
amd-smi static --gpu 0
```

指定した GPU の静的情報を表示する。

## 動的メトリクスの照会

Adapted (not in the official docs): 公式のオプション表にあるフラグを組み合わせたもの。

```sh
amd-smi metric --gpu 0 -p -t -c
```

`-p`（電力）・`-t`（温度）・`-c`（クロック）等のフラグでメトリクスを絞り込む。

## リアルタイムモニタリング

```sh
amd-smi monitor --power-usage --temperature
amd-smi monitor --watch 1 --iterations 30
```

`--watch`（`-w`）は表示間隔秒数、`--iterations` は表示回数。

## バージョン確認

```sh
amd-smi version
```

## GPU リセット

> **警告**: 1 台を指定しても、影響はその GPU に限られない（公式の警告）。次の条件に当てはまる間は実行しない。
>
> - `/dev/kfd` を開いているプロセスが残っている。対象の GPU を使っていないプロセスも終了させられ、`ROCR_VISIBLE_DEVICES` / `HIP_VISIBLE_DEVICES` では防げない。
> - 同じ XGMI hive の GPU（Instinct MI シリーズなど）を止められない。1 台のリセットで hive 内の全 GPU がリセットされる。接続は `amd-smi xgmi` か `amd-smi topology` で確認する。
> - 同じ上流 PCIe スイッチにつながる GPU を止められない。スイッチ配下の全 GPU に影響することがある。

Adapted (not in the official docs): 公式例 `amd-smi reset --gpureset --gpu all` の対象を `0` に変え、公式ヘルプが必要とする `sudo` を付けたもの。

```sh
sudo amd-smi reset --gpureset --gpu 0
```

`--gpu` を省くと、すべての GPU が対象になる。

`rocm-smi`（rocm-smi-lib）は deprecated で、公式は `amd-smi` の使用を案内している。ROCm 10.1 の TheRock ビルドからは外れていたが、10.2 で再び含まれるようになった（rocm-smi-lib の CHANGELOG）。
