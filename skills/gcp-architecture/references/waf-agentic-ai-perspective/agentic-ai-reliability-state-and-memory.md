---
source: https://docs.cloud.google.com/architecture/framework/perspectives/agentic-ai/reliability
---

# Agentic AI perspective: Reliability, state management and memory

Second reliability principle: build resilient state management and scalable memory. Agentic workflows run long-horizon asynchronous tasks; relying on in-memory variables or unbounded conversation histories leads to context saturation, data corruption during parallel tool execution, and memory loss when infrastructure shifts, scales, or restarts. Treat session state and agent memory as core, externalized infrastructure components.

## Signature / Usage

### Bound context payloads through proactive and adaptive pruning

- Prune history and payloads so that the agent processes only what the current step needs. When an inference request fails, adaptively reduce the payload.
- Context window overflow causes immediate API rejection (HTTP `400`), higher latency, and irreversible loss of critical information; before the hard limit, the model already degrades (lost-in-the-middle).

#### Proactive pruning

Sliding windows, token-aware summarization, and relevance-based filters act as a cognitive circuit breaker that keeps the payload within the model's effective context capacity. This is described as a foundational reliability requirement, not only a cost-saving measure.

#### Adaptive pruning for timeout recovery

TTFT grows with uncached context size, and retrying the same oversized payload is likely to time out again. The inference pipeline must detect the timeout and then:

1. Remove lower-priority items (older conversation history, secondary retrieved documents, verbose tool outputs).
2. Retry with the smaller payload.

### Manage state safely through managed lifecycles and explicit scoping

- Control state mutations through managed context objects and event tracking. Manually overwriting variables in application memory risks race conditions, lost updates, and divergence from the true system state.
- Managed lifecycles serialize changes, capture them in event history, and commit them to persistent storage, giving a deterministic audit trail.
- Use explicit scope prefixes to isolate data by scope and persistence; ADK uses the `app:`, `user:`, and `temp:` prefixes. Ephemeral data is discarded after each invocation; sub-agents within a single invocation might still share temporary state until it ends.

### Externalize and tier session state and long-term knowledge

- Keep a strict boundary between short-term memory (session state, an ephemeral scratchpad) and long-term memory (durable, searchable archive). Mixing them adds unverified hypotheses to the reasoning environment.
- Store both in managed external storage, not local RAM, which is lost on routine restarts or scaling; externalized memory lets users be routed to new instances without losing progress.
- With physical segregation, short-term memory can be cleared during reasoning loops while long-term memory stays intact.

### Implement dynamic long-term memory for ingestion and retrieval

- Automatically extract meaningful facts, verified outcomes, and user preferences from completed sessions into persistent knowledge stores.
- Distill noisy interactions into concise, verified semantic facts before storing; raw logs only move the noise to the retrieval level.
- Use targeted retrieval tools that search memory banks; do not prepend full conversation histories to prompts.
- Pair this with RAG degradation paths so that a memory-store outage does not halt the agent.

### Engineer durable checkpointing and rehydration for session resumption

- Treat the session as a durable, resumable entity, because long windows pause for human authorizations or delayed callbacks.
- Use durable execution patterns with a write-ahead log that preserves an agent state checkpoint after each completed step. Store every model call, tool execution, and state transition incrementally in external infrastructure, and resume from the last known good checkpoint without duplicate actions (see idempotent tool execution).
- A centralized state service buffers scratchpad variables and active reasoning state, so a replacement agent can resume at the failed node after a zonal or regional outage (state rehydration), reducing MTTR.

### Implement dead-letter queues for agentic state recovery

- Add DLQs alongside asynchronous event buses and immutable event stores. They must capture, or point to, the exact finite state machine (FSM) state, prompt history, and context payload of failed events.
- When an agent exhausts its retry budget or hits an unrecoverable structural error in an FSM transition, the orchestrator or event router must route the whole failed trajectory payload, backed by the immutable event log, into a secure DLQ; it must not drop the task or return a generic failure to the user.
- Use an event store that logs every successful state change. SRE teams or automated recovery can then:
  1. Query the event log to inspect the failure.
  2. Correct the underlying API issue or prompt defect.
  3. Replay the payload from the point of failure.

## Notes

- Token economics of context pruning are on [agentic-ai-cost-optimization-hosting-tokens-invocations.md](./agentic-ai-cost-optimization-hosting-tokens-invocations.md).
- ADK is covered by `gcp-agent-platform`.
- Source: https://docs.cloud.google.com/architecture/framework/perspectives/agentic-ai/reliability (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [agentic-ai-reliability-decompose-agents.md](./agentic-ai-reliability-decompose-agents.md)
- [agentic-ai-reliability-fault-tolerance.md](./agentic-ai-reliability-fault-tolerance.md)
