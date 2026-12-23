# install

ROCm 10.2.0 (TheRock) repository setup, amdrocm meta-package installation, PATH configuration, and verification on Linux. These are AMD ROCm commands (apt, amd-smi), not the same-named NVIDIA CUDA toolchain; the NVIDIA equivalent is covered by the separate nvidia-cuda skill. Source: install/include/200-install.rst, 300-post-install.rst, 400-uninstall.rst (ROCm/rocm-docs)

> **注意**: ROCm 7.2.4 以前がインストール済みの場合は、先にアンインストールしてから進める（公式 note）。

## リポジトリ登録（Ubuntu 24.04 の例）

```sh
# Download and install GPG key
sudo mkdir --parents --mode=0755 /etc/apt/keyrings
wget https://stable.repo.amd.com/rocm/gpg/packages.gpg -O - | \
    gpg --dearmor | sudo tee /etc/apt/keyrings/amdrocm.gpg > /dev/null

sudo tee /etc/apt/sources.list.d/amdrocm-stable.sources << EOF
X-Repo-Id: amdrocm-stable
Types: deb
URIs: https://stable.repo.amd.com/rocm/core/packages/ubuntu2404/
Suites: stable
Components: main
Architectures: amd64
Signed-By: /etc/apt/keyrings/amdrocm.gpg
Enabled: yes
EOF

sudo apt update
```

`URIs` の `ubuntu2404` はディストリビューションに応じて読み替える（公式は `ubuntu2204` / `ubuntu2604` / `debian12` / `debian13` も記載）。

## カーネルドライバーの導入

AMD GPU Driver (amdgpu) は ROCm パッケージとは別に、AMD GPU Driver のドキュメント（Ubuntu native installation 等）の手順で導入する。互換性は Compatibility matrix を参照。

Instinct と Radeon では AMD GPU Driver を導入する。Ryzen APU では Ubuntu の inbox カーネルドライバーを使用する（インストールページは、Ubuntu 24.04 では OEM カーネル 6.14 以降が必要としている。Compatibility matrix の記載は 24.04.5 の HWE 7.0）。`amdgpu-install`（31.70.1.317001）による導入は Radeon / Ryzen のみが対象。

## ROCm パッケージの導入

```sh
sudo apt install amdrocm10.2
```

アーキテクチャ別のメタパッケージを使う場合は `amdrocm10.2-gfx942` のように gfx 名を付ける。

```sh
sudo apt install amdrocm10.2-gfx942
```

開発環境（ビルド用）は `amdrocm-core-dev10.2`、プロファイラーは `amdrocm-developer-tools10.2`、全部入りは `amdrocm-core-sdk10.2`（いずれも gfx 別は `-gfx942` 等を付与。RHEL 系の開発パッケージは `amdrocm-core-devel10.2`）。

## GPU アクセス権の設定

Adapted (not in the official docs): `$LOGNAME` に引用符を付けたもの。

```sh
# Add the current user to the render and video groups
sudo usermod -a -G render,video "$LOGNAME"
```

設定を反映するには再起動する。グループを使わずに udev ルールで許可する方法もある（公式インストールページ）。コンテナ環境では、ホスト側で設定する。

## PATH の設定

Adapted (not in the official docs): 公式の tarball 向けの例 `export ROCM_PATH=$(pwd)/install` を、パッケージ版のインストール先に変え、値に引用符を付けたもの。

```sh
export ROCM_PATH=/opt/rocm/core-10.2
export PATH="$PATH:$ROCM_PATH/bin"
export LD_LIBRARY_PATH="$ROCM_PATH/lib"
```

パッケージ版のインストール先は `/opt/rocm/core-10.2`（ASAN 版は `/opt/rocm/core-asan-10.2`）で、`/opt/rocm` 配下に後方互換の symlink が作成される（transition guide 記載）。公式 post-install の `ROCM_PATH` 例は tarball 展開先を指すため、パッケージ版では上記のとおり読み替える。

## インストール検証

```sh
rocminfo
amd-smi version
```

GPU agent が列挙され、`amd-smi version` に ROCm version 10.2.0 が表示されることを確認する。

## pip による導入（任意）

```sh
python -m pip install --index-url https://stable.repo.amd.com/rocm/whl-next/ "rocm[libraries,device-all]==10.2.0"
```

仮想環境（例: Ubuntu 24.04 では `python3.12 -m venv .venv` と `source .venv/bin/activate`）内で実行する。特定アーキのみの場合は `device-gfx950` / `device-gfx942` 等を指定する。`devel` パッケージを入れた場合は `rocm-sdk init`、確認は `rocm-sdk targets` と `rocm-sdk test`。

## アンインストール

> **警告**: 以下はインストール済みの ROCm スタック全体を削除する。稼働中のワークロードが依存していないことを確認してから実行すること。

```sh
sudo apt autoremove amdrocm10.2
```

アーキ別にインストールした場合は `amdrocm10.2-gfx942` のようにインストール時のパッケージ名を指定する。リポジトリ定義の削除は `sudo rm -f /etc/apt/sources.list.d/amdrocm-stable.sources`（公式手順）。
