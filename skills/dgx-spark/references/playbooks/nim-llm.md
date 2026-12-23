# NIM on Spark

Deploy an NVIDIA NIM microservice for fast, reliable LLM serving on DGX Spark using a containerized inference service with GPU acceleration.

## Signature / Usage

```bash
export NGC_API_KEY="<YOUR_NGC_API_KEY>"
echo "$NGC_API_KEY" | docker login nvcr.io --username '$oauthtoken' --password-stdin
```

Adapted (not in the official docs): the README makes both directories world-writable with `chmod -R a+w`; they stay writable by your own user only, and the container runs as that user (`-u $(id -u):0`, the option in the NIM LLM configuration guide).

```bash
export CONTAINER_NAME="nim-llm-demo"
export IMG_NAME="nvcr.io/nim/nvidia/nemotron-3.5-lightning-30b-a3b:latest"
export MODEL_ID="nvidia/nemotron-3.5-lightning-30b-a3b"
export LOCAL_NIM_CACHE=~/.cache/nim
export LOCAL_NIM_WORKSPACE=~/.local/share/nim/workspace
mkdir -p "$LOCAL_NIM_WORKSPACE"
chmod -R u+rwX,go-w "$LOCAL_NIM_WORKSPACE"
mkdir -p "$LOCAL_NIM_CACHE"
chmod -R u+rwX,go-w "$LOCAL_NIM_CACHE"
```

Adapted (not in the official docs): shell variables are double-quoted in the commands on this page, and `-e NGC_API_KEY` passes the exported value without putting the key on the command line. The test request uses `localhost` instead of `0.0.0.0`.

```bash
docker run -it --rm --name="$CONTAINER_NAME" \
  --gpus all \
  -u "$(id -u):0" \
  --shm-size=16GB \
  -e NGC_API_KEY \
  -e NIM_MODEL_NAME="$MODEL_ID" \
  -e NIM_SERVED_MODEL_NAME="$MODEL_ID" \
  -e NIM_PASSTHROUGH_ARGS="--reasoning-parser nemotron_v3" \
  -v "$LOCAL_NIM_CACHE:/opt/nim/.cache" \
  -v "$LOCAL_NIM_WORKSPACE:/opt/nim/workspace" \
  -p 8000:8000 \
  "$IMG_NAME"
```

```bash
curl -X 'POST' \
    'http://localhost:8000/v1/chat/completions' \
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
- Adapted from the official docs: `chmod -R a+w` on the cache and workspace was replaced with owner-only write access, and `-u $(id -u):0` was added to `docker run`. With `-u`, group `0` is required, because the container's writable directories are group-owned by GID 0 (https://docs.nvidia.com/nim/large-language-models/2.1.8/get-started/configuration.md). If a cache from an earlier run is owned by another user, change its owner to your user first
- The endpoint is published on port `8000` of every interface; use it only on a trusted network
- Adapted from the official docs: shell variables in the commands were double-quoted to prevent word splitting and globbing, and the key value was dropped from `docker run`: `-e NGC_API_KEY` alone passes the exported variable through. The test request was sent to `0.0.0.0`, which is a bind address, and now uses `localhost`.
- Source: https://github.com/NVIDIA/dgx-spark-playbooks/blob/c2de3ce/nvidia/playbook-nim-llm/README.md (commit c2de3ce, 2026-12-18)

## Related

- [vLLM for Inference](./vllm.md)
- [Nemotron Model Family](./nemotron.md)
