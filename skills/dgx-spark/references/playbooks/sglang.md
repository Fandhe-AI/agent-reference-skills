# SGLang for Inference

Deploy SGLang, a fast serving framework for LLMs and vision-language models, on DGX Spark for text generation, chat completion, and VLM tasks.

## Signature / Usage

```bash
export HF_TOKEN=""
export MODEL_HANDLE="Qwen/Qwen3-8B"
export MAX_MODEL_LEN=8192
export SGLANG_IMAGE="lmsysorg/sglang:latest-cu130"
export SGLANG_CUDA_DEVICE="0"
docker pull "$SGLANG_IMAGE"
```

Adapted (not in the official docs): shell variables are double-quoted in the commands on this page, and `-e HF_TOKEN` passes the exported value without putting the token on the command line.

```bash
docker run -d \
  --name sglang-server \
  --gpus all \
  -e CUDA_VISIBLE_DEVICES="${SGLANG_CUDA_DEVICE:-0}" \
  --ipc host \
  --cap-add SYS_NICE \
  --ulimit memlock=-1 \
  --ulimit stack=67108864 \
  -p 30000:30000 \
  -e HF_TOKEN \
  -v "$HOME/.cache/huggingface/hub:/root/.cache/huggingface/hub" \
  -v "$HOME/.cache/sglang:/root/.cache/sglang" \
  "$SGLANG_IMAGE" \
  sglang serve --model-path "$MODEL_HANDLE" \
    --host 0.0.0.0 \
    --port 30000 \
    --context-length "$MAX_MODEL_LEN" \
    --mem-fraction-static 0.85 \
    --attention-backend flashinfer \
    --enable-cache-report \
    --enable-metrics \
    --trust-remote-code
```

```bash
curl --fail-with-body -sS http://localhost:30000/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "'"$MODEL_HANDLE"'",
    "messages": [{"role": "user", "content": "Explain quantum computing in simple terms."}],
    "max_tokens": 2048
  }'
```

Stop the server:

```bash
docker stop sglang-server
docker rm sglang-server
```

Offline inference without an HTTP server runs inside the SGLang container; stop the server first, clone the playbook repository, and run from the playbook root (the directory containing `assets/`):

```bash
git clone https://github.com/NVIDIA/dgx-spark-playbooks
cd dgx-spark-playbooks/nvidia/playbook-sglang
```

```bash
docker run --rm \
  --gpus all \
  -e CUDA_VISIBLE_DEVICES="${SGLANG_CUDA_DEVICE:-0}" \
  --ipc host \
  --cap-add SYS_NICE \
  --ulimit memlock=-1 \
  --ulimit stack=67108864 \
  -e HF_TOKEN \
  -v "$HOME/.cache/huggingface/hub:/root/.cache/huggingface/hub" \
  -v "$HOME/.cache/sglang:/root/.cache/sglang" \
  -v "$PWD/assets:/playbook-assets:ro" \
  "$SGLANG_IMAGE" \
  python3 /playbook-assets/offline-inference.py --model "$MODEL_HANDLE"
```

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| `MODEL_HANDLE` | env | Hugging Face handle; default `Qwen/Qwen3-8B` |
| `MAX_MODEL_LEN` | env | maximum context length (prompt and output) |
| `SGLANG_CUDA_DEVICE` | env | GPU exposed to SGLang through `CUDA_VISIBLE_DEVICES` (default `0`) |
| `--enable-metrics` | flag | enables server metrics |
| `~/.cache/sglang` | volume | kernel-tuning cache kept across runs |

## Notes

- Requires Blackwell GPU, Docker Engine, NVIDIA Container Toolkit, and at least 80 GB of free disk space for the default model (image about 56 GB, `Qwen/Qwen3-8B` about 16 GB of weights)
- `--host 0.0.0.0` with a published port exposes the API on every interface; use it only on a trusted network
- The playbook also has DGX Station and Windows (WSL) specific steps, which are not reproduced here
- Adapted from the official docs: shell variables in the commands were double-quoted to prevent word splitting and globbing, and the token value was dropped from `docker run`: `-e HF_TOKEN` alone passes the exported variable through.
- Source: https://github.com/NVIDIA/dgx-spark-playbooks/blob/c2de3ce/nvidia/playbook-sglang/README.md (commit c2de3ce, 2026-12-18)

## Related

- [vLLM for Inference](./vllm.md)
- [TRT-LLM for Inference](./trt-llm.md)
- [Live VLM WebUI](./live-vlm-webui.md)
