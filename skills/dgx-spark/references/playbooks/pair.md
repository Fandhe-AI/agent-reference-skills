# Install and Use NVIDIA PAIR with llama.cpp

NVIDIA PAIR (Personal AI Router) 1.1.0 connects computers on a local network and exposes Ollama-compatible and OpenAI-compatible proxy endpoints, routing each independent inference request to one eligible system (llama.cpp, Ollama, LM Studio, or vLLM).

## Signature / Usage

Debian or Ubuntu, from the directory with the downloaded package (DGX Spark: `arm64`; replace `VERSION` and `ARCH` with the values in the filename):

```bash
sudo apt install "./NVPAIR-Setup-VERSION-ARCH.deb"
```

Terminal interface, for a headless system or SSH (quit the desktop application first):

```bash
nvpair --version
nvpair
```

Test through PAIR's llama.cpp proxy (default port 8080). `PAIR_BASE_URL` includes `/v1`:

```bash
PAIR_BASE_URL=http://127.0.0.1:8080/v1
curl "$PAIR_BASE_URL/models"
```

```bash
curl "$PAIR_BASE_URL/chat/completions" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "ggml-org/gemma-3-1b-it-GGUF:Q4_K_M",
    "messages": [
      {
        "role": "user",
        "content": "Tell me a short story about a dog who learns to skateboard."
      }
    ]
  }'
```

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| `--broker-path <path>` | flag | Use a PAIR service binary not beside the terminal-interface binary |
| `--log-level <level>` | flag | `debug`, `info`, `warn`, `error` (also `NVPAIR_LOG_LEVEL`) |
| `--appearance <mode>` | flag | `auto`, `light`, `dark` |
| `--version` | flag | Print terminal-interface component version |

Default ports:

| Service | Default port |
| --- | --- |
| Ollama-compatible proxy / engine behind PAIR | `11434` / `11435` and upward |
| LM Studio / OpenAI-compatible proxy / engine behind PAIR | `1234` / `1235` and upward |
| llama.cpp / OpenAI-compatible proxy / managed server behind PAIR | `8080` / `8081` |
| Cluster: mDNS discovery | `5353/udp` |
| Cluster: inventory / errors / workload / pairing / model list / engine control | `14318` / `14319` / `14320` / `14321` / `14322` / `14323` |

## Notes

- PAIR sends each request to one system; it does not combine GPU memory or split a model or request across systems
- Package filenames: `NVPAIR-Setup-1.1.0-arm64.deb` (DGX Spark / Debian-Ubuntu ARM64), `-amd64.deb`, `-arm64.exe` / `-x64.exe` (Windows), `-arm64.dmg` / `-x64.dmg` (macOS 13+)
- Endpoints accept loopback traffic only (`403` from another machine); install PAIR on the system running the client and use the URL shown under **Endpoints** (or **Jobs** tab in the terminal interface)
- Managed vLLM requires Linux with an NVIDIA GPU and a CUDA 13-capable driver, or Apple silicon with macOS 15 or later; choose a model (compatible Hugging Face model) when first enabling it, and PAIR waits for that selection before serving requests
- llama.cpp models come from Hugging Face (default) or ModelScope (public, ungated GGUF models: llama.cpp **Settings** → **Model download source** → **ModelScope** → **Apply**; a paired device uses its own source setting and needs PAIR 1.1.0 for remote catalog use)
- Model downloads queue per engine and can be cancelled from the download row (**Cancel download**)
- llama.cpp model IDs are `owner/repository:quantization` (for example `ggml-org/gemma-3-1b-it-GGUF:Q4_K_M`); use the exact ID from `/v1/models`. Keep managed llama.cpp in router mode; do not add `-m` or `-hf` arguments. Idle models sleep after five minutes
- Ollama's `/api/chat` works only on the Ollama endpoint; all four engines (llama.cpp, Ollama, LM Studio, vLLM) accept OpenAI-style `/v1/chat/completions`
- Pairing uses a six-digit short-lived PIN on a trusted local network. Run only one PAIR interface (desktop app or terminal interface) per system
- Terminal interface keys: tabs `1`-`5` (Nodes, Jobs, Service, Errors, Logs); on Nodes press `p` to pair, `a` to accept; Jobs `t` generates synthetic traffic; `q` quits and shuts down the PAIR service tree. Use `tmux` to keep it running after SSH disconnect
- Duration: about 10 minutes plus engine and model downloads; Risk: Low to medium. Last updated 11/18/2026
- Source: https://github.com/NVIDIA/dgx-spark-playbooks/blob/c2de3ce/nvidia/playbook-pair/README.md (commit c2de3ce, 2026-12-18)

## Related

- [llama.cpp](./llama-cpp.md)
- [Ollama](./ollama.md)
- [LM Studio](./lm-studio.md)
