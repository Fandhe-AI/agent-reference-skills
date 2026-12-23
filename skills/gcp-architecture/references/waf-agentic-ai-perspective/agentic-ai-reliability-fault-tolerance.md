---
source: https://docs.cloud.google.com/architecture/framework/perspectives/agentic-ai/reliability
---

# Agentic AI perspective: Reliability, fault tolerance and graceful degradation

Third reliability principle: design for fault tolerance and graceful degradation from the start. External APIs fail, foundation models have outages and quota exhaustion, and non-deterministic reasoning can reach unpredictable states; a failed retrieval or tool call can trigger cascading logic errors, recursive loops, or unhandled exceptions that crash the workflow. The recommendations align with the reliability pillar's graceful degradation principle.

## Signature / Usage

### Implement multi-layered cognitive and quota circuit breakers

Deploy circuit breakers at two layers: the tool execution runtime (detect and interrupt repetitive or unsuccessful reasoning trajectories) and the inference consumption layer (tied to token consumption rates, usage-tier throughput thresholds, and provider API quotas).

#### Cognitive circuit breakers at the tool layer

- Track how many times an agent attempts the same tool with identical or slightly modified parameters after receiving an error.
- After a predefined failure threshold, sever access to the failing tool and route the trajectory to a fallback, a DLQ, or a human failsafe. This protects legacy backends from internal DoS.

#### Quota circuit breakers at the inference layer

A tokens-per-minute or requests-per-minute limit returns `429 Too Many Requests` and collapses the workflow even when compute is at 5% CPU; traditional monitoring ignores API quotas. Tie breakers to token telemetry:

- **Alerting**: page teams to request quota increases or rebalance provisioned throughput before limits are hit.
- **Throttling**: deprioritize or pause asynchronous background agents and reserve capacity for synchronous real-time requests.
- **Failover**: route to a pre-approved fallback model that draws from a separate quota pool.

### Enforce deterministic execution bounds on all reasoning loops

Set hard limits, regardless of orchestration pattern, on:

- Maximum steps per task.
- Maximum tool invocations per node.
- Maximum agent-to-agent handoffs per request.
- Maximum wall-clock execution time.

Reactive circuit breakers catch repeated identical failures but not loops whose steps look different. When a bound is breached, do not stop abruptly:

1. Checkpoint the trajectory.
2. Route it to a DLQ, a deterministic fallback, or a human failsafe breakpoint.

### Configure automated model failover and cache-aware global routing through inference gateways

- Use a centralized inference gateway (model gateway or agent gateway) to abstract models, route across global or multi-regional endpoints, and apply failover to secondary pre-approved fallback models. Do not let agents hardcode point-to-point connections to a single model endpoint. The gateway monitors availability, latency, and quota limits.
- Failover triggers: the primary model misses its latency SLO, or the SLO error budget burn rate exceeds its threshold. The gateway reroutes the prompt context to a comparable fallback model without restarting the trajectory.
- Validate fallback models in advance against the same reliability thresholds.
- Use cache-aware routing (session affinity) instead of stateless round-robin, so that consecutive turns reach the regional hardware holding the hot prompt cache; reprocessing the history raises TTFT and can cause gateway timeouts. If the primary region fails, reroute to a secondary region.
- Matching each step to an appropriately sized model shortens the window in which the trajectory is at risk.

### Enforce idempotent tool execution for state-altering actions

- Mandate strict transactional idempotency with unique idempotency keys for any action involving state changes, financial transactions, or legal commitments; the framework passes the key on every invocation so the backend can deduplicate.
- Agentic retry paths that can repeat an action: reflect-and-retry loops, at-least-once event redelivery, checkpoint replay during rehydration, DLQ replay, and gateway failover mid-request.
- With key deduplication, idempotency helps ensure that critical non-reversible actions take effect at most once.

### Apply redundant execution and consensus voting to high-consequence reasoning steps

For high-consequence, non-mutating steps (critical classifications, data extractions, eligibility decisions, plan generation), use N-way consensus (self-consistency): run the step N times independently and in parallel, reconcile with a deterministic mechanism or an external verifier (Best-of-N), and pass only the reconciled result downstream.

- **Consensus**: accept only when a defined quorum agrees (exact-match or schema-level comparison for structured outputs, majority voting for categorical decisions).
- **Disagreement as a signal**: beyond a defined divergence threshold, treat it as a detected fault and route to a deterministic fallback or human breakpoint; do not pick at random.
- **Diversity**: where feasible, vary model, prompt, or retrieval path, because identical attempts share failure modes.
- **Two-phase execution**: apply redundancy only to the propose phase, validate with deterministic verification contracts, then commit through a single idempotent execution. Never run state-altering tools N times.
- Redundancy multiplies consumption and can add latency; apply it selectively by task criticality.

### Deploy inter-agent rate limiting and backpressure

- Configure rate limits and backpressure between agents that communicate through an integration gateway or event bus. A fast upstream agent can fill a slower agent's queue and cause thread exhaustion, OOM errors, and a cascading crash of the cluster.
- Let overwhelmed downstream agents signal the orchestrator to throttle or pause task generation, matching the speed of the slowest component.

### Translate raw faults into semantic errors and deterministic fallbacks for agents and end users

Intercept raw failures (HTTP `500` or `503`, database timeouts, SQL syntax errors, stack traces) and translate them deterministically:

- **Semantic errors for the agent**: predefined codes such as `SYSTEM_ERROR_INVENTORY_UNAVAILABLE` before the error enters the context window; raw stack traces severely degrade reasoning.
- **Human-readable errors for the end user**: explanations with a clear path forward, generated by the LLM or from predefined templates.
- **Deterministic fallbacks**: on unhandled exceptions, or when model confidence falls below a threshold, revert to a hardcoded path such as handoff to a human queue with a static message.

### Establish graceful degradation for RAG retrieval failures

- Design multi-tiered fallbacks for vector database or semantic search outages, for example traditional keyword search against a SQL database.
- As a last resort, use the base model's generalized knowledge with a strict disclaimer, telling the user that context is degraded.
- Where ungrounded answers are unacceptable (for example, regulated advice), the fallback must be a deterministic refusal or escalation rather than generalized knowledge.

### Use semantic caching as a high-availability fallback

Use semantic caching as a read-only fallback for complete LLM inference outages, not only as a latency or consumption optimization. Model failover handles one model or region; a provider-wide outage can remove all generative capability. The orchestrator can then:

1. Intercept incoming queries.
2. Evaluate semantic similarity against the cache.
3. Serve pre-validated historical responses for common use cases.

- To avoid a shared failure domain with the primary inference tier, isolate runtime embedding models and use deterministic lookup (exact match, lexical search, structured keys) as a secondary fallback.
- Restrict the fallback cache to responses that are not personalized and not time-sensitive, and inform users that the system is in degraded mode.

## Notes

- Session and task token budgets are on [agentic-ai-cost-optimization-governance-tools.md](./agentic-ai-cost-optimization-governance-tools.md).
- Source: https://docs.cloud.google.com/architecture/framework/perspectives/agentic-ai/reliability (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [agentic-ai-reliability-state-and-memory.md](./agentic-ai-reliability-state-and-memory.md)
- [agentic-ai-reliability-validate-and-observe.md](./agentic-ai-reliability-validate-and-observe.md)
