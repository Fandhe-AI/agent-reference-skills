# cuTile Kernels

Run cuTile kernel benchmarks, a Flash Multi-Head Attention (FMHA) build tutorial, and LLM inference on DGX Spark (sm_121) and B300 (sm_103) using NVIDIA's cuTile Python DSL.

## Signature / Usage

Clone TileGym on the host:

```bash
mkdir -p ~/TileGym
git clone https://github.com/NVIDIA/TileGym ~/TileGym
cd ~/TileGym
git checkout v1.3.0
```

```bash
docker pull nvcr.io/nvidia/cuda:13.2.0-devel-ubuntu22.04
```

Launch an interactive session with GPU access and the repository mounted; run the remaining commands inside this container, not on the host:

```bash
docker run --gpus all -it --rm \
  -v ~/TileGym:/workspace/TileGym \
  nvcr.io/nvidia/cuda:13.2.0-devel-ubuntu22.04 \
  /bin/bash
```

Prepare the container for installing TileGym:

```bash
apt-get update && apt-get install -y --no-install-recommends \
    python3-pip python3-dev python-is-python3 \
    git wget curl build-essential nsight-systems-2025.1.3
update-alternatives --install /usr/bin/nsys nsys /opt/nvidia/nsight-systems/2025.1.3/bin/nsys 100 && hash -r
python -m pip install --upgrade pip setuptools wheel

pip install --no-cache-dir --pre "torch==2.9.1" --index-url https://download.pytorch.org/whl/cu130

pip install --no-cache-dir --no-deps accelerate==1.13.0 && \
    pip install --no-cache-dir sentencepiece protobuf
```

Install TileGym inside the container:

```bash
cd /workspace/TileGym
pip install .
```

Run individual kernel benchmarks:

```bash
cd tests/benchmark/

## Flash Multi-Head Attention
python bench_fused_attention.py

## Matrix Multiplication
python bench_matrix_multiplication.py

## RMSNorm
python bench_rmsnorm.py

## RoPE
python bench_rope.py

## SwiGLU
python bench_swiglu.py
```

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| Qwen2-7B | model | batch size 16, 50 output tokens |
| DeepSeek-V2-Lite-Chat | model | batch size 1, 100 output tokens |
| FMHA / MLA / MatMul / RMSNorm / RoPE / SwiGLU / Softmax | kernels | supported cuTile benchmark kernels |

## Notes

- Requires Docker with GPU support, CUDA Toolkit 13.x (provided by the container), at least 16 GB GPU memory for LLM inference, and 50 GB of storage for model downloads
- End-to-end inference (Qwen2-7B, DeepSeek-V2-Lite) is a separate path: mount the Hugging Face cache too, export `HF_TOKEN` inside the container, then run `./bench_qwen.sh` or `./bench_deepseek.sh` from `/workspace/TileGym/modeling/transformers`
- `--rm` removes the container on exit, including the installed packages; only `/workspace/TileGym` (mounted from `~/TileGym`) persists on the host
- Same cuTile code compiles for both DGX Spark and B300 architectures
- Source: https://github.com/NVIDIA/dgx-spark-playbooks/blob/c2de3ce/nvidia/playbook-cutile-kernels/README.md (commit c2de3ce, 2026-12-18)

## Related

- [vLLM for Inference](./vllm.md)
- [Speculative Decoding](./speculative-decoding.md)
