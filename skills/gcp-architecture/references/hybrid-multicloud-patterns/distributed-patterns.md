---
source: https://docs.cloud.google.com/architecture/hybrid-multicloud-patterns-and-practices/distributed-patterns
---

# Distributed architecture patterns

Design considerations shared by all distributed deployment patterns (tiered hybrid, partitioned multicloud, analytics hybrid and multicloud, edge hybrid): latency, temporary versus final state, reliability, connectivity, manageability, cost, data movement and security.

## Signature / Usage

- When migrating from a non-hybrid or non-multicloud environment, first consider the constraints of existing applications and how they could lead to application failure. This matters more when applications or components operate in a distributed manner across environments. Develop a plan to avoid or overcome the constraints, and consider the unique capabilities of each computing environment.
- Different architecture patterns can be applied to different applications; multiple applications with different hybrid and multicloud patterns can operate at the same time.
- Priority and effect of each consideration vary with the target solution and business objectives.

### Latency

- In any pattern that distributes application components (frontends, backends, microservices) across environments, communication latency can occur. It is influenced by the hybrid network connectivity (Cloud VPN and Cloud Interconnect) and the geographical distance between the on-premises site and cloud regions, or between cloud regions in a multicloud setup.
- Assess the latency requirements of applications and their sensitivity to network delays. "Applications that can tolerate latency are more suitable candidates for initial distributed deployment."

### Temporary versus final state architecture

- Analyze the type of architecture and its intended duration during planning, for cost, scale and performance implications.
- For long-term or permanent hybrid or multicloud architectures, consider Cloud Interconnect. To reduce outbound data transfer costs and optimize hybrid connectivity network performance, Cloud Interconnect discounts outbound data transfer charges that meet the discounted data transfer rate conditions (see the Interconnect pricing page).

### Reliability

- Deploying redundant components across multiple zones in a single region, or across multiple regions with switchover capabilities, increases resiliency in Google Cloud. Redundancy is a key element of availability. For distributed hybrid and multicloud applications, maintain a consistent level of availability.
- For on-premises or other cloud environments, consider what hardware or software redundancy with failover mechanisms the applications and components need.
- Consider the availability of a service across all components and supporting infrastructure, including hybrid connectivity availability, across all environments ("composite availability"). Depending on dependencies, composite availability might be higher or lower than that of an individual service or component.
- To reach the wanted reliability, define clear reliability metrics and design applications to self-heal and endure disruptions across environments. See Define reliability based on user-experience goals (Well-Architected Framework reliability pillar).

### Hybrid and multicloud connectivity

- The communication requirements between distributed components should influence the choice of hybrid network connectivity option. Each option has advantages and disadvantages and drivers such as cost, traffic volume, security. See the connectivity design considerations of the secure networking patterns (https://docs.cloud.google.com/architecture/hybrid-multicloud-secure-networking-patterns/design-considerations).

### Manageability

- Consistent and unified management and monitoring tools are essential for successful hybrid and multicloud setups (with or without workload portability). In the short term they can add development, testing and operations costs.
- The more cloud providers you use, the more complex managing the environments becomes; vendors differ in features, tools, SLAs and APIs. Weigh strategic advantages against short-term complexity versus long-term benefits.

### Cost

- Each CSP has its own billing metrics and tools. For visibility and unified dashboards, consider multicloud cost management and optimization tooling. Products, pricing, discounts and management tools of each provider can create cost inconsistencies.
- "We recommend having a single, well-defined method for calculating the full costs of cloud resources, and to provide cost visibility." For example, combine billing data from the providers and use the Looker Cloud Cost Management Block for a centralized view of multicloud costs.
- Also use FinOps practice to make costs visible: a central team can delegate resource optimization decisions to the other teams to encourage individual accountability, while standardizing the process, reporting and tooling for cost optimization. See Well-Architected Framework: Cost optimization.

### Data movement

- Identify business use cases, the data that powers them and how it is classified (for regulated industries). Consider how data storage, sharing and access across environments might affect application performance and data consistency; these factors might influence the application and data pipeline architecture.
- Google Cloud's data movement options let businesses adopt hybrid and multicloud architectures "without compromising simplicity, efficiency, or performance".

### Security

- When migrating to the cloud, consider cloud-first security capabilities such as consistency, observability and unified security visibility. Each public cloud provider has its own approach, best practices and capabilities; analyze and align them to build a standard, functional security architecture. Strong IAM controls, data encryption, vulnerability scanning and compliance with industry regulations are also important.
- Analyze these considerations when planning a migration strategy to minimize complexity as applications or traffic grow.
- "Designing and building a landing zone is almost always a prerequisite to deploying enterprise workloads in a cloud environment." A landing zone helps deploy, use and scale cloud services more securely across areas including identities, resource management, security and networking (see Landing zone design in Google Cloud).

## Options / Props

| Distributed pattern | Page |
|---------------------|------|
| Tiered hybrid pattern | [tiered-hybrid-pattern.md](./tiered-hybrid-pattern.md) |
| Partitioned multicloud pattern | [partitioned-multicloud-pattern.md](./partitioned-multicloud-pattern.md) |
| Analytics hybrid and multicloud pattern | [analytics-hybrid-multicloud-pattern.md](./analytics-hybrid-multicloud-pattern.md) |
| Edge hybrid pattern | [edge-hybrid-pattern.md](./edge-hybrid-pattern.md) |

## Notes

- The connectivity design considerations are in the `hybrid-multicloud-secure-networking` category of this skill (`design-considerations.md`); Cloud VPN / Cloud Interconnect setup belongs to `gcp-networking`, landing zone design to the landing zone pages of this skill.
- Source: https://docs.cloud.google.com/architecture/hybrid-multicloud-patterns-and-practices/distributed-patterns (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [hybrid-multicloud-patterns-and-practices.md](./hybrid-multicloud-patterns-and-practices.md)
- [tiered-hybrid-pattern.md](./tiered-hybrid-pattern.md)
