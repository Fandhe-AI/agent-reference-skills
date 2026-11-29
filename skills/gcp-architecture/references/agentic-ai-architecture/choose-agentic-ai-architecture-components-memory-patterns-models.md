---
source: https://docs.cloud.google.com/architecture/choose-agentic-ai-architecture-components
---

# Choose agentic AI architecture components: memory, design patterns, AI models and model runtime

Second part of the guide to choosing agentic AI architecture components: short-term and long-term agent memory, a summary of agent design patterns and ADK workflow runtime, AI model selection (thinking, routing), and choosing a model runtime (Agent Platform, Cloud Run, GKE).

## Signature / Usage

### Agent memory

"To create stateful, context-aware agents, you must implement mechanisms for short-term memory and long-term memory."

#### Short-term memory

- Maintains context within a single ongoing conversation; manage both the session and its state.
  - **Session**: the conversational thread between a user and the agent, from first interaction to the end of the dialogue.
  - **State**: data the agent uses and collects within a session: message history, tool call results and other variables.
- ADK options:
  - **In-memory storage**: for development, testing or small-scale single-instance applications; session state in application memory (for example a dictionary or object of key-value pairs). It isn't persistent: if the application restarts, all conversation history is lost.
  - **External state management**: for production applications needing scalability and reliability, "we recommend that you build a stateless agent application and manage the session state in an external storage service". Each request retrieves current state from the store, processes the new turn, and saves the updated state back, so any instance can serve any user's request (horizontal scaling). Common choices: Memorystore for Redis, Firestore, or Gemini Enterprise Agent Platform Sessions. If you use ADK, `DatabaseSessionService` requires a relational database such as Cloud SQL.

#### Long-term memory

- A persistent knowledge base across all conversations for individual users: retrieve external information, learn from past interactions, give more accurate and relevant responses.
- ADK options:
  - **In-memory storage**: for development and testing; basic keyword matching across stored entries; not persistent (lost on restart). Typically via an in-memory provider such as ADK's `InMemoryMemoryService` for prototyping and testing.
  - **External storage**: for production, manage the knowledge base in an external persistent service for durability, scalability and access across instances. Use Memory Bank for long-term storage with any agent runtime on Google Cloud.

### Agent design patterns (summary)

- Patterns are common approaches for organizing components, integrating the AI model and orchestrating one or more agents. Choose by task complexity and workflow, latency, performance and cost requirements.
- A single-agent system relies on one model's reasoning to interpret a request, plan steps and decide tools; it is an effective starting point to refine logic, prompts and tool definitions before adding complexity, but performance can degrade as tasks and tool counts grow.
- A multi-agent system orchestrates multiple specialized agents for goals a single agent can't easily manage; modular design can improve scalability, reliability and maintainability but "introduces additional evaluation, security, and cost considerations".
- ADK's workflow runtime supports: graph-based workflows (graph of execution nodes and edges combining AI-assisted reasoning with deterministic code and tools; predictable paths, explicit state transitions, conditional routing, parallel branches, human-in-the-loop checkpoints); dynamic workflows (built programmatically; invoke nodes as functions, loops, conditionals, recursion; automatic checkpointing so workflows are durable and resumable); collaborative workflows (multiple specialized agents delegate tasks and share context).
- For multi-agent systems you must implement precise access controls for each specialized agent, design robust orchestration for reliable inter-agent communication, and manage the increased operational cost of running multiple agents. Use the Agent2Agent (A2A) protocol with ADK for inter-agent communication: an open standard enabling agents to communicate and collaborate across platforms and frameworks regardless of underlying technologies.

### AI models

- Agentic applications depend on a model's reasoning to act as primary task orchestrator; for the core agent role "we recommend that you use Gemini Pro".
- Managed Google models (such as Gemini) give access to the latest, most capable proprietary models through a managed API, ideal for minimizing operational overhead. An open, self-hosted model gives the deep control needed to fine-tune on proprietary data; workloads with strict security and data residency requirements also require a self-hosted model so you can run it in your own network.
- Latest Gemini models have a built-in thinking process that improves reasoning and multi-step planning. Review thought summaries (synthesized versions of internal thoughts) for debugging and refinement. Control thinking based on task complexity and model version: a higher thinking level or budget allows more detailed reasoning and planning, which can improve quality but might increase latency and cost.
- To optimize performance and cost, implement model routing to select the most appropriate model per task by complexity, cost or latency. For example, route simple requests to a small language model (SLM) for structured tasks like code generation or text classification and reserve a more powerful, expensive model for complex reasoning.
- Google Cloud provides Google, partner and open models; see Model Garden on Gemini Enterprise Agent Platform for choosing.

### Model runtime

A model runtime hosts and serves your AI model and makes its reasoning available to your agent. This document focuses on Agent Platform, Cloud Run and GKE. For a runtime combining performance-optimized hardware (GPUs and TPUs), open software and flexible consumption models for large-scale training, fine-tuning and inference, use AI Hypercomputer.

#### Agent Platform

- Fully managed, serverless environment hosting your models: serve and fine-tune Google, partner and open models through a secure, scalable API; abstracts away infrastructure management.
- **Infrastructure control**: fully managed API; Google manages the infrastructure.
- **Security**: managed security defaults and standard compliance certifications sufficient for your needs; integrate Model Armor for prompt and response protection and responsible AI.
- **Model availability**: wide selection including the latest Gemini models through a managed API.
- **Cost**: pay-per-use pricing that scales with traffic.

#### Cloud Run

- Serverless runtime hosting models inside custom containers; balances Agent Platform's fully managed experience and GKE's infrastructure control; ideal when you need containerized flexibility without managing servers or clusters.
- **Infrastructure control**: any model in a custom container, full control over the software environment while the platform manages serverless infrastructure.
- **Security**: ephemeral, isolated compute instances; secure connections to private resources via Direct VPC egress or a Serverless VPC Access connector.
- **Model availability**: serve open models such as Gemma or your own custom models. "You can't host or serve Gemini models on Cloud Run."
- **Cost**: pay-per-use, request-based pricing that scales to zero; cost-effective for sporadic or variable traffic.

#### GKE

- Most control and flexibility: models run in containers on a GKE cluster you configure and manage; ideal for specialized hardware, colocation with applications for minimal latency, or granular control over the serving environment.
- **Infrastructure control**: maximum, granular control over node configurations, specialized machine accelerators and model serving software.
- **Security**: run models entirely within your network and apply fine-grained Kubernetes security policies; integrate Model Armor with GKE to screen traffic and protect interactions with models.
- **Model availability**: open models such as Gemma or custom models. "You can't host or serve Gemini models on GKE."
- **Cost**: based on compute and cluster resources consumed; highly optimized for predictable, high-volume workloads when you use committed use discounts (CUDs).

## Options / Props

### Memory options

| Memory | Option | Persistence | Use |
|---|---|---|---|
| Short-term | In-memory | Lost on restart | Development, testing, small single-instance apps |
| Short-term | External state (Memorystore for Redis, Firestore, Agent Platform Sessions; Cloud SQL for ADK `DatabaseSessionService`) | Persistent | Production; stateless agent app, horizontal scaling |
| Long-term | In-memory (`InMemoryMemoryService`) | Lost on restart | Development, prototyping, testing |
| Long-term | External storage (Memory Bank) | Persistent | Production; any agent runtime on Google Cloud |

### Choose a model runtime

| Use case | Model runtime |
| --- | --- |
| You need a fully managed API to serve Gemini models, partner models, open models, or custom models with enterprise-grade security, scaling, and generative AI tools. | Agent Platform |
| You need to deploy an open or custom containerized model and prioritize minimal operational overhead and cost-efficiency for variable traffic. | Cloud Run |
| You need maximum control over the infrastructure to run an open or custom containerized model on specialized hardware or to meet complex security and networking requirements. | GKE |

### Model runtime comparison

| Aspect | Agent Platform | Cloud Run | GKE |
|---|---|---|---|
| Infrastructure control | Fully managed API | Custom container, serverless platform | Maximum, granular |
| Gemini models | Yes (latest through managed API) | Cannot host or serve Gemini | Cannot host or serve Gemini |
| Open / custom models | Served and fine-tuned | Yes (for example Gemma) | Yes (for example Gemma) |
| Cost model | Pay-per-use | Pay-per-use, request-based, scales to zero | Compute and cluster resources; CUDs for predictable high volume |

## Notes

- Source: https://docs.cloud.google.com/architecture/choose-agentic-ai-architecture-components (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- The tables in Options / Props other than the "Use case" tables summarize the source's prose; the source has no such tables.
- Product setup belongs to `gcp-agent-platform` (Agent Platform, Sessions, Memory Bank, ADK), `gcp-run`, `gcp-gke`, `gcp-databases-nosql` (Firestore, Memorystore) and `gcp-databases-relational` (Cloud SQL).

## Related

- [choose-agentic-ai-architecture-components-frameworks-security-tools.md](./choose-agentic-ai-architecture-components-frameworks-security-tools.md)
- [choose-agentic-ai-architecture-components-agent-runtime.md](./choose-agentic-ai-architecture-components-agent-runtime.md)
- [choose-design-pattern-agentic-ai-system-multi-agent-patterns.md](./choose-design-pattern-agentic-ai-system-multi-agent-patterns.md)
