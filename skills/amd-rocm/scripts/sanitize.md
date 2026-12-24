# sanitize

GPU AddressSanitizer build flags and runtime environment for detecting out-of-bounds and use-after-free errors on the device. These are AMD ROCm commands (hipcc -fsanitize=address, HSA_XNACK), not the same-named NVIDIA CUDA toolchain; the NVIDIA equivalent is covered by the separate nvidia-cuda skill. Source: llvm-project/using-gpu-sanitizer, install/asan.rst

## ASan 有効化ビルド

Adapted (not in the official docs): 公式例 `hipcc -g --offload-arch=gfx90a:xnack- -fsanitize=address -shared-libsan mini.hip -o mini` の対象アーキを、デバイス側を計装する `xnack+` に変えたもの。

```sh
hipcc -g --offload-arch=gfx942:xnack+ -fsanitize=address -shared-libsan mini.hip -o mini
```

`--offload-arch=<gfx>:xnack+` で対象アーキの XNACK を明示的に有効化し、`-fsanitize=address` で計装、`-shared-libsan` で共有ランタイム版の ASan を使用する。ROCm 10.2.0 の ASAN ビルドは gfx90a / gfx942 / gfx950 とマルチアーキ版のみ提供されるため、MI350 系では `gfx950:xnack+` を指定する（パッケージの対象は install/asan.rst、`xnack+` の指定は GPU sanitizer ガイドの記載）。実行環境の GPU とビルド対象を揃えること。

## 実行時の環境変数設定

```sh
# Configure ROCM_ASAN_PATH to the ASan install tree
export ROCM_ASAN_PATH=/opt/rocm/core-asan-10.2

# Enable XNACK for device-side GPU instrumentation
# Without this, only host-side (CPU) errors will be detected
export HSA_XNACK=1

# Locate ASan runtime directory and append instrumented library directories
ASAN_LIB_PATH=$(amdclang --print-file-name=libclang_rt.asan-x86_64.so 2>/dev/null || echo "")
export LD_LIBRARY_PATH="$LD_LIBRARY_PATH:${ASAN_LIB_PATH%/*}:${ROCM_ASAN_PATH}/lib:${ROCM_ASAN_PATH}/lib/llvm/lib:${ROCM_ASAN_PATH}/lib/rocm_sysdeps/lib/"

export ASAN_LIB_NAME=libclang_rt.asan-x86_64.so
export LD_PRELOAD="${ASAN_LIB_PATH%/*}/$ASAN_LIB_NAME:${ROCM_ASAN_PATH}/lib/libamdhip64.so:${ROCM_ASAN_PATH}/lib/libhsa-runtime64.so"
```

ASAN パッケージの導入には、通常版とは別の `amdrocm-stable-asan` リポジトリ（`https://stable.repo.amd.com/rocm/core/packages-asan/ubuntu2404/` など）の登録が必要。ビルドには `amdrocm-core-dev-asan10.2`（RHEL 系は `amdrocm-core-devel-asan10.2`）を使う。

`LD_PRELOAD` を export したシェルでは、以後に起動するすべてのコマンドに ASan ランタイムが読み込まれる。使い終えたら次で解除する。

```sh
unset ROCM_ASAN_PATH HSA_XNACK LD_PRELOAD ASAN_LIB_PATH ASAN_LIB_NAME LD_LIBRARY_PATH
```

この公式の解除コマンドは、もとから設定していた `LD_LIBRARY_PATH` の値も消す。必要な値がある場合は、新しいシェルを開き直す。

ROCm 10.2.0 の install/asan.rst（post-installation、パッケージマネージャー版）の内容。ASAN パッケージ（`amdrocm-asan10.2` / `amdrocm-asan10.2-gfx90a` / `amdrocm-asan10.2-gfx942` / `amdrocm-asan10.2-gfx950`。対象は gfx90a・gfx942・gfx950 とマルチアーキ版のみ）は `/opt/rocm/core-asan-10.2` にインストールされ、通常の `/opt/rocm/core-10.2` とは分離される。tarball 版は `ROCM_ASAN_PATH` を展開先の `install` ディレクトリにし、`PATH` に `$ROCM_ASAN_PATH/bin` を追加する（同 rst の tarball 手順）。

## ASan 実行時オプション

Adapted (not in the official docs): 公式が説明するフラグを `ASAN_OPTIONS` に設定した例。

```sh
export ASAN_OPTIONS=detect_leaks=0
```

`detect_leaks` の既定は 1。GPU を使うアプリでは、リークではない言語ランタイムの割り当てが終了時に大量に報告されるため、公式は `detect_leaks=0` か LSan の suppression ファイルで抑える方法を示している。`halt_on_error` の既定は 1（最初のエラーで停止）なので指定は不要。これらの設定はホスト側の ASan ランタイムにだけ効く。

## 計装済みアプリの実行

Adapted (not in the official docs): 公式が示す引数の値（m = 100, n1 = 11, n2 = 10, c = 100）をコマンドの形にしたもの。

```sh
./mini 100 11 10 100
```

`mini` は公式ガイドの例で、4 つの引数を必ず取る。この値では、最後の 10 スレッドによる範囲外アクセスが `heap-buffer-overflow` として報告される。デバイス側の検出には、HMM を有効にした Linux カーネル 5.6 以降と `HSA_XNACK=1` が必要。
