# Text to Knowledge Graph on DGX Spark

Transform unstructured documents into structured, interactively visualized knowledge graphs using local LLM inference (Ollama), ArangoDB, and a Three.js WebGPU frontend.

## Signature / Usage

```bash
git clone https://github.com/NVIDIA/dgx-spark-playbooks
cd dgx-spark-playbooks/nvidia/playbook-txt2kg/assets
```

```bash
./start.sh
```

Override GPU access or select another GPU (vLLM stack):

```bash
TXT2KG_GPU_DRIVER=nvidia TXT2KG_GPU_DEVICE=0 ./start.sh --vllm
TXT2KG_GPU_DRIVER=cdi TXT2KG_GPU_DEVICE=nvidia.com/gpu=0 ./start.sh --vllm
```

Then open `http://localhost:3001`.

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| Ollama (Llama 3.1 8B default) | model | local LLM inference for triple extraction |
| ArangoDB | database | graph storage, UI at `localhost:8529` |
| Three.js WebGPU | frontend | GPU-accelerated 2D/3D graph visualization |

## Notes

- Requires Docker with NVIDIA Container Toolkit and Docker Compose
- In the UI, **Extract Triples** does not store anything; review them in **Edit Knowledge Graph**, click **Store All in Graph DB**, and wait for **All Documents Stored!** before visualization or graph queries
- The vLLM stack needs no `nvidia` runtime alias: it uses the first NVIDIA CDI device reported by the Docker daemon, or a standard GPU request for GPU 0; it does not install drivers or fall back to CPU
- Cleanup: remove Ollama models first (`docker exec ollama-compose ollama rm <model-name>`) while the container is running, then `./stop.sh` with the same stack flags used to start
- `./start.sh` starts the default ArangoDB + Ollama stack; `--neo4j` selects Neo4j + Ollama and `--vllm` Neo4j + vLLM
- DGX Station (64 KB page size): use `./start.sh --neo4j` and do not add `--vector-search`, because Qdrant (like ArangoDB) can abort with `<jemalloc>: Unsupported system page size`; DGX Spark is not affected
- `start.sh` waits for the Web UI on port 3001 before printing the success banner and exits non-zero if it never responds
- Supported on DGX Spark with 64 GB or 128 GB unified memory
- Source: https://github.com/NVIDIA/dgx-spark-playbooks/blob/c2de3ce/nvidia/playbook-txt2kg/README.md (commit c2de3ce, 2026-12-18)

## Related

- [Ollama](./ollama.md)
- [RAG Application in AI Workbench](./rag-ai-workbench.md)
