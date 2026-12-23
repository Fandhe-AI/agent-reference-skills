# TRT-LLM for Inference

Install and serve LLMs with TensorRT-LLM on DGX Spark, single-node or multi-node, exposing an OpenAI-compatible API with optional Open WebUI integration.

## Signature / Usage

```bash
export HF_TOKEN="<YOUR_HUGGINGFACE_TOKEN>"
export MODEL_HANDLE="nvidia/Llama-3.1-8B-Instruct-FP4"
export TRTLLM_IMAGE="nvcr.io/nvidia/tensorrt-llm/release:1.3.0rc13"

mkdir -p "$HOME/.cache/huggingface"
```

Validate the installation with a single prompt.

Adapted (not in the official docs): `-e HF_TOKEN` passes the exported value without putting the token on the command line, here and in the server command.

```bash
docker run --rm -it \
  --gpus all \
  --ipc host \
  --ulimit memlock=-1 \
  --ulimit stack=67108864 \
  -e MODEL_HANDLE="$MODEL_HANDLE" \
  -e HF_TOKEN \
  -v "$HOME/.cache/huggingface:/root/.cache/huggingface" \
  "$TRTLLM_IMAGE" \
  bash -c '
    hf download "$MODEL_HANDLE" &&
    python examples/llm-api/quickstart_advanced.py \
      --model_dir "$MODEL_HANDLE" \
      --prompt "Paris is great because" \
      --max_tokens 64
  '
```

Serve an OpenAI-compatible API (Llama 3.1 8B default path):

```bash
export MODEL_HANDLE="nvidia/Llama-3.1-8B-Instruct-FP4"

docker run --name trtllm-server --rm -it \
  --gpus all \
  --ipc host \
  --network host \
  --ulimit memlock=-1 \
  --ulimit stack=67108864 \
  -e MODEL_HANDLE="$MODEL_HANDLE" \
  -e HF_TOKEN \
  -v "$HOME/.cache/huggingface:/root/.cache/huggingface" \
  "$TRTLLM_IMAGE" \
  bash -c '
    hf download "$MODEL_HANDLE" &&
    cat > /tmp/extra-llm-api-config.yml <<EOF
print_iter_log: false
kv_cache_config:
  dtype: "auto"
  free_gpu_memory_fraction: 0.9
cuda_graph_config:
  enable_padding: true
disable_overlap_scheduler: true
EOF
    trtllm-serve "$MODEL_HANDLE" \
      --host 0.0.0.0 \
      --port 8355 \
      --max_batch_size 64 \
      --trust_remote_code \
      --extra_llm_api_options /tmp/extra-llm-api-config.yml
  '
```

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| Nemotron-3 (30B, 120B) / Llama 3.1/3.3 (8B-70B) / Qwen3 (8B-235B) / Phi-4 / GPT-OSS (20B, 120B) | models | validated starting points, BF16/FP8/NVFP4/MXFP4 quantizations |

## Notes

- The server runs with `--network host`; use it only on a trusted network
- Requires the NVIDIA driver, Docker with NVIDIA Container Toolkit, and a Hugging Face token for gated or private models
- TCP port 8355 serves the OpenAI-compatible API
- Multi-node serving uses an OpenMPI hostfile with a container on every node and container tag `1.3.0rc5` (single node uses `1.3.0rc13`)
- Adapted from the official docs: the token value was dropped from `docker run`: `-e HF_TOKEN` alone passes the exported variable through.
- Source: https://github.com/NVIDIA/dgx-spark-playbooks/blob/c2de3ce/nvidia/playbook-trt-llm/README.md (commit c2de3ce, 2026-12-18)

## Related

- [vLLM for Inference](./vllm.md)
- [Speculative Decoding](./speculative-decoding.md)
- [Nemotron Model Family](./nemotron.md)
