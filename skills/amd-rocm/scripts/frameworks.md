# frameworks

pip installation of ROCm 10.2.0 PyTorch wheels and GPU recognition verification. Source: ai-ecosystem frameworks/pytorch/install

## ROCm 版 PyTorch のインストール

```sh
python -m pip install --index-url https://stable.repo.amd.com/rocm/whl-next/ "torch[device-all]==2.15.0+rocm10.2.0" "torchvision[device-all]==0.29.2+rocm10.2.0" "torchaudio==2.11.1+rocm10.2.0"
```

仮想環境内で実行する。特定アーキのみの場合は `device-gfx950` / `device-gfx942` / `device-gfx90a` / `device-gfx1200` 等の extras を `torch[...]` と `torchvision[...]` に指定する（例: `"torch[device-gfx950]==2.15.0+rocm10.2.0"`）。公式は torch 2.14.0 / 2.13.0 の組み合わせも併記している（torchvision は 2.14.0 が 0.29.0、2.13.0 が 0.28.0）。

ROCm 10.1.0 のフレームワーク対応から TensorFlow 2.19.1 は外れた（release notes）。

## GPU 認識の確認

```sh
python3 -c 'import torch; print(torch.cuda.is_available())'
```

`True` が表示されれば PyTorch から ROCm GPU が認識されている。PyTorch は ROCm 環境でも `torch.cuda` 名前空間を使う。
