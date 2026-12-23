---
source: https://docs.cloud.google.com/architecture/framework/perspectives/agentic-ai/cost-optimization
---

# Agentic AI perspective: Cost optimization, hosting, tokens, invocations

Recommendations to control token consumption, right-size compute and model spend, and align costs with business value, aligned with the cost optimization pillar.

## Signature / Usage

### Cost drivers by agent component

| Component | Cost drivers |
|-----------|--------------|
| Model and orchestration | Inference volume, token throughput, model tier selection |
| Goal and context | Data preprocessing, ingestion pipelines, input tokens |
| Memory | Vector database hosting choice, indexing frequency, embedding model calls |
| Agent tools | External API transactions, subscription fees, data egress volume |
| Environment | Compute runtime, container orchestration requirements, infrastructure hosting choice |
| Harness | System prompt tokens, iterative loop constraints |
| Guardrails and evaluation | Secondary evaluation model calls, parallel moderation checks, added latency |

### Align hosting architecture to agentic workload patterns

Agentic compute demand is non-linear, from idle to sudden bursts of multi-step reasoning.

#### Deploy serverless compute for the harness and tools

- Host harnesses and tool-calling sidecars on event-driven serverless services that support scale to zero.
- On Cloud Run, deployed container images are cached so new instances start without pulling from the repository. Enable startup CPU boost to reduce cold-start latency.

#### Use tiered routing for model selection

Implement a coordinator pattern in Gemini platform and route by task complexity. A single model for all reasoning steps is inefficient; model routing services let you switch models as pricing and performance change.

#### Conduct TCO analysis for model hosting strategies

Compare self-hosted and managed models with normalized metrics (cost per million or billion tokens, or tokens per unit of spend). For self-hosting include raw compute, inference, cluster operations, security controls and management, and scaling engineering effort.

### Minimize token consumption through prompt and context design

An agent re-consumes the same tokens while it loops to reason, call tools, and self-correct.

#### Keep prompts focused and concise

- Replace verbose system prompt prose with terse imperative rules and structured tables.
- Lazy-load tool definitions and reference documentation on demand.
- Filter and project tool responses in the harness (strip unused JSON fields, cap payload size, return only task-relevant data).
- Prune or summarize bulky intermediate tool outputs after use.

#### Eliminate conversation bloat by using context pruning

Passing the whole history and thoughts every turn degrades accuracy, grows cumulative token cost quadratically, and raises latency and self-correction loops. Pair context pruning (selective deletion of low-utility tokens, messages, or memory states) with context compaction (summaries of older turns).

- Keep only essential fragments of state.
- Prune obsolete tool outputs, redundant logs, and off-topic turns.
- Apply event-based or threshold-based compaction and offload large artifacts to files or storage.

#### Use agent skills and progressive disclosure

Keep a lightweight baseline prompt and load specialized skills and tool definitions only when user intent requires them.

### Use targeted model, state, and execution strategies to reduce invocations

#### Define lifecycle management for agentic state

Larger context and more RAG lookups cost more tokens and time, often with diminishing accuracy. Set TTL policies per state type:

- **Short-term scratchpad memory**: purge immediately on task completion.
- **Contextual history**: sliding window or compaction, discarding the original high-token logs.
- **Long-term knowledge (vector database)**: audit and archive embeddings not accessed in a set period to low-cost object storage, such as Cloud Storage Coldline or Archive storage.

In multi-agent systems, pass state through shared ephemeral stores or caches, extend lifecycle policies to shared state, and clear sub-agent scratchpads after tasks. High-volume, long-running, or complex agents need rigorous controls; exploratory prototypes or single-shot agents can tolerate more permissive retention.

#### Build high-precision, token-efficient agent harnesses

- **Context caching**: implicit caching runs by default for repeated prefixes; explicit caching creates a managed cache with a TTL for large static context. Put static content (system instructions, tool schemas with deterministic key ordering, few-shot examples) first and dynamic values (timestamps, user state) at the end.
- **Prompt compression**: compact tables or rules instead of prose; strip HTML tags, whitespace, and null JSON fields; condense long inputs with a lightweight model or heuristic filter.
- **Bounded tool responses**: return targeted structured projections and enforce a strict maximum character or token limit on search and retrieval output.

#### Implement parallelization and asynchronous execution for non-linear tasks

- **Fan-out, fan-in**: send independent tool calls in a single turn, execute concurrently, and synthesize with one inference call (parallel design pattern).
- **Checkpoint and resume**: for high-latency jobs (batch BigQuery export, document ingestion, human approval), persist state and stop compute; resume through an event-driven trigger such as Pub/Sub, Cloud Tasks, or Eventarc. Idle polling is billed on execution-time services such as Cloud Run functions or containers.
- **Background tasks**: move audit log writes, long-term memory updates, and post-turn compaction out of the synchronous path.

#### Align architectural strategy with intended agent usage patterns

| Usage pattern | Decision |
|---------------|----------|
| Many repetitive stateless queries | Semantic caching in a vector database |
| Knowledge base changes frequently | RAG |
| Specialized domains (scientific, legal) | Fine-tune a model to reduce runtime tokens and reasoning steps |

## Notes

- Cloud Run is covered by `gcp-run`; context caching and consumption options of Gemini by `gcp-agent-platform`.
- The tables for cost drivers and usage patterns reorganize the source's lists; the source has no such tables.
- Source: https://docs.cloud.google.com/architecture/framework/perspectives/agentic-ai/cost-optimization (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [agentic-ai-cost-optimization-governance-tools.md](./agentic-ai-cost-optimization-governance-tools.md)
- [agentic-ai-reliability-state-and-memory.md](./agentic-ai-reliability-state-and-memory.md)
