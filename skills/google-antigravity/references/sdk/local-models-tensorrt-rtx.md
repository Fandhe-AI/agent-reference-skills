---
source: https://antigravity.google/docs/sdk/local-models#nvidia-tensorrt-rtx-preview
---

# NVIDIA TensorRT-RTX backend for LiteRTAgentConfig (preview)

Setting `backend=LiteRTBackend.NPU` (or `backend="npu"`) on `LiteRTAgentConfig` runs on-device inference through LiteRT's NVIDIA TensorRT-RTX integration on Linux and Windows RTX GPUs. It is an early preview distributed through LiteRT-LM nightly builds; package names, model checkpoints, and setup steps may change before general availability.

## Signature / Usage

Install the SDK with the LiteRT-LM and NVIDIA nightly packages in a fresh Python 3.11+ virtual environment:

```bash
pip install --pre google-antigravity litert-lm-nightly ai-edge-litert-sdk-nvidia-nightly
```

Import the unified `gemma-4-26B-A4B-it.litertlm` checkpoint (text, vision, and MTP):

```bash
litert-lm import \
  --from-huggingface-repo=litert-community/gemma-4-26B-A4B-it-litert-lm \
  gemma-4-26B-A4B-it.litertlm \
  gemma4-26b
```

Configure the agent with the `npu` backend and, optionally, Multi-Token Prediction (MTP) speculative decoding:

```python
import os

from google.antigravity import LiteRTAgentConfig

config = LiteRTAgentConfig(
    model_path=os.path.expanduser(
        "~/.litert-lm/models/gemma4-26b/model.litertlm"
    ),
    backend="npu",  # NVIDIA TensorRT-RTX
    enable_speculative_decoding=True,  # Optional: enable MTP speculative decoding
)
```

Pass `config` to `Agent(config)` as in [local-models-litert.md](./local-models-litert.md).

## Options / Props

| Requirement | Details |
| --- | --- |
| Operating system | Linux (`x86_64`) or Windows 11 (`x64`) |
| GPU | NVIDIA RTX 30 series or newer, 16 GB VRAM minimum |
| Driver | An NVIDIA GPU driver that meets the TensorRT-RTX prerequisites; run `nvidia-smi` to check the GPU model and driver version |
| Python | 3.11 or later, in a clean environment |
| SDK | `google-antigravity` 0.1.24 or later |
| Packages | `litert-lm-nightly` and `ai-edge-litert-sdk-nvidia-nightly` |
| Checkpoint | `gemma-4-26B-A4B-it.litertlm` (16.9 GB download), not `gemma-4-26B-A4B-it-gpu.litertlm` |

| Setting | Value | Effect |
| --- | --- | --- |
| `backend` | `"npu"` or `LiteRTBackend.NPU` | Selects TensorRT-RTX. The default `LiteRTBackend.GPU` doesn't use it. |
| `enable_speculative_decoding` | `True` (default `False`) | Enables MTP speculative decoding. |
| `cache_dir` | — | Doesn't redirect the TensorRT-RTX engine caches, which are stored next to `model_path`. |

## Notes

- `litert-lm-nightly` shares module paths with the stable `litert-lm` release. Use a fresh virtual environment, or uninstall `litert-lm`, `litert-lm-api`, and `litert-lm-builder` first, to avoid package collisions.
- `--pre` applies to every package on the command line and the nightly builds change daily, so record the installed versions (for example, with `pip freeze`) if you need to reproduce an environment.
- If you previously imported `gemma-4-26B-A4B-it-gpu.litertlm` under the `gemma4-26b` alias, pass `gemma-4-26B-A4B-it.litertlm` explicitly as shown, or choose a separate local alias, so you don't reuse the GPU-only checkpoint. The `-gpu` file doesn't run on TensorRT-RTX.
- Performance reported by the docs: roughly 3x faster decode than the standard GPU backend (for example, on an RTX 5080), plus an additional 1.2x to 1.45x speedup with MTP. Benchmarks are on the model card (https://huggingface.co/litert-community/gemma-4-26B-A4B-it-litert-lm).
- On first load, which takes about a minute, LiteRT-LM compiles TensorRT-RTX engines for your GPU and caches them next to `model_path` in `litert_nvidia_tensorrt_aot_cache` and `litert_nvidia_dispatch_runtime_cache`. Later loads are much faster.
- The NVIDIA package also installs the TensorRT-RTX and CUDA runtime libraries from PyPI; you don't install the CUDA Toolkit or change `PATH` or `LD_LIBRARY_PATH`.
- In SDK v0.1.24 the startup check that warns about missing GPU acceleration is skipped for the `npu` backend (`google/antigravity/connections/local/litert_connection.py`, `_validate_hardware`), so check `nvidia-smi` yourself.
- Error `NVIDIA's dispatch library or driver was not found`: install `ai-edge-litert-sdk-nvidia-nightly` into the environment that runs LiteRT-LM, and confirm that `nvidia-smi` reports your GPU.
- Slow responses: run `nvidia-smi` while the model is loaded. If the LiteRT-LM process doesn't use several gigabytes of GPU memory, the model is running on the CPU.
- If you also use NVIDIA's TensorRT-RTX Python API on x64, install `tensorrt-rtx-cu12`, not `tensorrt-rtx`, which replaces the CUDA 12 build that LiteRT uses.
- The official pages describe the standard `gpu` backend differently: the Antigravity page says CUDA on Linux and Windows, while the LiteRT page says LiteRT's ML Drift GPU backend, WebGPU on Linux and Windows. Both select TensorRT-RTX with `npu`.
- This page covers the Antigravity SDK setting only; the nvidia-cuda skill covers the underlying GPU stack.
- Source: https://antigravity.google/docs/sdk/local-models (pinned to google-antigravity v0.1.24, retrieved 2026-12-23)
- Source: https://developers.google.com/edge/litert/next/nvidia (driver, download size, first-load time, and troubleshooting; retrieved 2026-12-23)

## Related

- [local-models-litert.md](./local-models-litert.md)
- [reference-agent-configs.md](./reference-agent-configs.md)
- [config-presets.md](./config-presets.md)
