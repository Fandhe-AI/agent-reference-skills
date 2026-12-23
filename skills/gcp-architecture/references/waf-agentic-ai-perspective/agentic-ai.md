---
source: https://docs.cloud.google.com/architecture/framework/perspectives/agentic-ai
---

# Well-Architected Framework: Agentic AI perspective

Principles and recommendations to design, build, and manage agentic AI workloads in Google Cloud that meet reliability and cost goals. The audience includes decision makers, architects, administrators, developers, and operators who design, build, deploy, and maintain agentic AI workloads.

## Signature / Usage

The perspective has pillar pages for two pillars of the Well-Architected Framework:

| Pillar | Principle or topic | Page in this skill |
|--------|--------------------|--------------------|
| Reliability | Reliability risks by agent component; deconstruct monolithic agents to contain the impact of failures | [agentic-ai-reliability-decompose-agents.md](./agentic-ai-reliability-decompose-agents.md) |
| Reliability | Build resilient state management and scalable memory | [agentic-ai-reliability-state-and-memory.md](./agentic-ai-reliability-state-and-memory.md) |
| Reliability | Design for fault tolerance and graceful degradation | [agentic-ai-reliability-fault-tolerance.md](./agentic-ai-reliability-fault-tolerance.md) |
| Reliability | Validate and observe reliability under non-deterministic conditions | [agentic-ai-reliability-validate-and-observe.md](./agentic-ai-reliability-validate-and-observe.md) |
| Reliability | Design rigid deterministic boundaries to constrain probabilistic reasoning | [agentic-ai-reliability-deterministic-boundaries.md](./agentic-ai-reliability-deterministic-boundaries.md) |
| Cost optimization | Cost drivers, hosting architecture, token consumption, invocations | [agentic-ai-cost-optimization-hosting-tokens-invocations.md](./agentic-ai-cost-optimization-hosting-tokens-invocations.md) |
| Cost optimization | Financial governance, tool use and environment costs | [agentic-ai-cost-optimization-governance-tools.md](./agentic-ai-cost-optimization-governance-tools.md) |

## Notes

- The overview page lists only the Reliability and Cost optimization pillars for this perspective.
- The table in Signature / Usage groups the source pages by the page split of this skill; the source overview has no table.
- For agentic AI design patterns, architecture components, and reference architectures (not WAF recommendations), see the `agentic-ai-architecture` category of this skill.
- Source: https://docs.cloud.google.com/architecture/framework/perspectives/agentic-ai (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [framework.md](../waf-overview-operations-cost-performance/framework.md)
- [choose-design-pattern-agentic-ai-system-multi-agent-patterns.md](../agentic-ai-architecture/choose-design-pattern-agentic-ai-system-multi-agent-patterns.md)
