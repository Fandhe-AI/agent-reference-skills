---
source: https://docs.cloud.google.com/architecture/infra-reliability-guide/traffic-load
---

# Manage traffic and load for your workloads in Google Cloud

Traffic- and load-management techniques that improve reliability: capacity planning, autoscaling, load balancing, rate limiting and Network Service Tiers.

## Signature / Usage

### Capacity planning

- Forecast the application load: consider number of users and request rate; historical load trends, seasonal variations, load spikes during special events, and growth from business changes such as expansion to new geographies.
- Estimate capacity requirements: based on the deployment architecture and the performance and reliability objectives, estimate the Google Cloud resources needed (for example for MIGs: size of each MIG, VM machine type, number, type and size of persistent disks). The Google Cloud Pricing Calculator estimates cost.
- Plan adequate redundancy: provide redundancy for every component; for N+1 redundancy every component must have at least one redundant component beyond the minimum needed for the forecast load.
- Benchmark the application: run load tests to determine resource efficiency (the relationship between load and resources such as CPU and memory consumed). Efficiency can deteriorate at exceptionally high load and change over time. Test both normal and peak load, and repeat regularly.
- Manage quotas: Google Cloud service quotas help you control the consumption of cloud resources. Resource quotas define the maximum resources you can create (for example regional GKE clusters in a region); rate quotas limit the number of API requests a service accepts in a period. Quotas can be zonal, regional or global. Review resource quotas and API rate quotas for the services you plan to use, ensure they are sufficient, and request a quota adjustment when required.
- Reserve compute capacity: reservations provide assured capacity in a specific zone for a specified number of VMs of a chosen machine type; a reservation can be specific to a project or shared across projects.
- Monitor utilization, and reassess requirements periodically: after you deploy the required resources, monitor capacity utilization; removing idle resources might optimize cost; reassess considering changes in application behavior, performance and reliability objectives, user load and IT budget.

### Autoscaling

- Redundancy across locations keeps the application available during an outage at one location and gives consistent behavior during load spikes, but can result in inefficient utilization when load is low. Example: a shopping cart component that must process payments for 99.9% of orders within 200 milliseconds after order confirmation.
- Autoscaling manages capacity and maintains the required availability without the overhead of managing redundant resources: it provisions additional resources automatically when load increases (improving availability) and removes unused resources when load is low (reducing cost).
- Services that support autoscaling (examples, not exhaustive):
  - Compute Engine: MIGs scale stateless applications on VMs to match the current load.
  - GKE: cluster autoscaler resizes node pools; in Autopilot mode GKE automatically scales nodes and workloads based on traffic.
  - Cloud Run: scales out to the container instances needed and scales in to zero when there is no load, without configuration.
  - Bigtable: configure a cluster to scale automatically; Bigtable monitors CPU and storage load and adjusts the number of nodes to maintain the target utilization rates you specify.
  - Managed Service for Apache Spark: dynamically scales workload resources such as the number of executors for Apache Spark batch workloads.

### Load balancing

Load balancing improves reliability by routing traffic only to available resources and ensuring individual resources are not overloaded.

- Load-balance internal traffic: also configure load balancing between tiers of the stack, not just external client traffic (for example an internal load balancer between web and application tiers in a 3-tier stack).
- Choose an appropriate load balancer type: to load-balance external traffic to an application distributed across multiple regions, use a global load balancer or multiple regional load balancers (see the benefits and risks of global load balancing in the design page). If backends are in a single region and you do not need the features of global load balancing, use a regional load balancer, which is resilient to zone outages and provides automatic failover to responsive backends in other zones within the region. Consider factors besides availability: geographic control over TLS termination, performance, cost and traffic type ("Choose a load balancer").
- Configure health checks: autoscaling provides capacity, but an application might not be responsive even when VMs are in the `RUNNING` state (for example application software crashed on some VMs). Load-balancing health checks route traffic only to responsive backends. If backends are MIGs, consider an extra layer of health checks to autoheal unavailable VMs: with autohealing configured, the MIG automatically deletes unavailable VMs and creates replacement VMs.

### Rate limiting

- A rapid or sustained load increase can make the application or its resources fail. Causes include malicious requests such as network-based DDoS attacks, or other reasons such as configuration errors in client software. Apply suitable rate-limiting mechanisms, for example quotas for the number of API requests a Google Cloud service can receive.
- Rate limiting can also optimize cost: project-level quotas for specific resources limit the billing the project can incur for them.

### Network Service Tier

- Network Service Tiers optimize connectivity between internet systems and Google Cloud workloads. For applications that serve users globally and have backends in more than one region, choose Premium Tier. Traffic enters the Google network at the PoP closest to the sender, is routed within the Google network to the resource, and outbound traffic exits at the PoP closest to the destination; fewer network hops between users and the nearest PoPs improves users' perception of availability.

## Options / Props

### Autoscaling by service

| Service | Behavior named in the source |
| --- | --- |
| Compute Engine MIGs | Scale stateless applications to match current load |
| GKE | Cluster autoscaler resizes node pools; Autopilot scales nodes and workloads automatically |
| Cloud Run | Scales out as needed; scales to zero with no load |
| Bigtable | Adjusts node count to maintain target CPU and storage utilization |
| Managed Service for Apache Spark | Dynamically scales resources such as executors for batch workloads |

### Quota types

| Type | Meaning |
| --- | --- |
| Resource quota | Maximum resources you can create (for example regional GKE clusters in a region) |
| Rate quota | Limit on API requests sent to a service in a specific period |

## Notes

- Source inconsistency: the source says "For GKE clusters that you provision in the Autopilot mode, GKE automatically scales the nodes and workloads based on the traffic" (also summarized in the Autoscaling by service table); the GKE documentation states that in Autopilot Google manages nodes and node scaling and provisions compute resources from your manifests (https://docs.cloud.google.com/kubernetes-engine/docs/concepts/autopilot-overview, retrieved 2026-12-23), while changing the number of Pod replicas with load is the role of the Horizontal Pod Autoscaler (https://docs.cloud.google.com/kubernetes-engine/docs/concepts/horizontalpodautoscaler, retrieved 2026-12-23). A Deployment with a fixed replica count does not follow traffic in Autopilot; configure a HorizontalPodAutoscaler for the workload. GKE autoscaling is covered by gcp-gke.
- Source: https://docs.cloud.google.com/architecture/infra-reliability-guide/traffic-load (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)
- The tables in Options / Props summarize the source's prose; the source has no such tables.
- Managed Service for Apache Spark was formerly Dataproc.
- Product-level setup belongs to gcp-load-balancing, gcp-compute, gcp-gke, gcp-run, gcp-networking (Network Service Tiers) and gcp-foundation (quotas).

## Related

- [infra-reliability-guide.md](./infra-reliability-guide.md)
- [infra-reliability-guide-design.md](./infra-reliability-guide-design.md)
- [infra-reliability-guide-requirements.md](./infra-reliability-guide-requirements.md)
