# Quick Start

## Signature / Usage

```bash
# from source
git clone https://github.com/NVIDIA/cutlass.git
./setup.sh --cu12   # or --cu13

# via pip (stable wheel)
pip install nvidia-cutlass-dsl
# CUDA 13 libraries (not installed by default): pip install "nvidia-cutlass-dsl[cu13]"
# optional IKET tools (run-iket), Linux only: pip install "nvidia-cutlass-dsl[tools]"

pip install torch jupyter mypy==1.19.1
export PYTHONUNBUFFERED=1   # recommended for Jupyter notebook development
```

## Options / Props

| Requirement | Value |
| --- | --- |
| OS | Linux (x86_64 and aarch64) and Windows (x86_64 and ARM64) |
| Python | 3.10 – 3.14t, excluding Python 3.10 on Windows ARM64; the free-threaded `python3.14t` is experimental |
| CUDA Toolkit | 12.9 or 13.4 (Windows on ARM does not support CUDA 12) |
| Driver | Must match CUDA Toolkit; for CUDA 12.9, driver 575.51.03 or later |
| `nvidia-cutlass-dsl` package | With its CUDA libraries, provides everything needed to generate GPU kernels; IKET tools are optional (`[tools]` extra, Linux x86_64 / aarch64 only; omit on Windows) |

## Notes

- This quick start describes CUTLASS DSL 4.9 (previously 4.4; CUDA Toolkit 13.1 became 13.4).
- On Windows on ARM, install PyTorch following https://pytorch.org/get-started/additional-platforms/.
- Free-threaded Python: see [DSL Threading](./dsl-threading.md).
- Recommended companion packages for notebook-based development: `torch`, `jupyter`, `mypy==1.19.1`.
- Source: https://github.com/NVIDIA/cutlass/blob/v4.9.0/media/docs/pythonDSL/quick_start.rst (tag v4.9.0, retrieved 2026-12-10)

## Related

- [Overview](./overview.md)
- [Functionality](./functionality.md)
