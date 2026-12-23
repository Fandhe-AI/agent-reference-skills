# Run models with llama.cpp on DGX Spark

Build llama.cpp with CUDA support for the GB10 GPU and serve LLMs via an OpenAI-compatible API, demonstrated with Qwen3.6-35B-A3B and MTP speculative decoding.

## Signature / Usage

```bash
sudo apt update
sudo apt install -y git clang cmake libcurl4-openssl-dev libssl-dev
```

```bash
git clone https://github.com/ggml-org/llama.cpp ~/llama.cpp
cd ~/llama.cpp
```

```bash
cmake -B build -DGGML_NATIVE=ON -DGGML_CUDA=ON -DGGML_CURL=ON -DGGML_RPC=ON -DCMAKE_CUDA_ARCHITECTURES=121a-real
cmake --build build --config Release --target llama-server -j
```

Standard launch:

```bash
./build/bin/llama-server \
  -hf unsloth/Qwen3.6-35B-A3B-MTP-GGUF:UD-Q4_K_XL \
  --host 0.0.0.0 \
  --port 30000
```

Or launch with MTP speculative decoding (same port, so stop the standard server first):

```bash
./build/bin/llama-server \
  -hf unsloth/Qwen3.6-35B-A3B-MTP-GGUF:UD-Q4_K_XL \
  --host 0.0.0.0 \
  --port 30000 \
  --chat-template-kwargs '{"preserve_thinking": true}' \
  --spec-type draft-mtp \
  --spec-draft-n-max 3
```

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| unsloth/Qwen3.6-35B-A3B-MTP-GGUF:UD-Q4_K_XL | model | Q4_K_XL quantization used by the playbook |
| `--chat-template-kwargs` | JSON string | extra template parameters such as `preserve_thinking` |
| `--spec-type` | string | speculative decoding types (default none; most MTP models use `draft-mtp`) |
| `--spec-draft-n-max` | integer | tokens to draft (default 3) |
| `--n-gpu-layers` | integer | set explicitly only if the model is not running on the GPU |

## Notes

- Requires ~30GB free RAM for model and KV-cache, ~40GB free disk, CMake 3.14+, CUDA Toolkit
- Any GGUF-format checkpoint is compatible; duration 30 minutes plus ~35GB model download
- `--host 0.0.0.0` exposes the API on every interface; use it only on a trusted network
- Qwen3.6-35B-A3B is a thinking model: with a small `max_tokens` the reply can finish while still reasoning, leaving `message.content` empty with `finish_reason: "length"` and the text in `message.reasoning_content`. Increase `max_tokens` (the playbook uses 2048)
- Source: https://github.com/NVIDIA/dgx-spark-playbooks/blob/c2de3ce/nvidia/playbook-llama-cpp/README.md (commit c2de3ce, 2026-12-18)

## Related

- [vLLM for Inference](./vllm.md)
- [Speculative Decoding](./speculative-decoding.md)
