# OpenClaw

Install OpenClaw, a local-first AI agent that remembers conversations and runs continuously, backed by a vLLM-served Qwen3.6-35B model on DGX Spark.

## Signature / Usage

Adapted (not in the official docs): the official one-liner pipes the installer to a shell; split into download, inspect, run.

```bash
curl -fsSL https://openclaw.ai/install.sh -o install.sh
less install.sh
bash install.sh
```

The installer normally starts onboarding; if it returns to the shell without it, run `openclaw onboard`. Choose **Skip for now** for the model provider. Start the model server (vLLM playbook), check it, then register it in `~/.openclaw/openclaw.json`:

```bash
curl http://localhost:8000/v1/models
```

```json
"models": {
  "mode": "merge",
  "providers": {
    "vllm": {
      "baseUrl": "http://localhost:8000/v1",
      "apiKey": "vllm",
      "api": "openai-responses",
      "models": [
        {
          "id": "nvidia/Qwen3.6-35B-A3B-NVFP4",
          "name": "nvidia/Qwen3.6-35B-A3B-NVFP4",
          "reasoning": true,
          "input": ["text"],
          "cost": {
            "input": 0,
            "output": 0,
            "cacheRead": 0,
            "cacheWrite": 0
          },
          "contextWindow": 262144,
          "maxTokens": 8192
        }
      ]
    }
  }
}
```

Select the model, restart the Gateway, and open the Control UI:

```bash
openclaw models set vllm/nvidia/Qwen3.6-35B-A3B-NVFP4
```

```bash
openclaw gateway restart
openclaw dashboard --no-open
```

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| nvidia/Qwen3.6-35B-A3B-NVFP4 | model | agent-ready quantized model, 262,144 token context |

## Notes

- Requires GPU memory sufficient for chosen model (DGX Spark with 64 GB or 128 GB Unified Memory)
- Set the local server context window to at least 32K tokens (64K or higher recommended if memory allows); set up the backend with the vLLM playbook (single device) or vLLM cluster playbook (cluster), choosing a tool-calling model
- For Ollama, register `models.providers.ollama` with `baseUrl` `http://127.0.0.1:11434` (no `/v1`), `apiKey` `ollama-local`, `api` `ollama`, then `openclaw models set ollama/qwen3.6:27b`
- Onboarding prompts differ between OpenClaw versions (check `openclaw --version`); without a Gateway service, run `openclaw gateway` in a separate terminal
- Open the Control UI (normally `http://127.0.0.1:18789/`) on the Gateway host or through an SSH tunnel; keep tokenized URLs private
- Extendable with community skills from Clawhub
- Duration: ~30 minutes install plus model download; Risk: Medium-High (requires security precautions for isolated systems)
- Adapted from the official docs: the install one-liner (curl | sh) was split into download, inspect, and run steps.
- Source: https://github.com/NVIDIA/dgx-spark-playbooks/blob/c2de3ce/nvidia/playbook-openclaw/README.md (commit c2de3ce, 2026-12-18)

## Related

- [OpenShell](./openshell.md)
- [NemoClaw](./nemoclaw.md)
- [vLLM for Inference](./vllm.md)
