# CLI Coding Agent

Build local CLI coding agents (Claude Code, OpenCode, Codex CLI) backed by a local Qwen3.6 model served through Ollama on DGX Spark, without cloud APIs.

## Signature / Usage

```bash
ollama pull qwen3.6:35b-a3b-mtp-q4_K_M
```

Install the coding agent itself before launching it: Claude Code, OpenCode (installed under `~/.opencode/bin`; add it to `PATH`), or Codex CLI (`npm install -g @openai/codex`). Then launch one of them from your project directory:

```bash
ollama launch claude --model qwen3.6:35b-a3b-mtp-q4_K_M
```

```bash
ollama launch opencode --model qwen3.6:35b-a3b-mtp-q4_K_M
```

Codex CLI is launched the same way with `ollama launch codex`.

Cleanup, while Ollama is still running (Warning: deletes the downloaded model files):

```bash
ollama rm qwen3.6:35b-a3b-mtp-q4_K_M
ollama list
```

```bash
sudo systemctl stop ollama
```

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| qwen3.6:35b-a3b-mtp-q4_K_M | model | default, ~23GB |
| qwen3.6:35b-a3b-q8_0 | model | 8-bit quantized, ~39GB |
| qwen3.6:35b-a3b-bf16 | model | full precision, ~71GB |

## Notes

- Requires DGX OS with 64GB or 128GB unified memory and a current Ollama release that supports `ollama launch` and the default MTP Q4_K_M tag (`ollama --version`)
- Qwen3.6 ships with a 256K context window by default
- Remove the model before stopping Ollama; cleanup is optional
- Source: https://github.com/NVIDIA/dgx-spark-playbooks/blob/c2de3ce/nvidia/playbook-cli-coding-agent/README.md (commit c2de3ce, 2026-12-18)

## Related

- [Ollama](./ollama.md)
- [Hermes Agent](./hermes-agent.md)
