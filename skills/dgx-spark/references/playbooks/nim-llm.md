# NIM on Spark

Deploy an NVIDIA NIM microservice for fast, reliable LLM serving on DGX Spark using a containerized inference service with GPU acceleration.

## Signature / Usage

```bash
export NGC_API_KEY="<YOUR_NGC_API_KEY>"
echo "$NGC_API_KEY" | docker login nvcr.io --username '$oauthtoken' --password-stdin
```

```bash
export CONTAINER_NAME="nim-llm-demo"
export IMG_NAME="nvcr.io/nim/nvidia/nemotron-3.5-lightning-30b-a3b:latest"
export MODEL_ID="nvidia/nemotron-3.5-lightning-30b-a3b"
export LOCAL_NIM_CACHE=~/.cache/nim
export LOCAL_NIM_WORKSPACE=~/.local/share/nim/workspace
mkdir -p "$LOCAL_NIM_WORKSPACE"
chmod -R a+w "$LOCAL_NIM_WORKSPACE"
mkdir -p "$LOCAL_NIM_CACHE"
chmod -R a+w "$LOCAL_NIM_CACHE"
```

```bash
docker run -it --rm --name=$CONTAINER_NAME \
  --gpus all \
  --shm-size=16GB \
  -e NGC_API_KEY=$NGC_API_KEY \
  -e NIM_MODEL_NAME=$MODEL_ID \
  -e NIM_SERVED_MODEL_NAME=$MODEL_ID \
  -e NIM_PASSTHROUGH_ARGS="--reasoning-parser nemotron_v3" \
  -v "$LOCAL_NIM_CACHE:/opt/nim/.cache" \
  -v "$LOCAL_NIM_WORKSPACE:/opt/nim/workspace" \
  -p 8000:8000 \
  $IMG_NAME
```

```bash
curl -X 'POST' \
    'http://0.0.0.0:8000/v1/chat/completions' \
    -H 'accept: application/json' \
    -H 'Content-Type: application/json' \
    -d '{
      "model": "nvidia/nemotron-3.5-lightning-30b-a3b",
      "messages": [
        {
          "role":"user",
          "content":"Summarize GPU computing in one sentence."
        }
      ],
      "max_tokens": 128,
      "temperature": 0.0,
      "chat_template_kwargs": {"enable_thinking": false}
    }'
```

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| Nemotron 3.5 Lightning 30B A3B NIM | model | default image; a multi-platform container without a `-dgx-spark` variant that lists `NVIDIA-GB10` among verified GPUs |
| Llama / Qwen3 NIM (`-dgx-spark` variants) | model | alternative recipes |

## Notes

- Requires an NGC account with API key and Docker with NVIDIA Container Toolkit
- `--reasoning-parser nemotron_v3` is required to separate reasoning traces from the final answer
- Selecting the BF16 profile on DGX Spark needs a memory cap (`--gpu-memory-utilization 0.75` in `NIM_PASSTHROUGH_ARGS`); the NVFP4 and W4A16 profiles do not
- `:latest` is a floating tag; pin an explicit version tag for reproducible deployments. See the Nemotron 3.5 Lightning support matrix: https://docs.nvidia.com/nim/large-language-models/latest/reference/support-matrix.html#nemotron-3-5-lightning
- The endpoint is published on port `8000` of every interface; use it only on a trusted network
- Source: https://github.com/NVIDIA/dgx-spark-playbooks/blob/c2de3ce/nvidia/playbook-nim-llm/README.md (commit c2de3ce, 2026-12-18)

## Related

- [vLLM for Inference](./vllm.md)
- [Nemotron Model Family](./nemotron.md)
