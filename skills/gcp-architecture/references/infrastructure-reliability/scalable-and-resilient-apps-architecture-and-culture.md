---
source: https://docs.cloud.google.com/architecture/scalable-and-resilient-apps
---

# Patterns for scalable and resilient apps (modular architecture, data stores, DevOps, validation)

Third part of the "Patterns for scalable and resilient apps" distillation: modular architectures (independent services, statelessness, service communication), choosing database and storage technology and caching, DevOps processes and culture, and validating the architecture (resilience and scaling tests).

## Signature / Usage

### Favor modular architectures

- Choose architectures where components can be independently deployed, managed and scaled; this also improves resiliency by eliminating single points of failure.
- Break your app into independent services: loosely coupled, independent services can be released and deployed independently, use different tech stacks and be managed by different teams (the theme of microservices and SOA). When drawing boundaries, availability and scalability requirements are key dimensions: a component with a different availability requirement or scaling profile might be a good candidate for a standalone service.
- Aim for statelessness: a stateless app or service retains no local persistent data or state, so each request is handled independent of previous ones; it can grow, shrink or restart without losing data needed for in-flight work. Statelessness is especially important with an autoscaler because instances, nodes or pods can be created and destroyed unexpectedly. If not all services can be stateless, be explicit about those that require state and keep a clean separation, so stateless services scale straightforwardly while stateful services get a more considered approach.
- Manage communication between services: as service interdependencies grow, avoid a failure of one service causing failures of others (a cascading failure). Reduce traffic to an overloaded or failing service with the circuit breaker pattern, exponential backoffs and graceful degradation; these give overloaded services a chance to recover or handle error states gracefully (see the SRE book chapter on addressing cascading failures). A service mesh (software that links services and decouples business logic from networking) can help manage traffic and typically provides request retries, failovers and circuit breakers.

### Use appropriate database and storage technology

- Some databases and storage types are difficult to scale and make resilient; ensure database choices do not constrain availability and scalability.
- Evaluate your database needs: the independent-services pattern extends to storage, so different storage types for different parts of the app (heterogeneous storage) can be appropriate.
  - Relational databases offer transactions, strong consistency, referential integrity and sophisticated cross-table querying, but are typically hard to scale and need careful management in a high-availability configuration.
  - NoSQL databases typically sacrifice some relational features for increased availability and easier scalability; in terms of the CAP theorem they often choose availability over consistency. Whether NoSQL is appropriate often comes down to the required degree of consistency: if the data model does not require all RDBMS features and can be eventually consistent, NoSQL might offer more availability and scalability.
  - Relational and non-relational databases are often complementary; using both strategically harnesses the strengths of each.
  - Spanner is a strongly consistent, highly available, globally distributed database with SQL support. See Google Cloud databases (https://cloud.google.com/products/databases/) for choosing a database.
- Implement caching: a cache's primary purpose is to increase data retrieval performance by reducing the need to access slower storage. It supports scalability by reducing reliance on disk-based storage (requests served from memory have lower latency, usually letting the service handle more requests) and reduces load on downstream services, especially databases. It can increase resiliency through graceful degradation: if the storage layer is overloaded or unavailable the cache can continue handling requests, even though returned data might be incomplete or not up to date, which might be acceptable in certain scenarios. Memorystore for Redis is a fully managed service powered by the Redis in-memory datastore with low-latency access and high throughput; it can be deployed in a high-availability configuration that provides cross-zone replication and automatic failover.

### Modernize your development processes and culture

- DevOps: processes, culture and tooling that promote agility and reduced time-to-market by breaking down silos; DevOps techniques aim to improve software quality and reliability.
- Design for testability: automated testing (unit, integration, system) is essential; testability is a key design criterion. "We recommend that you use unit tests for the bulk of your testing" (quick to execute, straightforward to maintain), and automate higher-level integration and system tests; this is greatly simplified with infrastructure as code because test environments can be created on demand and torn down afterwards. Greater test coverage reduces uncertainty and the potential decrease in reliability from each change. Automated tests on each commit (continuous integration) give fast feedback; tools: Cloud Build, Jenkins.
- Automate your deployments: after CI and test automation, automate deployment (level varies with organization maturity). Choose a deployment strategy that minimizes risk: gradually increase exposure of new versions to larger audiences, verify behavior along the way, and set clear provisions for rollback.
- Adopt SRE practices for dealing with failure: some failure is common in distributed apps at scale; the patterns help the app handle a defective release, unexpected VM termination or a zone-wide infrastructure outage. Unexpected events needing human intervention still occur; structured processes reduce impact and speed resolution, and examining causes and responses helps protect against similar events. Strong incident management and blameless postmortems are key SRE tenets; even a minimum set of guidelines improves resilience; the SRE book appendixes contain templates.

### Validate and review your architecture

- Periodically test and validate resilience and scalability, since user behavior, traffic profiles, business priorities and dependencies change.
- Test your resilience: "the best way to avoid failure is to introduce failure and learn from it". Besides verifying app behavior, ensure expected alerts and metrics are generated. Use a structured approach, introducing basic failures and escalating, validating and documenting behavior at each stage: introduce intermittent failures; block access to dependencies of the service; block all network communication; terminate hosts. With a service mesh such as Istio you can inject faults at the application layer instead of killing pods or machines (delays simulate network latency or an overloaded upstream; aborts mimic upstream failures), or inject corrupting packets at the TCP layer.
- Test your scaling behavior: use automated nonfunctional testing, often coupled with performance or load testing (tools such as `hey`; see "Distributed load testing using Google Kubernetes Engine" for load testing a REST endpoint). Verify key metrics stay within expected levels under varying loads (for example average request latencies for spiky volumes in the web tier; average task-processing time when task volume suddenly increases). Measure that the number of resources created for the test load is within the expected range (for example VMs for backend tasks do not exceed a value). Test edge cases: behavior when maximum scaling limits are reached, and when the service is scaling down and load suddenly increases again.

### Always be architecting

- New products, features and patterns appear constantly and demands grow; keep looking for ways to refine, simplify and improve the architecture; software systems are living things that must adapt to changing priorities (see the "principles for cloud-native architecture" blog post).

## Options / Props

### Resilience test progression (validate and document at each stage)

| Stage | Failure introduced |
| --- | --- |
| 1 | Intermittent failures |
| 2 | Block access to dependencies of the service |
| 3 | Block all network communication |
| 4 | Terminate hosts |

### Relational vs NoSQL as described

| Type | Strengths | Constraints |
| --- | --- | --- |
| Relational | Transactions, strong consistency, referential integrity, sophisticated cross-table querying | Typically hard to scale; need careful management in HA configuration |
| NoSQL | Increased availability and easier scalability | Sacrifice some relational features; often choose availability over consistency |

## Notes

- Source inconsistency: the source says Memorystore for Redis "can be deployed in a high-availability configuration that provides cross-zone replication and automatic failover"; the Memorystore for Redis documentation (https://docs.cloud.google.com/memorystore/docs/redis/high-availability-for-memorystore-for-redis, retrieved 2026-11-30) states that replication is asynchronous, replicas can lag, and acknowledged writes might be lost during a failover. Do not treat the cache as a durable store or assume no data loss on failover; make the application tolerate lost writes. Memorystore is covered by gcp-databases-nosql.
- Source: https://docs.cloud.google.com/architecture/scalable-and-resilient-apps (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Third of three pages distilled from this source page (sections "Favor modular architectures" through "Always be architecting").
- The tables in Options / Props summarize the source's prose; the source has no such tables.
- Product-level setup belongs to gcp-databases-relational, gcp-databases-nosql (Memorystore), gcp-devops (Cloud Build, deployment), gcp-gke and gcp-observability. The source's "Memorystore for Redis" is copied as written; Memorystore products are covered by gcp-databases-nosql.

## Related

- [scalable-and-resilient-apps.md](./scalable-and-resilient-apps.md)
- [scalable-and-resilient-apps-monitoring-and-scaling.md](./scalable-and-resilient-apps-monitoring-and-scaling.md)
- [infra-reliability-guide-design.md](./infra-reliability-guide-design.md)
