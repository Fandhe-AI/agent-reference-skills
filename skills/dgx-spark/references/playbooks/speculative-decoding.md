# Speculative Decoding

Accelerate LLM inference on DGX Spark with TensorRT-LLM speculative decoding, using EAGLE-3 (built-in drafting head) or Draft-Target (separate draft model) methods.

## Signature / Usage

```bash
export HF_TOKEN="<YOUR_HUGGINGFACE_TOKEN>"
export TRTLLM_IMAGE="nvcr.io/nvidia/tensorrt-llm/release:1.3.0rc12"

mkdir -p "$HOME/.cache/huggingface"
```

EAGLE-3 with GPT-OSS-120B.

Adapted (not in the official docs): `-e HF_TOKEN` passes the exported value without putting the token on the command line.

```bash
docker run \
  -e HF_TOKEN \
  -v "$HOME/.cache/huggingface/:/root/.cache/huggingface/" \
  --rm -it --ulimit memlock=-1 --ulimit stack=67108864 \
  --gpus=all --ipc=host --network host \
  "$TRTLLM_IMAGE" \
  bash -c '
    hf download openai/gpt-oss-120b && \
    hf download nvidia/gpt-oss-120b-Eagle3-long-context \
        --local-dir /opt/gpt-oss-120b-Eagle3/ && \
    cat > /tmp/extra-llm-api-config.yml <<EOF
enable_attention_dp: false
disable_overlap_scheduler: false
enable_autotuner: false
cuda_graph_config:
    max_batch_size: 1
speculative_config:
    decoding_type: Eagle
    max_draft_len: 5
    speculative_model_dir: /opt/gpt-oss-120b-Eagle3/

kv_cache_config:
    free_gpu_memory_fraction: 0.9
    enable_block_reuse: false
EOF
    export TIKTOKEN_ENCODINGS_BASE="/tmp/harmony-reqs" && \
    mkdir -p $TIKTOKEN_ENCODINGS_BASE && \
    wget -P $TIKTOKEN_ENCODINGS_BASE https://openaipublic.blob.core.windows.net/encodings/o200k_base.tiktoken && \
    wget -P $TIKTOKEN_ENCODINGS_BASE https://openaipublic.blob.core.windows.net/encodings/cl100k_base.tiktoken
    trtllm-serve openai/gpt-oss-120b \
      --backend pytorch --tp_size 1 \
      --max_batch_size 1 \
      --extra_llm_api_options /tmp/extra-llm-api-config.yml'
```

```bash
curl -X POST http://localhost:8000/v1/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "openai/gpt-oss-120b",
    "prompt": "Solve the following problem step by step. If a train travels 180 km in 3 hours, and then slows down by 20% for the next 2 hours, what is the total distance traveled? Show all intermediate calculations and provide a final numeric answer.",
    "max_tokens": 300,
    "temperature": 0.7
  }'
```

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| GPT-OSS-120B (EAGLE-3) | model | integrated drafting head |
| Qwen3-235B-A22B (EAGLE-3) | model | dual-Spark deployment |
| Llama-3.3-70B + Llama-3.1-8B draft (Draft-Target) | model | separate target/draft models |

## Notes

- The container runs with `--network host`, so the API is reachable on every interface; use it only on a trusted network
- Dual-Spark setup requires completing the Connect Two Sparks playbook first and uses `mpirun` with TP=2
- Requires HuggingFace token and Docker with GPU support
- Adapted from the official docs: the token value was dropped from `docker run`: `-e HF_TOKEN` alone passes the exported variable through.
- Source: https://github.com/NVIDIA/dgx-spark-playbooks/blob/c2de3ce/nvidia/playbook-speculative-decoding/README.md (commit c2de3ce, 2026-12-18)

## Related

- [vLLM for Inference](./vllm.md)
- [TRT-LLM for Inference](./trt-llm.md)
- [Connect Two Sparks](./connect-two-sparks.md)
