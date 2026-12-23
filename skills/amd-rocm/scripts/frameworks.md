# frameworks

pip installation of ROCm 10.2.0 PyTorch wheels and GPU recognition verification. Source: ai-ecosystem frameworks/pytorch/install

## ROCm 版 PyTorch のインストール

```sh
python -m pip install --index-url https://stable.repo.amd.com/rocm/whl-next/ "torch[device-all]==2.15.0+rocm10.2.0" "torchvision[device-all]==0.29.2+rocm10.2.0" "torchaudio==2.11.1+rocm10.2.0"
```

仮想環境内で実行する。特定アーキのみの場合は `device-gfx950` / `device-gfx942` / `device-gfx90a` / `device-gfx1200` 等の extras を `torch[...]` と `torchvision[...]` に指定する（例: `"torch[device-gfx950]==2.15.0+rocm10.2.0"`）。公式は次の組み合わせも併記している（いずれも `+rocm10.2.0`）: torch 2.14.0 / torchvision 0.29.0 / torchaudio 2.11.0.3、torch 2.13.0 / torchvision 0.28.0 / torchaudio 2.11.0.2。

ROCm 10.2.0 の release notes に載る TensorFlow は 2.21（gfx950 / gfx942 / gfx1200 / gfx1201 / gfx1100〜gfx1103 のみ）と 2.20（gfx950 / gfx942 のみ）。

## GPU 認識の確認

```sh
python -c "import torch; print('PyTorch:', torch.__version__); print('HIP available:', torch.cuda.is_available()); print('HIP version:', torch.version.hip); print('Devices:', [torch.cuda.get_device_name(i) for i in range(torch.cuda.device_count())])"
```

`HIP available: True` が表示されれば PyTorch から ROCm GPU が認識されている。PyTorch は ROCm 環境でも `torch.cuda` 名前空間を使う。
