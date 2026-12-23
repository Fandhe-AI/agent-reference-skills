# hipcc-build

hipcc invocations for HIP source compilation, code object generation for a target GPU, and resource usage reports. Source: rocm-examples HIP-Basic/hipify, HIP/how-to/kernel_language_cpp_support, HIP/how-to/performance_guidelines (therock-10.2)

## 基本コンパイル

```sh
hipcc main.hip -o hip_hipify
```

`hipcc` はコンパイラ本体ではなく、コンパイラを呼び出すドライバー。

## ターゲット GPU を指定した code object の生成

```sh
hipcc --genco --offload-arch=gfx942 kernel.hip -o kernel.co
```

`--offload-arch` に対象 GPU の gfx アーキ名（例: `gfx942`、`gfx1100`）を指定する。`kernel.hip` と `kernel.co` は入力と出力のファイル名の例。`--offload-arch` は `--genco` なしの通常のコンパイルでも使える。実機の gfx 名は `rocminfo` で確認する。

```sh
rocminfo
```

## リソース使用量の表示

```sh
hipcc --resource-usage kernel.hip
```

デバッグビルド（`-g`）は [debug.md](./debug.md) を参照。
