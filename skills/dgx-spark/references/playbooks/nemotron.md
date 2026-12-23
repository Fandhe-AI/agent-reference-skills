# Nemotron Model Family on DGX Spark

Deploy the Nemotron 3 model family (Nano Omni or Super) on a single DGX Spark as an OpenAI-compatible inference endpoint, via vLLM or TensorRT-LLM.

## Signature / Usage

Nemotron 3 Nano Omni with vLLM (set `WEIGHTS` to the downloaded weights directory):

```bash
docker pull vllm/vllm-openai:v0.20.0
```

```bash
WEIGHTS=/path/to/nemotron-3-nano-omni-weights

docker run --rm -it \
  --gpus all \
  --ipc=host -p 8000:8000 \
  --shm-size=16g \
  --name vllm-nemotron-omni \
  -v "${WEIGHTS}:/model:ro" \
  --entrypoint /bin/bash \
  vllm/vllm-openai:v0.20.0 -c  \
  "pip install vllm[audio] && vllm serve /model \
  --served-model-name=nemotron_3_nano_omni \
  --max-num-seqs 8 \
  --max-model-len 131072 \
  --port 8000 \
  --trust-remote-code \
  --gpu-memory-utilization 0.8 \
  --limit-mm-per-prompt '{\"video\": 1, \"image\": 1, \"audio\": 1}' \
  --media-io-kwargs '{\"video\": {\"fps\": 2,  \"num_frames\": 256}}' \
  --allowed-local-media-path=/ \
  --enable-prefix-caching \
  --max-num-batched-tokens 32768 \
  --reasoning-parser nemotron_v3 \
  --enable-auto-tool-choice \
  --tool-call-parser qwen3_coder"
```

```bash
curl -sS http://localhost:8000/v1/models | python3 -m json.tool
```

```bash
curl http://localhost:8000/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "nemotron_3_nano_omni",
    "messages": [{"role": "user", "content": "New York is a great city because..."}],
    "max_tokens": 100
  }'
```

## Options / Props

| Model | Serving Engine | Container | Port |
| --- | --- | --- | --- |
| Nemotron-3-Nano Omni | vLLM | vllm/vllm-openai:v0.20.0 | 8000 |
| Nemotron-3-Super (NVFP4) | vLLM | vllm/vllm-openai:cu130-nightly | 8000 |
| Nemotron-3-Super (NVFP4) | TensorRT-LLM | nvcr.io/nvidia/tensorrt-llm/release:1.3.0rc9 | 8123 |

## Notes

- The server publishes port `8000` on every interface; use it only on a trusted network
- `--allowed-local-media-path=/` lets API clients reference any file path inside the container, not on the host; the only host directory mounted here is `WEIGHTS`, read-only. Omit the option if you do not send local media files, or mount a dedicated media directory and set the option to it
- Nemotron-3-Super uses LatentMoE, MTP, and Mamba-2 hybrid architecture; requires reasoning parser mount
- Requires HF_TOKEN for gated models; adjust `--gpu-memory-utilization`/context length if OOM
- Requires NVIDIA Container Toolkit and Docker with GPU access
- Source: https://github.com/NVIDIA/dgx-spark-playbooks/blob/c2de3ce/nvidia/playbook-nemotron/README.md (commit c2de3ce, 2026-12-18)

## Related

- [vLLM for Inference](./vllm.md)
- [TRT-LLM for Inference](./trt-llm.md)
- [NIM on Spark](./nim-llm.md)
