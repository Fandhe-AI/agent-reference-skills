---
source: https://docs.cloud.google.com/architecture/framework/performance-optimization/promote-modular-design
---

# Promote modular design

This performance optimization principle promotes modular components and clear interfaces that enable flexible scaling, independent updates, and future component separation.

## Signature / Usage

### Principle overview

- Understand dependencies between application components and system components to design a scalable system.
- Modular design enables flexibility and resilience whether a monolithic or microservices architecture was initially deployed. Decompose the system into well-defined, independent modules with clear interfaces so individual components scale to specific demands.
- Targeted scaling optimizes resource use and reduces cost: provision only necessary resources per component (fewer for less-demanding ones); add resources during high traffic to maintain user experience; remove under-utilized resources without compromising performance.
- Modularity also enhances maintainability: smaller, self-contained units are easier to understand, debug, and update.
- Trade-off: increased communication between modules can introduce latency and overhead. Strive for balance; "a highly modular design might not be universally suitable", and when performance is critical a more tightly coupled approach might be appropriate. System design is an iterative process; continuously review and refine the modular design.

### Design for loose coupling

- Independent components with minimal dependencies help build scalable and resilient applications.
- When planning service boundaries, consider availability and scalability requirements; a component with different requirements can be a standalone service.
- Implement a plan for graceful failures for less-important subprocesses or services that don't affect the response time of the primary services.

### Design for concurrency and parallelism

- Support multiple tasks concurrently (multiple user requests, background jobs while users interact). Break large tasks into smaller chunks processed at the same time by multiple service instances.
- Task concurrency lets you use autoscaling to increase resource allocation in Compute Engine, Google Kubernetes Engine, BigQuery (slot autoscaling), and Spanner.

### Balance modularity for flexible resource allocation

Where possible, ensure each component uses only the necessary resources (memory, storage, processing power) for specific operations. Over-allocation causes unnecessary costs; under-allocation can compromise performance.

### Use well-defined interfaces

Ensure modular components communicate through clear, standardized interfaces (like APIs and message queues) to reduce overhead from translation layers or extraneous traffic.

### Use stateless models

A stateless model handles each request independently of previous requests. It facilitates scalability and recoverability because you can grow, shrink, or restart the service without losing data needed by in-progress requests or processes.

### Choose complementary technologies

Choose technologies that complement the modular design; evaluate programming languages, frameworks, and databases for their modularity support.

## Options / Props

| Recommendation | Key point |
| --- | --- |
| Design for loose coupling | Independent components, minimal dependencies; graceful failure plan for less-important services |
| Design for concurrency and parallelism | Chunk large tasks; enables autoscaling in Compute Engine, GKE, BigQuery, Spanner |
| Balance modularity for flexible resource allocation | Per-component resources, avoid over- and under-allocation |
| Use well-defined interfaces | Standardized APIs and message queues |
| Use stateless models | Independent requests; grow, shrink, restart without data loss |
| Choose complementary technologies | Evaluate languages, frameworks, databases for modularity support |

## Notes

- The table in Options / Props summarizes the source's prose; the source has no such table.
- Source: https://docs.cloud.google.com/architecture/framework/performance-optimization/promote-modular-design (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [performance-optimization.md](./performance-optimization.md)
- [elasticity.md](./elasticity.md)
