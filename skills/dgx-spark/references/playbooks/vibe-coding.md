# Vibe Coding in VS Code

Configure DGX Spark as a local or remote coding assistant for VS Code (code completion, chat and edits) using Ollama with GPT-OSS 120B and the Continue.dev extension.

## Signature / Usage

Install Ollama, then pull the model:

Adapted (not in the official docs): the official one-liner pipes the installer to a shell; split into download, inspect, run.

```bash
curl -fsSL https://ollama.com/install.sh -o install.sh
less install.sh
sh install.sh
```

```bash
ollama pull gpt-oss:120b
```

Optional remote access from a workstation: edit the Ollama service on the DGX Spark:

```bash
sudo systemctl edit ollama
```

Adapted (not in the official docs): the source also sets `Environment="OLLAMA_ORIGINS=*"`, which allows every web origin; the line was removed (see Notes).

```ini
[Service]
Environment="OLLAMA_HOST=0.0.0.0:11434"
```

Restrict port 11434 to the workstation before restarting the service:

Adapted (not in the official docs): the source opens the port to any client (`sudo ufw allow 11434/tcp`) only "if using a firewall", after the restart; here the rule is limited to the workstation and comes first.

```bash
sudo ufw allow from WORKSTATION_IP to any port 11434 proto tcp
sudo ufw status
```

The rule has no effect while `ufw` is inactive: before exposing the API, make sure a firewall is active (allow SSH first) or use a network where only the workstation can reach the port.

Reload and restart the service, then verify from the workstation:

```bash
sudo systemctl daemon-reload
sudo systemctl restart ollama
```

```bash
curl -v http://YOUR_HARDWARE_IP:11434/api/version
```

Install the VS Code package downloaded for your architecture, then install the **Continue** extension (by Continue.dev) from the Marketplace:

```bash
sudo dpkg -i DOWNLOADED_PACKAGE_NAME
```

Local use: in Continue, choose **Ollama** as the provider and **Autodetect** as the model. Remote use: on the workstation, replace Continue's `config.yaml` (gear icon > **Models** > gear icon next to the **Chat** dropdown):

```yaml
name: Config
version: 1.0.0
schema: v1

assistants:
  - name: default
    model: OllamaRemote

models:
  - name: OllamaRemote
    provider: ollama
    model: gpt-oss:120b
    apiBase: http://YOUR_HARDWARE_IP:11434
    title: gpt-oss:120b
    roles:
      - chat
      - edit
      - autocomplete
```

## Options / Props

| Item | Value |
| --- | --- |
| Hardware | DGX Spark, DGX OS (Linux), 64 GB or 128 GB unified memory |
| `gpt-oss:120b` | Default model; 128 GB unified memory recommended |
| `gpt-oss:20b` | Smaller model for lightweight usage |
| Port 11434 | Ollama API |

## Notes

- Requires Ollama, VS Code, the Continue extension, internet access for model downloads and `sudo`.
- `OLLAMA_HOST=0.0.0.0:11434` exposes the Ollama API to the network; use a trusted network only. Ollama allows cross-origin requests from `127.0.0.1` and `0.0.0.0` by default and `OLLAMA_ORIGINS` adds origins: set it to specific origins only if a browser-based client needs it (https://github.com/ollama/ollama/blob/main/docs/faq.mdx, retrieved 2026-12-26). The source's troubleshooting table also uses `OLLAMA_ORIGINS=*`.
- If Continue cannot connect over the network, check `ss -tuln | grep 11434` shows a listener on `*:11434` and the `ufw` rule.
- If memory use is too high, stop other models or containers (check with `nvidia-smi`) or use `gpt-oss:20b`.
- Cleanup: `sudo systemctl stop ollama`, remove the overrides under `/etc/systemd/system/ollama.service.d/` and the Continue `config.yaml` entries.
- Estimated time 30 minutes (longer on first run); risk Low.
- Adapted from the official docs: the install one-liner (`curl | sh`) was split into download, inspect, and run steps; `OLLAMA_ORIGINS=*` was removed from the service override; the firewall rule was limited to `WORKSTATION_IP`, moved before the restart and followed by `sudo ufw status`.
- Source: https://github.com/NVIDIA/dgx-spark-playbooks/blob/c2de3ce/nvidia/playbook-vibe-coding/README.md (commit c2de3ce, 2026-12-18; README Last Updated 07/31/2026)

## Related

- [Ollama](./ollama.md)
- [VS Code](./vscode.md)
- [CLI Coding Agent](./cli-coding-agent.md)
