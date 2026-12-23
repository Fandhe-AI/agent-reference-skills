---
source: https://docs.cloud.google.com/architecture/framework/perspectives/agentic-ai/reliability
---

# Agentic AI perspective: Reliability, validate and observe

Fourth reliability principle: validate and observe reliability under non-deterministic conditions. Binary pass-or-fail assertions and HTTP `200` plus low latency stop being reliable proxies: probabilistic reasoning takes different paths, some failing intermittently, and an agent can return a fast `200` while hallucinating or silently looping. Quantify reliability statistically and observe failures at the semantic level. The recommendations align with the reliability pillar's observability and recovery-testing principles.

## Signature / Usage

### Evaluate probabilistic agent workflows over multiple attempts

- Mandate that evaluation suites run the same prompts across multiple independent iterations; a single success gives a false sense of security (error propagation: one wrong tool choice early can disrupt every later step).
- Assess the full execution path (tool selections, handoffs, intermediate states), not only the final output.
- Run critical scenarios N times with the production sampling configuration, varying random seeds and input paraphrases.
- Calibrate intensity to task criticality: state-mutating actions and financial calculations demand maximum iterations; lower-risk informational tasks can use fewer.
- Distribute runs across deployment regions and across the fallback models configured in the inference gateway, so failover targets meet the same bar.
- Map a statistical threshold to criticality, for example a 95% success rate over 20 runs.

### Test failure modes, unhappy paths, and dependency degradation

Build a multi-layered testing pyramid focused on how the system fails; happy path end-to-end testing alone cannot verify reliability. Mandate the following layers.

#### Unit level (component isolation)

- Verify that the model consistently outputs valid, parsable structures (strict JSON schemas, no unprompted filler that breaks parsers).
- Use deterministic mocks for upstream unavailability, error codes, HTTP `429`, and extreme latency, and verify circuit breakers, execution bounds, and fallback logic without live external networks.

#### Integration level (handoff and unhappy-path verification)

- Verify that context is accurately summarized, routed, and transferred between specialists without data loss or cumulative drift (telephone game).
- For orchestrator or DAG patterns, write explicit test cases for permissible trajectories, conditional branches, and expected failure modes.
- Example cases:
  - A payment API returns `503 Service Unavailable`: the agent triggers a HITL escalation.
  - Required parameters are missing: the agent asks for clarification and does not hallucinate values.
  - An upstream agent returns malformed JSON: the orchestrator halts execution.
  - A mid-saga step fails: compensating handlers run in reverse order.
  - A forced container shutdown: the checkpointed trajectory rehydrates correctly.
- Test behavior when an external service is entirely unavailable, and test fallback plans. Against silent contract drift, move from mocks to active staging or sandbox endpoints and keep verifying protocol alignment and resilience to network degradation.

#### Fault injection and hostile-input scenarios

- In staging, inject malformed inputs, contradictory instructions, model endpoint errors, retrieval-store outages, tool latency spikes, and dropped event-bus connections.
- **Resource exhaustion**: use highly ambiguous or contradictory inputs to confirm that execution bounds and quota breakers halt execution.
- **Execution boundaries**: verify that maximum loop counts interrupt before infinite reasoning or handoff loops.
- Feed observed production failure trajectories back into the suite as regression cases.

### Validate reliability limits through non-deterministic load testing

- Simulate probabilistic reasoning loops, with growing context windows and non-linear tool calls over long sessions. Standard static load tests miss where payload sizes cascade into timeouts, reasoning bursts exhaust SNAT ports, token quotas are breached, and inter-agent queues saturate.
- Include every inline dependency, especially centrally deployed safety interception layers and agent gateways. Under-resourced, they fail closed (outage) or fail open (controls bypassed entirely). Provision them elastically so they are not single points of failure.
- Generate highly variable inputs that force deep reasoning, extensive RAG retrieval, and intermittent tool failures that set off retry storms.

### Establish shadow deployments for live trajectory validation

- Send live production traffic to both the current agent and a shadow agent that processes the full trajectory with no user impact.
- The shadow environment must not duplicate state-mutating or quota-sensitive external calls (double consumption, repeated prompts, duplicate emails): mock state-mutating tool calls and stub rate-limited APIs.
- Compare trajectories to find logic drift, latency spikes, bound breaches, or loop vulnerabilities before promotion.

### Propagate trace context and full-context logs for rapid fault isolation

- Propagate a unique trace ID end-to-end across the agent mesh, cloud resources, and deterministic components, for example with OpenTelemetry trace context.
- Pair each span with full-context request-response logs: the exact prompt, retrieved RAG chunks, the agent's reasoning, and raw tool outputs. The symptom rarely appears at the source, and without these logs effective postmortems become nearly impossible.
- The pairing reduces mean time to identify (MTTI) and MTTR.

Added (not in the official docs): these logs copy prompts, retrieved documents, and tool outputs, which can contain credentials or personal data. Before you enable them, redact or mask sensitive values, restrict who can read the logs, and set a retention limit.

### Define semantic SLIs and SLOs and alert on error-budget burn

- Show semantic metrics (hallucination rate, trajectory completion rate, tool-call validation failure rate, loop-bound breach rate) alongside CPU, latency, and HTTP errors in the primary SRE dashboards.
- Treat a spike in semantic failures or trajectory cancellations as severely as a spike in `504 Gateway Timeout`, and tie the indicators to formal SLOs and error budgets.
- When groundedness drops below a threshold or schema failures spike over a rolling window, the observability platform can page on-call, trigger gateway failover to a validated fallback model, or roll back to a known-good prompt, tool schema, or agent version.

## Notes

- The source requires full-context logging of prompts and tool outputs; it does not discuss redaction or retention of sensitive data on this page.
- Source: https://docs.cloud.google.com/architecture/framework/perspectives/agentic-ai/reliability (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [agentic-ai-reliability-fault-tolerance.md](./agentic-ai-reliability-fault-tolerance.md)
- [agentic-ai-reliability-deterministic-boundaries.md](./agentic-ai-reliability-deterministic-boundaries.md)
