---
source: https://docs.cloud.google.com/architecture/hybrid-multicloud-patterns-and-practices
---

# Hybrid and multicloud architecture patterns

Second of three documents. It discusses common hybrid and multicloud architecture patterns, the scenarios they suit, and best practices for deploying them in Google Cloud. It splits the patterns into distributed and redundant categories and ties pattern selection to a deployment archetype.

## Signature / Usage

### What an architecture pattern is

- "An architecture pattern is a repeatable way to structure multiple functional components of a technology solution, application, or service to create a reusable solution that addresses certain requirements or use cases."
- A cloud-based solution is often made of several distinct, distributed cloud services; each service is a functional component. An application can likewise consist of tiers, modules or services.
- Every enterprise has a unique portfolio of workloads with its own requirements and constraints; you tailor the architecture, but can rely on common patterns for the foundational architecture.
- To define a pattern for an application or solution, identify:
  - The components of the solution or application.
  - The expected functions of each component (for example frontend functions for a graphical user interface, backend functions for data access).
  - How the components communicate with each other and with external systems or users (well-defined interfaces or APIs; asynchronous or synchronous, request-response, or queue-based models).

### Two main categories

- Distributed architecture patterns: rely on a distributed deployment of workloads or application components, running an application (or specific components) in the computing environment that suits the pattern best, to capitalize on the different properties of distributed and interconnected environments.
- Redundant architecture patterns: based on redundant deployments of workloads; the same applications and components are deployed in multiple computing environments. The goal is to increase the performance capacity or resiliency of an application, or to replicate an existing environment for development and testing.

### Deployment archetype

- When you implement the selected pattern, use a suitable deployment archetype: zonal, regional, multi-regional, or global. This forms the basis for application-specific deployment architectures.
- Each archetype defines a combination of failure domains within which an application can operate. They can encompass one or more Google Cloud zones or regions, and can be expanded to include on-premises data centers or failure domains in other cloud providers.

## Options / Props

| Category | Pattern | Page |
|----------|---------|------|
| Distributed | Distributed architecture patterns (shared design considerations) | [distributed-patterns.md](./distributed-patterns.md) |
| Distributed | Tiered hybrid pattern | [tiered-hybrid-pattern.md](./tiered-hybrid-pattern.md) |
| Distributed | Partitioned multicloud pattern | [partitioned-multicloud-pattern.md](./partitioned-multicloud-pattern.md) |
| Distributed | Analytics hybrid and multicloud pattern | [analytics-hybrid-multicloud-pattern.md](./analytics-hybrid-multicloud-pattern.md) |
| Distributed | Edge hybrid pattern | [edge-hybrid-pattern.md](./edge-hybrid-pattern.md) |
| Redundant | Environment hybrid pattern | [environment-hybrid-pattern.md](./environment-hybrid-pattern.md) |
| Redundant | Business continuity hybrid and multicloud patterns | [business-continuity-patterns.md](./business-continuity-patterns.md) |
| Redundant | Cloud bursting pattern | [cloud-bursting-pattern.md](./cloud-bursting-pattern.md) |

## Notes

- Deployment archetypes are documented at https://docs.cloud.google.com/architecture/deployment-archetypes; Google Cloud zones and regions at https://docs.cloud.google.com/architecture/infra-reliability-guide/building-blocks#regions_and_zones.
- Source: https://docs.cloud.google.com/architecture/hybrid-multicloud-patterns-and-practices (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [hybrid-multicloud-patterns.md](./hybrid-multicloud-patterns.md)
- [distributed-patterns.md](./distributed-patterns.md)
