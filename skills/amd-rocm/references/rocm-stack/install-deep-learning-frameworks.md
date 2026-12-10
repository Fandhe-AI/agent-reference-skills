# Install Deep Learning Frameworks (PyTorch / TensorFlow / JAX / DGL)

Installing ROCm-enabled deep-learning frameworks, either via prebuilt Docker images or pip wheels, against ROCm Core SDK 10.2.0.

## Signature / Usage

```bash
# Docker: pull and run the ROCm PyTorch 2.15.0 image (Ubuntu 24.04, Python 3.12)
docker pull rocm/pytorch:rocm10.2.0_ubuntu24.04_py3.12_pytorch_release_2.15.0
docker run -it --rm \
    --device /dev/kfd \
    --device /dev/dri \
    --network=host \
    --ipc=host \
    --group-add=video \
    --cap-add=SYS_PTRACE \
    --security-opt seccomp=unconfined \
    rocm/pytorch:rocm10.2.0_ubuntu24.04_py3.12_pytorch_release_2.15.0 \
    bash

# pip wheels: PyTorch 2.15.0 for ROCm 10.2.0 from the AMD stable index
python -m pip install --index-url https://stable.repo.amd.com/rocm/whl-next/ \
    "torch[device-all]==2.15.0+rocm10.2.0" \
    "torchvision[device-all]==0.29.2+rocm10.2.0" \
    "torchaudio==2.11.1+rocm10.2.0"
```

## Options / Props

| Framework | Validated versions (ROCm 10.2.0) | Notes |
| --- | --- | --- |
| PyTorch | 2.15.0, 2.14.0, 2.13.0 on Linux (2.14.0 / 2.13.0 on Instinct only; 2.15.0 also on Radeon / Ryzen); 2.15.0 on Windows for Radeon / Ryzen | Docker image tag encodes ROCm version, OS, Python, and PyTorch version, e.g. `rocm/pytorch:rocm10.2.0_ubuntu24.04_py3.12_pytorch_release_2.15.0` (Ubuntu 26.04 / Python 3.14 images also exist); pip wheels carry per-architecture extras (`device-all`, `device-gfx950`, `device-gfx942`, ...) |
| JAX | 0.11.2, 0.11.1, 0.10.2 | Instinct for all three; 0.11.2 also on RDNA3 / RDNA4 (gfx1100-gfx1103, gfx1200, gfx1201); framework-specific ROCm build |
| TensorFlow | 2.21, 2.20 | 2.19.1 support was dropped in 10.1.0 |
| DGL | not listed as of 10.1.0 / 10.2.0 | The 10.1.0 and 10.2.0 AI ecosystem matrices no longer list DGL; follow the framework's own ROCm install guide |

## Notes

- ROCm Core SDK 10.2.0 (released 2026-11-18). The PyTorch install page offers Docker or pip for ROCm 10.2.0 / 10.1.0 / 10.0.0 / 7.14.1 / 7.14.0; the TensorFlow Docker tags for 10.2 use `rocm/tensorflow:rocm10.2-ubuntu24.04-py3.12-tf2.21`; the ROCm compatibility matrix lists PyTorch Python versions 3.14 to 3.10 on Linux and 3.14 to 3.11 on Windows / WSL
- Docker image tags pin the ROCm release they were built against (for example `rocm10.2.0`, `rocm10.1.0`, `rocm10.0`, `rocm7.14.1`, `rocm7.14`); re-check the tag against the official install page before use, since tag naming changed between releases
- The previous nightly index (`https://download.pytorch.org/whl/nightly/rocm7.2`) is not the documented 10.2.0 route; use the `stable.repo.amd.com/rocm/whl-next/` index with versions suffixed `+rocm10.2.0` (`torchvision` 2.14.0 pairing is `0.29.0` on 10.2.0; it was `0.29.0a0` on 10.1.0)
- Docker device flags (`--device /dev/kfd`, `--device /dev/dri`) are required for the container to reach the GPU; see [install-docker-spack.md](./install-docker-spack.md) for the general container GPU-passthrough pattern
- Source: https://rocm.docs.amd.com/projects/ai-ecosystem/en/latest/frameworks/pytorch/install.html and https://rocm.docs.amd.com/projects/ai-ecosystem/en/latest/frameworks/tensorflow/install.html (retrieved 2026-12-10)

## Related

- [Install on Linux](./install-linux.md)
- [AI Ecosystem](./ai-ecosystem.md)
