---
source: https://docs.cloud.google.com/architecture/framework/perspectives/agentic-ai/reliability
---

# Agentic AI perspective: Reliability, decompose monolithic agents

Reliability principles to design, operate, and scale AI agents, aligned with the reliability pillar. This page covers the reliability risks of each agent component and the first principle: deconstruct monolithic agents to contain the impact of failures. Reliability is described as inversely proportional to the cognitive scope assigned to a single model: a monolithic agent with many tools, competing instructions, and long-horizon tasks is highly susceptible to unhandled exceptions, hallucination cascades, and runaway reasoning that traditional retries cannot resolve.

## Signature / Usage

### Reliability risks by agent component

| Component | What it is | Reliability risks |
|-----------|------------|-------------------|
| Model and orchestration | Foundational LLM plus orchestrator or event-driven choreography | Non-deterministic execution variance; regional model outages; API quota exhaustion (HTTP `429`); latency spikes across multi-turn trajectories; cascading failures across tightly coupled multi-agent topologies |
| Goal and context | The user's objective and the data relevant to the active task | Context window saturation (lost-in-the-middle degradation); desynchronization from live systems of record and real-time feature stores; ambiguous, contradictory, or hostile inputs that corrupt downstream reasoning |
| Memory | Persistence, retrieval, and recall across steps and sessions | State loss on container restarts or scaling; race conditions from unmanaged concurrent state mutations; contamination between volatile scratchpad state and verified long-term knowledge; retrieval store outages |
| Agent tools | Web search, code interpreters, internal enterprise APIs | Malformed schema payloads; unverified pre-conditions and post-conditions (HTTP `200` masking an uncommitted business transaction); silent contract drift; non-idempotent duplicate executions during retries; raw downstream exceptions (HTTP `500`, stack traces) that confuse the model |
| Environment | Sandbox, VM, or containerized workspace running agent code | Compute and memory starvation of the orchestrator during bursty tool execution; static provisioning bottlenecks; shared egress or SNAT port exhaustion caused by runaway sub-agents |
| Harness | System instructions, prompt templates, control flows, termination criteria | Unconstrained reasoning loops (ReAct or inter-agent handoff cycles); flat prompts that drop behavioral invariants as context grows; probabilistic arithmetic or data analysis instead of deterministic code; path wandering when a model dictates procedures instead of a deterministic state machine |
| Guardrails and evaluation | Validation pipelines, safety interception, HITL breakpoints, evaluation and observability | Single-attempt evaluation gaps; silent semantic degradation disguised as HTTP `200` without semantic SLIs or SLOs; missing full-context traces; under-provisioned inline safety proxies; unapproved autonomous execution of low-confidence or irreversible actions without a point-of-no-return breakpoint |

### Deconstruct monolithic agents

Break monolithic workflows into a distributed mesh of specialized, single-responsibility actors with strict modular boundaries, connected through durable, contract-driven communication and isolated at the compute and network layers. The recommendations align with the reliability pillar's principle about highly available systems through resource redundancy.

#### Establish context boundaries and route to specialist agents by using a formal decomposition strategy

- Mandate a decomposition methodology such as domain-driven design (DDD). Partition monolithic instructions and tightly coupled topologies into strictly bounded subdomains, fronted by a lightweight primary orchestrator that interprets intent and routes to specialists by explicit task ownership.
- A single omniscient agent (or a coupled cluster acting as a monolith) is a primary driver of systemic unreliability: it is more likely to hallucinate workflows, apply incorrect business rules, pass invalid parameters between unrelated domains, and create edge cases that automated technical retries cannot resolve.
- Keep each agent or cluster within a single bounded context (cognitive isolation).
- On specialist failure or malformed schema, the orchestrator, a wider orchestration, or a choreography layer detects it and triggers either a localized reflect-and-retry cycle for only the failing component or a predefined domain fallback. The failure stays in that domain and unrelated requests continue.

#### Transition to event-driven architecture and ambient agents for agent choreography

- Move from synchronous point-to-point communication to event-driven architecture on persistent message brokers. Where appropriate, configure ambient agents (background agents that run asynchronously in response to events without human intervention).
- Blocking chains are susceptible to thread exhaustion, gateway timeouts, and cascading failures; a decoupled system can queue and buffer messages during network failures, third-party outages, or heavy inference load.
- If an agent or backend fails, the triggering event stays in the queue and processing resumes later. Combine with durable checkpointing and idempotent tool execution so that redelivered events are safe to reprocess.

#### Standardize horizontal collaboration and vertical tool execution by using open protocols, interfaces, and contracts

- Use open protocols such as Agent2Agent (A2A) for peer collaboration and Model Context Protocol (MCP) for vertical tool execution, instead of one-off integration code or large raw API schemas injected into system prompts.
- With structured error mapping, handoff errors, tool timeouts, and authorization failures arrive as standardized error envelopes and task states, so the orchestrator can parse the failure, apply protocol-aware recovery, and prevent hallucination cascades.

#### Adopt plan-and-solve patterns over unconstrained ReAct loops

- Within one control boundary or tightly coupled cluster, a planner agent generates an explicit DAG of tasks that an orchestrator validates and executes deterministically across execution agents.
- Validate the plan (guardrails, dependencies, logical soundness) before any state-altering tool runs. For high-consequence plans, add redundant plan generation with consensus or a human failsafe breakpoint.
- On a transient error, checkpoint confirmed progress and retry only the failed task.
- Execution bounds still apply in every pattern.

#### Isolate agent malfunctions by using logical and network bulkheads

- A malfunctioning agent can exhaust the token rate limit, database connection pools, and memory quotas; bursty tool calls can exhaust shared SNAT ports or hit external per-IP rate limits, taking down critical agents such as a payment processor.
- Enforce limits per agent or agent cluster: dedicated subnets, isolated execution containers, partitioned token budgets, and dedicated egress gateways with SNAT port pools.

#### Decouple and elastically scale tool execution compute from orchestration

- Run tool code, integration scripts, and data transformations in ephemeral, elastically scaled environments separate from orchestrator compute, so a burst or a leak in a third-party script cannot starve the orchestrator.
- Statically provisioned tool infrastructure becomes a bottleneck; queuing delays cause timeouts that trigger unnecessary retry loops.

#### Implement compensating actions and handlers for distributed state integrity

- Use a saga pattern: pair every state-altering specialist with a compensating action or reversal agent. ACID transactions cannot span independent agent boundaries or reverse external API calls.
- When a chain breaks, compensating handlers run for all previously successful steps in reverse order. Compensating actions must be idempotent.
- Place actions that cannot be compensated (external notifications, irrevocable transfers) after all compensable steps succeed, or gate them behind a point-of-no-return breakpoint.

## Notes

- The source also mentions an ADK guide on triggering actions with ambient agents (https://adk.dev/runtime/ambient-agents/). ADK and Agent Runtime are covered by `gcp-agent-platform`.
- The risk table reorganizes the source's nested list; the source has no such table.
- Source: https://docs.cloud.google.com/architecture/framework/perspectives/agentic-ai/reliability (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [agentic-ai.md](./agentic-ai.md)
- [agentic-ai-reliability-state-and-memory.md](./agentic-ai-reliability-state-and-memory.md)
- [agentic-ai-reliability-fault-tolerance.md](./agentic-ai-reliability-fault-tolerance.md)
