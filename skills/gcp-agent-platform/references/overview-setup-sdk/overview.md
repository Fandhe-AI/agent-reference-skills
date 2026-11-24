---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/overview
---

# Gemini Enterprise Agent Platform overview

Gemini Enterprise Agent Platform ("Agent Platform") is a unified platform to build, deploy, govern, and optimize enterprise-grade AI agents and model-based solutions. It is an evolution of Vertex AI and supports the AI lifecycle from accessing over 200 foundation models to deploying and managing agents. It is organized around four pillars: Build, Scale, Govern, and Optimize. With its introduction, some Vertex AI products and features were renamed; the table below lists the previous and new names.

## Signature / Usage

For Agent Platform, set `GOOGLE_GENAI_USE_ENTERPRISE=True`, `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION` and configure ADC ([sdks-overview.md](./sdks-overview.md), [gcp-auth.md](./gcp-auth.md)); unless it or `GOOGLE_GENAI_USE_VERTEXAI` selects Agent Platform, google-genai 3.6.1 raises an error, or calls the Gemini Developer API if a Gemini API key is set.

Snippet taken from https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/sdks/overview (calling a Gemini model from Model Garden on Agent Platform with the Google Gen AI SDK for Python):

```python
from google import genai
from google.genai.types import HttpOptions

client = genai.Client(http_options=HttpOptions(api_version="v1"))
response = client.models.generate_content(
    model="gemini-3.8-flash",
    contents="How does AI work?",
)
print(response.text)
```

## Options / Props

### Vertex AI name changes

| Previous name | New name |
|---|---|
| Vertex AI Platform | Gemini Enterprise Agent Platform |
| Generative AI on Vertex AI | Generative AI on Gemini Enterprise Agent Platform |
| Vertex AI Studio | Agent Studio on Gemini Enterprise Agent Platform |
| Vertex AI API | Gemini Enterprise Agent Platform API |
| Vertex AI Model Garden | Gemini Enterprise Agent Platform Model Garden |
| Vertex AI MaaS (Model as a Service) | Model as a Service on Gemini Enterprise Agent Platform |
| Gemini/Imagen/Veo on Vertex AI | \[Model Name\] on Gemini Enterprise Agent Platform |
| Claude/Llama/Deepseek/etc on Vertex AI | \[Model Name\], available on Gemini Enterprise Agent Platform |
| Pre-trained APIs on Vertex AI | Pre-trained APIs on Gemini Enterprise Agent Platform |
| \[Consumption Model Type\] on Vertex AI | \[Consumption Model Type\] on Gemini Enterprise Agent Platform |
| Gemini Live API on Vertex AI | Gemini Live API on Gemini Enterprise Agent Platform |
| Vertex AI Search | Agent Search on Gemini Enterprise Agent Platform |
| Vertex AI Search for Industry | Agent Search for Industry on Gemini Enterprise Agent Platform |
| Vertex AI Search for Commerce | AI Commerce Search on Gemini Enterprise for Customer Experience |
| Recommendations from Vertex AI Search | Recommendations from Agent Search (or Recommendations AI) |
| Vertex AI Conversation | Agent Conversation on Gemini Enterprise Agent Platform |
| RAG Engine on Gemini Enterprise Agent Platform | RAG Engine on Gemini Enterprise Agent Platform |
| Vertex AI Vector Search | Vector Search on Gemini Enterprise Agent Platform |
| Vertex AI Vector Search 2.0 | Agent Retrieval on Gemini Enterprise Agent Platform |
| Vertex AI Agent Engine | Agent Runtime on Gemini Enterprise Agent Platform |
| Vertex AI Studio App Builder | App Builder in Agent Studio on Gemini Enterprise Agent Platform |
| Vertex AI Agent Engine Memory Bank | Gemini Enterprise Agent Platform Memory Bank |
| Vertex AI Agent Engine Sessions | Gemini Enterprise Agent Platform Sessions |
| Vertex AI Agent Engine Code Execution | Gemini Enterprise Agent Platform Code Execution |
| Grounding with Google X in Vertex AI | Grounding with Google X in Gemini Enterprise Agent Platform |
| Grounding with Google X in Vertex AI Search | Grounding with Google X in Agent Search on Gemini Enterprise Agent Platform |
| Grounding with Google X in Vertex AI Studio | Grounding with Google X in Agent Studio on Gemini Enterprise Agent Platform |
| Vertex AI Training | Gemini Enterprise Agent Platform Managed Training |
| Vertex AI Serverless Training | Gemini Enterprise Agent Platform Serverless Training |
| Vertex AI Training Clusters (VTC) | Managed Training Clusters on Gemini Enterprise Agent Platform |
| Ray on Vertex AI | Ray on Gemini Enterprise Agent Platform |
| Reinforcement Learning from Human Feedback (RLHF) / Reinformcement Learning (RL) on Vertex AI | Reinforcement Learning on Gemini Enterprise Agent Platform |
| Vertex AI Neural Architecture Search | Neural Architecture Search on Gemini Enterprise Agent Platform |
| Vertex AI Inference / Vertex AI Inference | Gemini Enterprise Agent Platform Inference |
| Vertex AI Vision | Gemini Enterprise Agent Platform Vision |
| Vertex AI Batch Inference | Gemini Enterprise Agent Platform Batch Inference |
| Vertex AI Online Inference | Gemini Enterprise Agent Platform Online Inference |
| Vertex AI Endpoints | Gemini Enterprise Agent Platform Endpoints |
| Vertex AI Forecasting / Forecasting with AutoML | Forecasting on Gemini Enterprise Agent Platform |
| Vertex AI Pipelines | Gemini Enterprise Agent Platform Pipelines |
| Vertex AI Notebooks | Gemini Enterprise Agent Platform Notebooks |
| Vertex AI Colab Enterprise | Gemini Enterprise Agent Platform Colab Enterprise |
| Vertex AI Workbench | Gemini Enterprise Agent Platform Workbench |
| Vertex AI Workbench Instances | Gemini Enterprise Agent Platform Workbench Instances |
| Vertex AI Feature Store | Feature Store on Gemini Enterprise Agent Platform |
| Vertex AI Model Registry | Model Registry on Gemini Enterprise Agent Platform |
| Vertex AI Model Evaluation | Model Evaluation on Gemini Enterprise Agent Platform |
| Gen AI evaluation service on Vertex AI | Gemini Enterprise Agent Platform Evals |
| Vertex AI AutoML (Vision/Video/Tables) | AutoML on Gemini Enterprise Agent Platform |
| Data Labeling on Vertex AI | Data Labeling on Gemini Enterprise Agent Platform |
| Prompt management in Vertex AI | Prompt management in Gemini Enterprise Agent Platform |
| Vertex AI on GDC | Gemini Enterprise Agent Platform on Google Distributed Cloud / Google Distributed Cloud |
| Vertex AI Experiments | Experiments on Gemini Enterprise Agent Platform |
| Vertex AI in Firebase | Gemini Enterprise Agent Platform in Firebase |
| Vertex AI Model Monitoring | Model Monitoring on Gemini Enterprise Agent Platform |
| Vertex AI Media Studio | Agent Media Studio on Gemini Enterprise Agent Platform |
| Vertex AI | Agent Platform |
| Vertex AI Generative AI | Agent Platform Generative AI |

## Notes

- Tools for all skill levels: low-code development with Agent Studio (design agents and interact with models without code); code-based development with Colab Enterprise notebooks and the Agent Development Kit.
- Security and governance: Agent Identity grants granular permissions to agents; Agent Gateway, together with Model Armor, secures agent interactions and enforces runtime policies.
- Build pillar: Agent Development Kit (modular, model-agnostic framework for building and deploying complex AI agents); Agent Studio (low-code visual canvas for designing, prototyping, and managing agent reasoning loops and workflows); Agent Garden (library of prebuilt agents and templates); CodeMender (autonomous AI code security agent that finds, verifies, and fixes vulnerabilities); Model Garden (Google's frontier models such as Gemini, third-party, and open-source models); RAG Engine on Gemini Enterprise Agent Platform (connects private enterprise data to LLMs); Vector Search (AI-native search engine for storing, searching, and managing data for AI applications); Managed Agents API on Agent Platform (config-driven, REST-first API for autonomous agents in a fully managed sandbox; create and manage agent configurations and sandbox environments with mounted sources, such as skills and artifacts, with the Agents API, and interact with deployed agents at runtime with the Interactions API).
- Scale pillar: Agent Runtime (scalable runtime for deploying and managing agents, with sub-second cold starts and long-running agents); Agent Platform Sessions (stateful data and context within a single agent interaction); Agent Platform Memory Bank (persistent memory across sessions); Code Execution (agents generate and run Python code in a secure, sandboxed environment).
- Govern pillar: Agent Registry (centralized catalog of agents, tools, and MCP servers across the organization); Agent Identity (fully managed, unique identity for each agent); Agent Gateway (central policy enforcement point for agent tool calls, authentication, and security policies); Governance Policies (Content Protection and Semantic governance); AI threat and vulnerability scanning (real-time threat detection and vulnerability scanning for agentic systems); AI Content Detection API (identifies AI-generated content).
- Optimize pillar: Agent evaluation (Multi-Turn AutoRaters and Online Evaluation for live traffic); Simulate and evaluate agent behavior (synthetic test scenarios and simulated multi-turn users with configurable personas); Observability (monitoring, logging, and tracing, including the Unified Trace Viewer); Optimize agent prompts (refine agent system instructions and tool descriptions from failure patterns).
- Documentation tabs: Studio (Agent Studio for prompt design, model tuning, and other UI-based interactions), Agents (build, deploy, and manage agents), Models (generative AI models, including Gemini), Notebooks (Colab Enterprise notebooks).
- This is Google's agent platform (ADK / Agent Runtime), not Claude Code, the Claude Agent SDK, or OpenAI Agents.
- The name-change table is copied from the source; the "Reinformcement" spelling in the RLHF row is the source's. API names, gcloud groups, IAM role prefixes (`roles/aiplatform.*`) and SDK modules (`vertexai`) keep their old names; this is not stated on the name-change page (it is what the gcloud 593.0.0 `ai` group, the `roles/aiplatform.*` role IDs and the `vertexai` module of google-cloud-aiplatform 2.10.0 show).
- Neither source page has a code block; the snippet is borrowed from the Gen AI SDK overview page.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/overview (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/vertex-ai-name-changes (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/sdks/overview (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)

## Related

- [models-overview.md](./models-overview.md)
- [sdks-overview.md](./sdks-overview.md)
- [libraries.md](./libraries.md)
