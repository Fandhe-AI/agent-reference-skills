# debug

rocgdb commands for local kernel debugging and HIP runtime logging/serialization environment variables. These are AMD ROCm commands (rocgdb, AMD_LOG_LEVEL), not the same-named NVIDIA CUDA toolchain; the NVIDIA equivalent is covered by the separate nvidia-cuda skill. Source: HIP/how-to/debugging, HIP/how-to/logging, HIP/data/env_variables_hip, using-gpu-sanitizer (docs-10.2.0)

## デバッグビルド

Adapted (not in the official docs): 公式の GPU sanitizer ガイドの `hipcc -g ... mini.hip -o mini` から、sanitizer 用のオプションを除いたもの。

```sh
hipcc -g mini.hip -o mini
```

`-g` でデバッグ情報を付ける。

## ローカルデバッグの開始

Adapted (not in the official docs): `PATH` の値に引用符を付けたもの。

```sh
export PATH="$PATH:/opt/rocm/bin"
rocgdb ./hipTexObjPitch
```

`./hipTexObjPitch` は公式例の実行ファイル名。自分のアプリに読み替える。

## ブレークポイントと実行

以下は `rocgdb` 起動後の対話プロンプトに入力するコマンドであり、シェルには入力しない。

```sh
break main
run
c
```

## ログレベルの設定

```sh
export AMD_LOG_LEVEL=4
```

`AMD_LOG_LEVEL` の値は `0`（なし・既定）、`1`（error）、`2`（warning）、`3`（info）、`4`（debug）、`5`（extra debug）。設定した値以下のログがすべて出力される。

## カーネル実行の逐次化

Adapted (not in the official docs): このあとの 2 つの例は、公式の環境変数表とデバッグガイドにある変数と値を `export` の形にしたもの。

```sh
export HIP_LAUNCH_BLOCKING=1
```

`HIP_LAUNCH_BLOCKING=1` はカーネルの enqueue を逐次化する。公式の環境変数表では `AMD_SERIALIZE_KERNEL` と同じ動作とされている。

```sh
export AMD_SERIALIZE_KERNEL=3
export AMD_SERIALIZE_COPY=3
```

`AMD_SERIALIZE_KERNEL` はカーネル、`AMD_SERIALIZE_COPY` はコピーの enqueue 前後の待機を制御する（`0`: 無効・既定、`1`: enqueue 前に完了を待つ、`2`: enqueue 後に完了を待つ、`3`: 両方）。公式のデバッグガイドは、障害の本当の発生箇所を特定するときに両方を `3` にする方法を示している。
