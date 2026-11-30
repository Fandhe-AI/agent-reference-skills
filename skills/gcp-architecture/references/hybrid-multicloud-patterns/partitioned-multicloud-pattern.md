---
source: https://docs.cloud.google.com/architecture/hybrid-multicloud-patterns-and-practices/partitioned-multicloud-pattern
---

# Partitioned multicloud pattern

Combines multiple public cloud environments operated by different cloud service providers, so an application can be deployed in the optimal computing environment given the multicloud drivers and considerations.

## Signature / Usage

### Two ways to build it

- Composite architecture: deploy application components in different public cloud environments. It is the same approach as the tiered hybrid pattern, but uses at least two cloud environments instead of on-premises plus a public cloud; a single workload or application uses components from more than one cloud.
- Deploy different applications on different public cloud environments. Business drivers for this second approach (non-exhaustive):
  - Fully integrating applications hosted in disparate clouds during a merger and acquisition between two enterprises.
  - Promoting flexibility and diverse cloud preferences: organizational units choose the provider that best suits their needs.
  - Operating in a multi-regional or global cloud deployment: when data residency regulations apply in specific regions or countries and the primary provider has no cloud region there, choose from the available providers in that location.

### Portability

- Optionally maintain the ability to shift workloads between public clouds; then portability is a key requirement. To move workloads between environments you must abstract away the differences between them.
- Using GKE you can design a solution to multicloud complexity with consistent governance, operations and security postures (see GKE Multi-Cloud).
- Example: connect Google Cloud with Oracle Cloud Infrastructure (OCI) using a private Cloud Interconnect to combine OCI components with Google Cloud resources. Cross-Cloud Interconnect provides high-bandwidth dedicated connectivity between Google Cloud and other supported cloud service providers for high inter-cloud traffic volume.

### Advantages

Perform a detailed feasibility assessment of each potential benefit, considering direct or indirect challenges and your ability to navigate them. Long-term growth of applications or services can introduce complexities that outweigh the initial benefits.

- Reduce vendor lock-in by distributing applications across providers, with the ability to change plans (to some extent). Open Cloud brings Google Cloud capabilities like GKE to different physical locations.
- For regulatory reasons, serve a segment of users and data from a country where Google Cloud doesn't have a cloud region.
- Reduce latency and improve user experience where the primary provider has no cloud region or point of presence; especially useful with high-capacity, low-latency multicloud connectivity such as Cross-Cloud Interconnect and CDN Interconnect with a distributed CDN.
- Choose among the best services the other cloud providers offer.
- Facilitate and accelerate merger and acquisition scenarios where applications of the two enterprises are hosted in different public clouds.

### Best practices

- Start by deploying a non-mission-critical workload; this initial deployment in the secondary cloud can serve as a pattern for future deployments or migrations. Probably not applicable if the workload is legally or regulatorily required to reside in a specific region where the primary provider has no region.
- Minimize dependencies between systems in different public clouds, particularly synchronous communication (can slow performance, decrease availability, incur outbound data transfer charges).
- To abstract away environment differences, consider containers and Kubernetes where supported by the applications and feasible.
- Keep CI/CD pipelines and tooling for deployment and monitoring consistent across clouds.
- Select the optimal network architecture pattern. Communication must be fine-grained and controlled; use secure APIs to expose components. Consider the meshed architecture pattern or one of the gated networking patterns, based on business and technical requirements.
- Design for end-to-end high availability (HA), low latency and appropriate throughput.
- Encrypt all communications in transit. If encryption is required at the connectivity layer, options depend on the hybrid connectivity solution: VPN tunnels, HA VPN over Cloud Interconnect, and MACsec for Cross-Cloud Interconnect.
- If you use multiple CDNs and populate your other CDN with large data files from Google Cloud, consider CDN Interconnect links between Google Cloud and supported providers to optimize this traffic and potentially its cost.
- Extend your identity management solution between environments so systems can authenticate securely across boundaries.
- Use Cloud Load Balancing to balance requests across Google Cloud and another cloud platform (see Routing traffic to an on-premises location or another cloud). If outbound data transfer volume toward other environments is high, consider Cross-Cloud Interconnect.
- Where applicable, deploy an API gateway or proxy as a unifying facade across backends with inconsistent protocols, APIs and authentication: additional security measures; shields client apps and services from backend code changes; audit trails for cross-environment communication; intermediate communication layer between legacy and modernized services. Apigee and Apigee hybrid host and manage gateways across on-premises, edge, other clouds and Google Cloud.
- In some cases Cloud Load Balancing with an API gateway provides a robust, secure solution for managing and distributing API traffic across multiple regions: multi-region failover for Apigee API runtimes in different regions; increasing performance with Cloud CDN; WAF and DDoS protection through Google Cloud Armor.
- Use consistent tools for logging and monitoring across clouds where possible; open source monitoring systems are an option (see Hybrid and multicloud monitoring and logging patterns).
- If the components of a single application are deployed in more than one cloud, see the best practices for the tiered hybrid pattern.

## Notes

- Cross-Cloud Interconnect, CDN Interconnect and Cloud Interconnect belong to `gcp-networking`; GKE Multi-Cloud to `gcp-gke`; Apigee to `gcp-apigee` (API proxies and policies) and `gcp-apigee-ops` (provisioning, networking and Apigee hybrid).
- GKE Multi-Cloud: GKE on AWS (https://docs.cloud.google.com/kubernetes-engine/multi-cloud/docs/aws/deprecations/deprecation-announcement) and GKE on Azure (https://docs.cloud.google.com/kubernetes-engine/multi-cloud/docs/azure/deprecations/deprecation-announcement) will no longer be supported on March 17, 2027, with maintenance mode from March 17, 2025 and APIs disabled at the end of support; to keep using Google Cloud features, those pages point to GKE attached clusters (retrieved 2026-11-30). Plan a migration instead of adopting GKE on AWS or GKE on Azure for this pattern. GKE Multi-Cloud is covered by gcp-gke.
- Source: https://docs.cloud.google.com/architecture/hybrid-multicloud-patterns-and-practices/partitioned-multicloud-pattern (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [tiered-hybrid-pattern.md](./tiered-hybrid-pattern.md)
- [distributed-patterns.md](./distributed-patterns.md)
- [drivers.md](./drivers.md)
