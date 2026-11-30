---
source: https://docs.cloud.google.com/architecture/hybrid-multicloud-patterns-and-practices/business-continuity-patterns
---

# Business continuity hybrid and multicloud patterns

Use redundant deployments of the same applications in multiple computing environments to increase reliability: a public cloud environment serves as failover or disaster recovery (DR) environment for on-premises production (business continuity hybrid), or one cloud is DR for another (business continuity multicloud).

## Signature / Usage

### Why

- The main driver is helping an organization be resilient and continue business operations during and after failure events. Replicating systems and data over multiple geographical regions and avoiding single points of failure minimizes the risk of a natural disaster affecting local infrastructure. Other failure scenarios: severe system failure, a cybersecurity attack, or a system configuration error.
- System reliability is influenced by performance, resilience, uptime availability, security and user experience, among others (see the reliability pillar of the Well-Architected Framework and the building blocks of reliability in Google Cloud).
- Business continuity: the ability to continue key business functions or services at predefined acceptable levels after a disruptive event. Disaster recovery is a subset of business continuity, focused on getting IT systems that support critical business functions operational as soon as possible after a disruption.
- When creating DR strategies, the business impact analysis should define two key metrics: recovery point objective (RPO) and recovery time objective (RTO). See the Disaster recovery planning guide.
- Smaller RPO and RTO targets mean faster recovery with minimal data loss but higher cost: redundant systems with near real-time data replication that operate at the same scale after a failure add complexity, administrative overhead and cost.
- The choice of DR strategy or pattern should be driven by a business impact analysis (a few minutes of downtime may far exceed DR cost for financial services; other industries might sustain hours of downtime without significant effect).

### The hybrid pattern

- With mission-critical systems on-premises, one DR approach is standby systems in a second data center in a different region. "A more cost-effective approach, however, is to use a public cloud-based computing environment for failover purposes" (the main driver of the business continuity hybrid pattern). The cloud lets you turn off some DR infrastructure when not in use; for a lower cost DR solution, the business accepts a potential increase in RPO and RTO values.

### The multicloud variant

- The business continuity multicloud pattern is "a less common (and rarely required) variant": production uses one cloud provider and DR uses another. Copies of workloads across providers might increase availability beyond a multi-region deployment.
- Evaluate multi-cloud DR versus one provider with different regions on: manageability; security; overall feasibility; cost (potential outbound data transfer charges from more than one provider can be costly with continuous inter-cloud communication; high traffic when replicating databases; TCO and the cost of managing inter-cloud network infrastructure).
- The source notes that Cross-Cloud Interconnect might help lower TCO and reduce complexity for inter-cloud connectivity (it links "Announcing Cross-Cloud Interconnect: seamless connectivity to all your clouds").
- If data must stay in your country for regulatory reasons, a second cloud provider also in your country can be a DR option, assuming there is no option to use an on-premises environment for a hybrid setup. To avoid rearchitecting, ideally the second provider offers all required capabilities and services in-region.

### Design considerations

- DR expectation: the RPO and RTO targets should drive DR architecture and build planning.
- Solution architecture: replicate the existing on-premises functions and capabilities to meet DR expectations; assess the feasibility and viability of rehosting, refactoring or rearchitecting applications to provide the same (or more optimized) functions and performance in the cloud.
- Design and build: building a landing zone is almost always a prerequisite to deploying enterprise workloads in the cloud.
- DR invocation (validate answers through testing):
  - What triggers a DR scenario (for example failure of specific functions or systems in the primary site)?
  - How is failover invoked: manual approval, or automated to achieve a low RTO target?
  - How should failure detection and notification be designed to invoke failover in line with the expected RTO?
  - How is traffic rerouted to the DR environment after failure detection?
- Testing: thoroughly test and evaluate failover to DR against RPO and RTO expectations; repeat tests whenever a change or update is made to the process or technology solution.
- Team skills: one or more technical teams must have the skills to build, operate and troubleshoot the production workload in the cloud, unless a third party manages the environment.

### Advantages

- Google Cloud has many regions; back up or replicate data to a different site within the same continent or on a different continent.
- Cloud Storage dual-region or multi-region buckets store data redundantly in at least two separate geographic regions, replicated using default replication. Dual-region buckets provide geo-redundancy for business continuity and DR plans, and objects in dual-regions can optionally use turbo replication to replicate faster with a lower RPO. Multi-region replication provides redundancy across multiple regions within the geographic boundary of the multi-region.
- Options to reduce capital and operating expenses of a DR: stopped VM instances only incur storage costs and are substantially cheaper than running VM instances, which lets you minimize the cost of maintaining cold standby systems; pay-per-use means paying only for storage and compute capacity actually used; elasticity such as autoscaling scales the DR environment as needed.
- Example: an on-premises production application uses recovery components on Google Cloud with Compute Engine, Cloud SQL and Cloud Load Balancing. The database is pre-provisioned using a VM-based database or a managed database like Cloud SQL for faster recovery with continuous data replication; Compute Engine VMs can be launched from pre-created snapshots to reduce cost during normal operations; after a failure, DNS needs to point to the Cloud Load Balancing external IP address.
- To have the application operational in the cloud, the web and application VMs must be provisioned. Depending on the targeted RTO and company policies, invoking DR, provisioning the workload and rerouting traffic can be done manually or automatically. To speed up and automate provisioning, consider infrastructure as code; Cloud Build can automatically apply Terraform manifests (see Managing infrastructure as code with Terraform, Cloud Build, and GitOps).

### Best practices

- Create a disaster recovery plan that documents infrastructure along with failover and recovery procedures.
- Based on the business impact analysis and required RPO and RTO targets:
  - Decide whether backing up data to Google Cloud is sufficient, or whether another DR strategy (cold, warm, or hot standby systems) is needed.
  - Define the services and products usable as building blocks for the DR plan.
  - Frame the applicable DR scenarios for applications and data as part of the selected strategy.
- Consider the handover pattern when only backing up data; otherwise the meshed pattern might be a good option to replicate the existing environment network architecture.
- Minimize dependencies between systems in different environments, particularly synchronous communication (can slow performance and decrease overall availability).
- Avoid the split-brain problem. With bidirectional data replication across environments, if the two lose communication each may conclude the other is unavailable and that it has exclusive access to the data, leading to conflicting modifications. Two common ways to avoid it:
  - Use a third computing environment so systems can check for a quorum before modifying data.
  - Allow conflicting data modifications to be reconciled after connectivity is restored.
  - With SQL databases, avoid split-brain by making the original primary instance inaccessible before clients start using the new primary instance (see Cloud SQL database disaster recovery).
- Ensure CI/CD systems and artifact repositories don't become a single point of failure; you must still be able to deploy releases or apply configuration changes when one environment is unavailable.
- Make all workloads portable (where supported and feasible) when using standby systems so systems remain consistent across environments; containers and Kubernetes (GKE) can simplify build and operations.
- Integrate the deployment of standby systems into your CI/CD pipeline so application versions and configurations are consistent across environments.
- Configure DNS with a reasonably short time to live value so you can reroute users to standby systems when a disaster occurs.
- Select the DNS policy and routing policy that align with your architecture; multiple regional load balancers can be combined with DNS routing policies to create global load-balancing architectures for different use cases, including hybrid setups.
- Use multiple DNS providers to improve availability and resiliency and to simplify deployment or migration of hybrid applications with dependencies across on-premises and cloud. Google Cloud offers an open source solution based on octoDNS to set up and operate multiple DNS providers (see Multi-provider public DNS using Cloud DNS).
- Use load balancers with standby systems for automatic failover; "Keep in mind that load balancer hardware can fail."
- Use Cloud Load Balancing instead of hardware load balancers for some scenarios of this pattern: internal or external client requests can be redirected to the primary or DR environment based on metrics such as weight-based traffic splitting (see Traffic management overview for global external Application Load Balancer).
- Consider Cloud Interconnect or Cross-Cloud Interconnect if outbound data transfer volume from Google Cloud toward the other environment is high; Cloud Interconnect can optimize connectivity performance and might reduce outbound data transfer charges for traffic that meets certain conditions.
- Consider preferred partner solutions on Google Cloud Marketplace for data backups, replication and other tasks that meet your RPO and RTO targets.
- Test and evaluate DR invocation scenarios to understand how readily the application can recover compared with the target RTO value.
- Encrypt communications in transit; options at the connectivity layer include VPN tunnels, HA VPN over Cloud Interconnect, and MACsec for Cloud Interconnect.

## Notes

- DR planning in depth (patterns, building blocks) is in the disaster recovery guides; backups and Backup and DR belong to `gcp-storage`, Cloud DNS / Interconnect to `gcp-networking`, Cloud Load Balancing to `gcp-load-balancing`, Terraform / Cloud Build to `gcp-iac` / `gcp-devops`.
- Source inconsistency: the source says "Stopped VM instances only incur storage costs"; the Compute Engine documentation (https://docs.cloud.google.com/compute/docs/instances/stop-start-instance, retrieved 2026-11-30) states that after a stop you still pay for attached disks, disk snapshots and external IP addresses. Include disks, snapshots and reserved external IP addresses in the cold standby cost estimate, and release what you no longer need. Compute Engine is covered by gcp-compute.
- Source: https://docs.cloud.google.com/architecture/hybrid-multicloud-patterns-and-practices/business-continuity-patterns (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [environment-hybrid-pattern.md](./environment-hybrid-pattern.md)
- [cloud-bursting-pattern.md](./cloud-bursting-pattern.md)
- [distributed-patterns.md](./distributed-patterns.md)
