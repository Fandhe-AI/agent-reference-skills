# RAG Application in AI Workbench

Deploy a pre-built agentic RAG application in NVIDIA AI Workbench that routes queries, evaluates relevancy/hallucination, and iterates generation cycles via a Gradio UI.

## Signature / Usage

In AI Workbench, clone the project by pasting this Git repository URL in the clone dialog:

```text
https://github.com/NVIDIA/workbench-example-agentic-rag
```

Then configure the project secrets (NVIDIA API key, Tavily API key) and launch the Gradio chat interface from AI Workbench.

## Notes

- Requires NVIDIA AI Workbench installed, free NVIDIA API key (Public API Endpoints permission), free Tavily API key
- Supports NVIDIA-hosted API endpoints or self-hosted models
- Duration: 30-45 minutes; Risk: Low
- Source: https://github.com/NVIDIA/dgx-spark-playbooks/blob/c2de3ce/nvidia/playbook-rag-ai-workbench/README.md (commit c2de3ce, 2026-12-18)

## Related

- [Build and Deploy a Multi-Agent Chatbot](./multi-agent-chatbot.md)
