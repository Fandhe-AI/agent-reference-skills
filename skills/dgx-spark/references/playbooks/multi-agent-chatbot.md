# Build and Deploy a Multi-Agent Chatbot

Prototype and deploy a fully local multi-agent system on DGX Spark: a gpt-oss-120B supervisor coordinates specialized coding, RAG, and image-analysis agents using the 128GB unified memory.

## Signature / Usage

Adapted (not in the official docs): shell variables are double-quoted in the commands on this page.

```bash
sudo usermod -aG docker "$USER"
newgrp docker
```

Adapted (not in the official docs): the official path `nvidia/playbook-multi-agent-chatbot/assets` does not exist in the repository; the assets are in `nvidia/multi-agent-chatbot/assets`.

```bash
git clone https://github.com/NVIDIA/dgx-spark-playbooks
cd dgx-spark-playbooks/nvidia/multi-agent-chatbot/assets
```

```bash
chmod +x model_download.sh
./model_download.sh
```

```bash
docker compose -f docker-compose.yml -f docker-compose-models.yml up -d --build
```

Then open `http://localhost:3000`.

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| gpt-oss-120B | model | supervisor agent, ~63GB |
| Deepseek-Coder:6.7B-Instruct | model | coding agent, ~7GB |
| Qwen3-Embedding-4B | model | embeddings for RAG, ~4GB |

## Notes

- Total download ~74GB; default setup uses ~120 of 128GB memory
- Uses llama.cpp servers, TensorRT-LLM servers, Docker, and MCP servers
- Duration: 30 minutes to 2 hours including downloads
- Adapted from the official docs: `cd .../nvidia/playbook-multi-agent-chatbot/assets` was changed to `cd .../nvidia/multi-agent-chatbot/assets`, because at commit c2de3ce `nvidia/playbook-multi-agent-chatbot/` contains only `README.md`.
- Adapted from the official docs: shell variables in the commands were double-quoted to prevent word splitting and globbing.
- Source: https://github.com/NVIDIA/dgx-spark-playbooks/blob/c2de3ce/nvidia/playbook-multi-agent-chatbot/README.md (commit c2de3ce, 2026-12-18)

## Related

- [vLLM for Inference](./vllm.md)
- [RAG Application in AI Workbench](./rag-ai-workbench.md)
