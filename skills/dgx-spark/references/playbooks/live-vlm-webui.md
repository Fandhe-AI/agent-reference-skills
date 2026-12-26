# Live VLM WebUI

Stream webcam video via WebRTC to a Vision Language Model served by a local backend (this playbook uses Ollama; vLLM, SGLang, NVIDIA NIM and compatible cloud APIs are also supported) and see the responses, inference latency and system utilization in a browser.

## Signature / Usage

Install and check Ollama:

Adapted (not in the official docs): the official one-liner pipes the installer to a shell; split into download, inspect, run.

```bash
curl -fsSL https://ollama.com/install.sh -o install.sh
less install.sh
sh install.sh
ollama --version
```

```bash
sudo systemctl enable --now ollama
curl http://localhost:11434/v1/models
```

Download the validated default model:

```bash
ollama pull gemma3:4b
curl http://localhost:11434/v1/models
```

Install and start Live VLM WebUI:

```bash
sudo apt update
sudo apt install -y pipx
pipx ensurepath
source ~/.bashrc
pipx install live-vlm-webui
```

```bash
command -v live-vlm-webui
```

Run `live-vlm-webui` (keep the terminal open; it serves HTTPS on port 8090 with a self-signed certificate). In another terminal, find the address and open `https://<HARDWARE_IP>:8090` in the browser:

```bash
hostname -I | awk '{print $1}'
```

In **VLM API Configuration**, set **API Base URL** to `http://localhost:11434/v1`, refresh the model list and select `gemma3:4b`.

## Options / Props

| Item | Value |
| --- | --- |
| Hardware | DGX Spark, DGX OS (Linux), 64 GB or 128 GB unified memory |
| `gemma3:4b` | Validated default vision model for this workflow (Ollama backend) |
| Port 8090 | HTTPS port of the web UI |
| **Frame Interval** | Set to 60 for less frequent analysis |
| **Max Tokens** | Leave at the default for the first test |

## Notes

- Requires a webcam available to the browser, Python 3.10 or later, a Chromium-based browser or Firefox, and direct network connectivity to the hardware platform (WebRTC does not work through an SSH TCP tunnel; analysis fails with `InvalidStateError`).
- The web UI is served on the network at port 8090: use it on a trusted network and limit access to the browser machine with your firewall. `hostname -I` can list several addresses; pick the one the browser can reach.
- Accept the self-signed certificate exception only after confirming that the address belongs to your hardware platform.
- A model that appears in the list but fails with HTTP 500 and `unknown model architecture: 'mllama'` cannot be loaded by the installed Ollama runner: switch to a compatible vision model such as `gemma3:4b`.
- To compare another model, pick one from the Live VLM WebUI list of vision-language models or Ollama's vision models, check that it fits in memory, run `ollama pull <MODEL_NAME>`, then restart the analysis.
- Stop with `Ctrl+C`; uninstall with `pipx uninstall live-vlm-webui` (keeps Ollama and models; `ollama rm <MODEL_NAME>` removes a model).
- Estimated time 30 minutes (longer on first run); risk Low (port 8090 must be reachable from the browser).
- Adapted from the official docs: the Ollama install one-liner (`curl | sh`) was split into download, inspect, and run steps.
- Source: https://github.com/NVIDIA/dgx-spark-playbooks/blob/c2de3ce/nvidia/playbook-live-vlm-webui/README.md (commit c2de3ce, 2026-12-18; README Last Updated 10/22/2026)
- The 10/22/2026 README update added 64 GB DGX Spark and changed the default model to `gemma3:4b`.

## Related

- [Ollama](./ollama.md)
- [vLLM for Inference](./vllm.md)
- [SGLang for Inference](./sglang.md)
