---
source: https://docs.cloud.google.com/architecture/hybrid-multicloud-patterns-and-practices/edge-hybrid-pattern
---

# Edge hybrid pattern

Run time- and business-critical workloads locally at the edge of the network while using the cloud for all other workloads, so that the internet link is a noncritical component used for management and for (often asynchronous) data synchronization or upload.

## Signature / Usage

### When it applies

Scenarios where you can't rely on continuous, fast and reliable internet connectivity:

- Sea-going vessels and other vehicles might be connected only intermittently or have only high-latency satellite links.
- Factories or power plants might be connected to the internet, but have reliability requirements that exceed their internet provider's availability claims.
- Retail stores and supermarkets might be connected only occasionally or use links that lack the reliability or throughput for business-critical transactions.

In an edge hybrid architecture the internet link "isn't involved in time or business-critical transactions".

### Advantages

- Inbound traffic (edge to Google Cloud) might be free of charge.
- Business- and time-critical workloads at the edge ensure low latency and self-sufficiency: if internet connectivity fails or is temporarily unavailable, all important transactions can still run, while the cloud serves a significant portion of the overall workload.
- Existing investments in computing and storage equipment can be reused.
- Over time, incrementally reduce the fraction of workloads at the edge and move them to the cloud, by reworking applications or by equipping edge locations with more reliable internet links.
- IoT projects can become more cost-efficient by computing locally and selectively sending data to the cloud, reducing capacity, data transfer, processing and overall costs.
- Edge computing can act as an intermediate communication layer between legacy and modernized services (for example services running a containerized API gateway such as Apigee hybrid), letting legacy systems integrate with modernized services like IoT solutions.

### Best practices

- Unidirectional communication: use the gated ingress pattern. Bidirectional communication: consider the gated egress and gated ingress pattern.
- Many remote edge sites connecting to Google Cloud over the public internet: a software-defined WAN (SD-WAN) solution can be used; you can also use Network Connectivity Center with a third-party SD-WAN router supported by a Google Cloud partner to simplify provisioning and management of secure connectivity at scale.
- Minimize dependencies between systems at the edge and in the cloud; each dependency can undermine the reliability and latency advantages.
- To manage multiple edge locations efficiently, have a centralized management plane and monitoring solution in the cloud.
- Keep CI/CD pipelines and deployment and monitoring tooling consistent across cloud and edge.
- Consider containers and Kubernetes, when applicable and feasible, to abstract away differences among edge locations and between edge and cloud. Kubernetes provides a common runtime layer so workloads can be developed, run and operated consistently, and moved between edge and cloud.
  - To simplify the hybrid setup and operation, you can use Google Distributed Cloud connected for this architecture (if containers are used across the environments). Consider the possible connectivity options for connecting a GKE cluster running on-premises or at the edge to Google Cloud.
- "although some Google Kubernetes Engine (GKE) components might sustain during a temporary connectivity interruption to Google Cloud, don't use a software-only Google Distributed Cloud deployment when it's disconnected from Google Cloud as a nominal working mode." See Impact of temporary disconnection from Google Cloud.
- Where applicable, deploy an API gateway or proxy as a unifying facade over inconsistent protocols, APIs and authentication across backend and edge services: additional security measures; shields client apps from backend code changes; audit trails for cross-environment communication; intermediate communication layer between legacy and modernized services. Apigee and Apigee Hybrid host and manage enterprise-grade and hybrid gateways across on-premises, edge, other clouds and Google Cloud.
- Establish common identity between environments so systems can authenticate securely across boundaries.
- Because exchanged data might be sensitive, ensure all communication is encrypted in transit by using VPN tunnels, TLS, or both.

## Notes

- Network Connectivity Center and SD-WAN connectivity belong to `gcp-networking`; Google Distributed Cloud connected to `gcp-hybrid-migration` (its `edgecontainer` gcloud / REST / IAM to `gcp-networking`); GKE and Google Distributed Cloud (software only) to `gcp-gke`; Apigee to `gcp-apigee` (API proxies and policies) and `gcp-apigee-ops` (provisioning, networking and Apigee hybrid).
- Source: https://docs.cloud.google.com/architecture/hybrid-multicloud-patterns-and-practices/edge-hybrid-pattern (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [distributed-patterns.md](./distributed-patterns.md)
- [analytics-hybrid-multicloud-pattern.md](./analytics-hybrid-multicloud-pattern.md)
