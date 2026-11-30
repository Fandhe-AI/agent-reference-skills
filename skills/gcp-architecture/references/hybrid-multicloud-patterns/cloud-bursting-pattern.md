---
source: https://docs.cloud.google.com/architecture/hybrid-multicloud-patterns-and-practices/cloud-bursting-pattern
---

# Cloud bursting pattern

Use a private computing environment for the baseline load and burst to the cloud temporarily when extra capacity is needed. It relies on redundant deployment of applications across environments to increase capacity, resiliency, or both. It generally suits batch workloads better than interactive ones.

## Signature / Usage

### The pattern

- Internet applications can see extreme usage fluctuations; many enterprises instead deal with bursty batch or CI/CD jobs. Overprovisioning a data center for bursts might not be cost effective; stretching batch jobs over longer periods helps, but delaying isn't practical if jobs are time sensitive.
- Key drivers: saving money and reducing the time and effort to respond to scale requirement changes. You only pay for resources used when handling extra loads, avoiding overprovisioning, and can scale on-demand cloud resources to fit demand and predefined metrics, which might avoid service interruptions in peak periods.
- A potential requirement is workload portability: abstract away differences between environments. Kubernetes gives consistency at the workload level across diverse infrastructures (see GKE hybrid environment reference architecture).

### Design considerations

The pattern applies to interactive and batch workloads; for interactive workloads you must decide how to distribute requests across environments:

- Route user requests to a load balancer in the existing data center, which distributes across local and cloud resources. This requires the load balancer (or another on-premises system) to also track resources allocated in the cloud and initiate automatic upscaling or downscaling. You can decommission all cloud resources during low activity, but tracking mechanisms might exceed the capabilities of your load balancer solutions and increase complexity.
- Instead, use Cloud Load Balancing with a hybrid connectivity network endpoint group (NEG) backend to route internal or external client requests to backends both on-premises and in Google Cloud, based on metrics such as weight-based traffic splitting. You can also scale backends in Google Cloud based on load balancing serving capacity. Extra benefits: Google Cloud Armor DDoS protection, WAF, and caching content at the cloud edge with Cloud CDN. "However, you need to size the hybrid network connectivity to handle the additional traffic."
- Workload portability: an application might be portable with minimal changes for workload consistency, but that doesn't mean it performs the same in both environments. Differences in underlying compute, infrastructure security capabilities, networking infrastructure and proximity to dependent services typically determine performance; testing gives accurate visibility into expectations.
- Without portability, you can use cloud infrastructure services to build an environment to host the applications. Approaches when traffic is redirected at peak demand: use consistent tooling to monitor and manage both environments; ensure consistent workload versioning and current data sources; you might need automation to provision the cloud environment and reroute traffic when demand increases.
- If you shut down all Google Cloud resources during low demand, DNS routing policies as the primary means of traffic load balancing might not be optimal because resources need time to initialize and DNS updates propagate slowly. As a result, users might be routed to the cloud environment when no resources are available to process requests, or keep being routed on-premises while DNS updates propagate.
- Cloud DNS lets you choose the DNS policy and routing policy matching your architecture, such as geolocation DNS routing policies. Cloud DNS also supports health checks for internal passthrough Network Load Balancer and internal Application Load Balancer, which can be incorporated into the hybrid DNS setup. In some scenarios you can distribute client requests with health checks on Google Cloud, for example with internal Application Load Balancers or cross-region internal Application Load Balancers: Cloud DNS checks the overall health of the internal Application Load Balancer, which itself checks backend instances.
- Cloud DNS split horizon: setting DNS responses or records according to the location or network of the query originator for the same domain name; commonly used when an application offers both a private and a public experience, and also helps distribute traffic load across environments.
- "Given these considerations, cloud bursting generally lends itself better to batch workloads than to interactive workloads."

### Advantages

- Reuse existing investments in data centers and private computing environments, permanently or until equipment is due for replacement (when a full migration might be considered).
- No need to maintain excess capacity for peaks, so you might increase utilization and cost effectiveness of private environments.
- Run batch jobs in a timely fashion without overprovisioning compute resources.

### Best practices

- To let cloud workloads access resources like on-premises workloads, use the meshed pattern with the least privileged security access principle. If the workload design permits it, allow access only from the cloud to the on-premises environment, not the other way round.
- Minimize inter-environment latency by picking a Google Cloud region geographically close to the private environment (see Best practices for Compute Engine regions selection).
- When bursting batch workloads only, reduce the attack surface by keeping all Google Cloud resources private. Disallow any direct internet access to them, even if Google Cloud external load balancing provides the entry point to the workload.
- Select the DNS policy and routing policy that suit the architecture pattern:
  - The design of the DNS policies can be applied permanently or when extra capacity is needed during peak demand.
  - Geolocation DNS routing policies can give a global DNS endpoint for regional load balancers (including hybrid applications using Google Cloud alongside an on-premises deployment where a Google Cloud region exists).
  - Use split horizon DNS to provide different records for the same DNS queries (for example internal versus external clients); see reference architectures for hybrid DNS.
- Configure DNS with a reasonably short time to live value so users can be rerouted when extra capacity in the cloud is needed.
- For jobs that aren't highly time critical and don't store data locally, consider Spot VM instances, which are substantially cheaper than regular VM instances. A prerequisite: if the VM job is preempted, the system must be able to automatically restart the job.
- Use containers for workload portability where applicable; GKE can be a key enabling technology.
- Monitor any traffic sent from Google Cloud to a different environment; it is subject to outbound data transfer charges.
- For long-term use with high outbound data transfer volume, consider Cloud Interconnect (can optimize connectivity performance and might reduce outbound transfer charges for traffic that meets certain conditions).
- When Cloud Load Balancing is used, use its application capacity optimization abilities where applicable, to address capacity challenges in globally distributed applications.
- Authenticate people by establishing common identity between environments.
- Encrypt all communications in transit ("highly recommended"); options at the connectivity layer include VPN tunnels, HA VPN over Cloud Interconnect, and MACsec for Cloud Interconnect.

## Notes

- Cloud Load Balancing hybrid NEGs belong to `gcp-load-balancing`; Cloud DNS, Cloud Interconnect to `gcp-networking`; Spot VMs to `gcp-compute`.
- Source inconsistency: the source says the hybrid connectivity NEG backend has "several additional benefits, such as taking advantage of Google Cloud Armor DDoS protection capabilities, WAF, and caching content at the cloud edge using Cloud CDN"; the Cloud Load Balancing documentation (https://docs.cloud.google.com/load-balancing/docs/negs/hybrid-neg-concepts, retrieved 2026-11-30) lists Cloud Armor and Cloud CDN among the uses of hybrid NEGs for public clients through an external Application Load Balancer (global or classic), while hybrid NEGs are also supported on internal Application Load Balancers and on proxy Network Load Balancers. Choose an external Application Load Balancer when the design depends on Cloud Armor or Cloud CDN, and do not assume every hybrid NEG deployment has them. Load balancing is covered by gcp-load-balancing.
- Source: https://docs.cloud.google.com/architecture/hybrid-multicloud-patterns-and-practices/cloud-bursting-pattern (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [environment-hybrid-pattern.md](./environment-hybrid-pattern.md)
- [business-continuity-patterns.md](./business-continuity-patterns.md)
- [distributed-patterns.md](./distributed-patterns.md)
