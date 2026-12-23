# mlx-install

Installing MLX from PyPI or building it from source (Python and C++ APIs) on Apple Silicon. Source: MLX Installation

## PyPI からインストールする

PyPI から入れる場合の要件（MLX 0.33.0）。

| 対象 | 要件 |
| --- | --- |
| macOS | Apple silicon、ネイティブ Python 3.11 以上、macOS 15.0 以上 |
| Linux (CUDA) | Nvidia SM 7.5 以上、ドライバー 550.54.14 以上、CUDA toolkit 12.0 以上、glibc 2.39 以上、Python 3.11 以上 |
| Linux (CPU のみ) | glibc 2.39 以上、Python 3.11 以上 |

公式の同じページの注記は macOS 14.0 以上のままで、要件の箇条書き（15.0）と食い違う（表は箇条書きの値）。0.33.0 で macOS 14 / Ubuntu 22.04 / Python 3.10 向けのビルド済みバイナリは廃止された。macOS 14 / Ubuntu 22.04 はソースからのビルドが引き続き可能（リリースノートの記載）。Python 3.10 は不可で、`setup.py` の `python_requires=">=3.11"` と `CMakeLists.txt` の `find_package(Python 3.11 ... REQUIRED)` により、ソースからの Python API ビルドにも 3.11 以上が必須（リリースノートの "You can still build from source code" は Python 3.10 についてはコードと食い違う）。出典: <https://github.com/ml-explore/mlx/blob/v0.33.0/docs/src/install.rst> / <https://github.com/ml-explore/mlx/releases/tag/v0.33.0> / <https://github.com/ml-explore/mlx/blob/v0.33.0/setup.py> / <https://github.com/ml-explore/mlx/blob/v0.33.0/CMakeLists.txt>

```sh
pip install mlx
```

Linux で CUDA を使う場合はエクストラを指定する。

```sh
pip install 'mlx[cuda12]'
pip install 'mlx[cuda13]'
```

Linux で CPU のみを使う場合。

```sh
pip install 'mlx[cpu]'
```

## ソースからビルドする（Python API）

```sh
git clone https://github.com/ml-explore/mlx.git mlx && cd mlx
```

```sh
pip install .
```

開発用（編集可能インストール）。

```sh
pip install -e ".[dev]"
```

C++ 側のみ再ビルドして高速反復する場合。

```sh
python setup.py build_ext --inplace
```

テストを実行する。

```sh
python python/tests/run.py
```

## ソースからビルドする（C++ API）

```sh
mkdir -p build && cd build
cmake .. && make -j
```

```sh
make test
```

```sh
make install
```

## Linux の前提パッケージ

```sh
sudo apt-get update -y
sudo apt-get install libblas-dev liblapack-dev liblapacke-dev -y
```

## Linux で CUDA ビルドを行う場合

> **注記**: MLX は Apple Silicon 以外に Linux/CUDA バックエンドもサポートしており、以下は MLX 公式ドキュメントに
> 記載された Linux 側のビルド手順（NVIDIA CUDA toolkit のセットアップ含む）。CUDA 自体の詳細な使い方は
> nvidia-cuda スキルを参照。

```sh
wget https://developer.download.nvidia.com/compute/cuda/repos/ubuntu2204/x86_64/cuda-keyring_1.1-1_all.deb
sudo dpkg -i cuda-keyring_1.1-1_all.deb
sudo apt-get update -y
sudo apt-get -y install cuda-toolkit-12-9
sudo apt-get install libblas-dev liblapack-dev liblapacke-dev libcudnn9-dev-cuda-12 -y
CMAKE_ARGS="-DMLX_BUILD_CUDA=ON" pip install -e ".[dev]"
```
