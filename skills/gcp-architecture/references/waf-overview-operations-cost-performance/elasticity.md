---
source: https://docs.cloud.google.com/architecture/framework/performance-optimization/elasticity
---

# Take advantage of elasticity

This performance optimization principle covers elasticity: the ability to adjust resources dynamically based on changes in workload requirements. Elasticity lets components scale independently, improving performance and cost efficiency by allocating resources precisely where needed without over- or under-provisioning.

## Signature / Usage

### Principle overview

- Performance requirements directly influence when and how a system scales vertically or horizontally. Evaluate capacity, determine the baseline expected load, then decide how the system should respond to load increases and decreases.
- When load increases the system scales out horizontally (add replica nodes), up vertically (replace components with ones that have more capacity, memory, and storage), or both. When load decreases, it scales down.
- Define the circumstances in which the system scales up or down. "Plan to manually scale up systems for known periods of high traffic." Use autoscaling to respond to increases or decreases in load.

### Plan for peak load periods

- Plan an efficient scaling path for known events such as expected demand increases (for example, retail seasonal sales). "We recommend that you manually scale up or scale out your systems before those sales" or adjust existing limits; otherwise the system might take several minutes to add resources and some users might experience delays.
- For unknown or unexpected events (a sudden surge), use autoscaling triggered by metrics: CPU utilization, load balancer serving capacity, latency, and custom Cloud Monitoring metrics.
- Example from the source: an application on a Compute Engine managed instance group (MIG) whose instances perform optimally until average CPU utilization reaches 75%. An autoscaling policy creates more instances at that threshold, keeping average CPU at an optimal rate until the configured maximum number of instances is reached; when demand decreases the policy removes unneeded instances.
- Plan resource slot reservations in BigQuery or adjust autoscaling limits in Spanner with the managed autoscaler.

### Use predictive scaling

- If components include Compute Engine, evaluate whether predictive autoscaling is suitable.
- It forecasts future load from the historical trends of your metrics (for example CPU utilization); forecasts are recomputed every few minutes so the autoscaler adapts quickly to recent load changes.
- Without it, an autoscaler scales a group only reactively; predictive autoscaling uses both real-time and historical data to respond to current and forecasted load.

### Implement serverless architectures

Consider serverless services that are inherently elastic: Cloud Run, Cloud Run functions, BigQuery, Spanner, Eventarc, Workflows, Pub/Sub. Unlike autoscaling in services that require fine-tuning rules (for example, Compute Engine), serverless autoscaling is instant and can scale down to zero resources.

### Use Autopilot mode for Kubernetes

For complex applications that require greater control over Kubernetes, consider Autopilot mode in GKE: automation and scalability by default; GKE automatically scales nodes and resources based on traffic, manages nodes, creates new nodes for applications, and configures automatic upgrades and repairs.

## Options / Props

| Recommendation | When / mechanism | Products named |
| --- | --- | --- |
| Plan for peak load periods | Known events: manually scale ahead. Unknown surges: metric-based autoscaling | Compute Engine MIG, Cloud Monitoring, BigQuery slot reservations, Spanner managed autoscaler |
| Use predictive scaling | Forecast from historical trends, recomputed every few minutes | Compute Engine predictive autoscaling |
| Implement serverless architectures | Instant autoscaling, scale to zero | Cloud Run, Cloud Run functions, BigQuery, Spanner, Eventarc, Workflows, Pub/Sub |
| Use Autopilot mode for Kubernetes | Complex applications needing more Kubernetes control, with automation by default | GKE Autopilot |

## Notes

- Source inconsistency: the source says "serverless autoscaling is instant"; the "Instant autoscaling" cell in the table above restates it. The Cloud Run documentation (https://docs.cloud.google.com/run/docs/about-instance-autoscaling, retrieved 2026-11-30) states that "Cloud Run manages the trade-off between cold start latency (the time to start a new instance) and pending queue latency" and that "A request remains in the pending queue for a maximum of 10 seconds or 3.5 times the predicted cold start time (whichever is higher) before the system triggers a new on-demand instance." Read that figure as the maximum time a request stays pending, including while new instances start, not as a fixed delay before any new instance starts. The same page also states that "Requests will pend for up to 3.5 times average startup time of container instances of this service, or 10 seconds, whichever is greater" and that "If no instances become available during the window, the request fails with a `429` error code." Set client timeouts and retries for this case, for example when the service reaches its maximum instances. The minimum instances documentation (https://docs.cloud.google.com/run/docs/configuring/min-instances, retrieved 2026-11-30) states that you "can set a minimum number of instances to avoid slow container start times and reduce service latency". Scaling out takes time for instances to start. For predictable peaks or latency-sensitive services, set minimum instances and plan for cold starts and queueing. Cloud Run is covered by gcp-run.
- MIG autoscaling setup belongs to `gcp-compute`; GKE Autopilot to `gcp-gke`; Cloud Run to `gcp-run`.
- The table in Options / Props summarizes the source's prose; the source has no such table.
- Source: https://docs.cloud.google.com/architecture/framework/performance-optimization/elasticity (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source inconsistency: the source says serverless services "such as" Spanner and BigQuery are inherently elastic and "serverless autoscaling is instant and can scale down to zero resources"; the Spanner editions documentation (https://docs.cloud.google.com/spanner/docs/editions-overview, retrieved 2026-11-30) states that the minimum capacity of a Spanner instance is 100 processing units or one node (1000 processing units) in all editions. An implementer must not plan for a Spanner instance to scale to zero and must budget for the minimum capacity. Spanner is covered by gcp-databases-relational.
- Source inconsistency: the source says "Predictive autoscaling forecasts the future load based on your metrics' historical trends---for example, CPU utilization"; the Compute Engine predictive autoscaling documentation (https://docs.cloud.google.com/compute/docs/autoscaler/predictive-autoscaling, retrieved 2026-11-30) states that predictive autoscaling works only with CPU utilization as the scaling metric (Cloud Load Balancing and Cloud Monitoring metrics are not supported), that it needs 3 days of CPU-based autoscaling history before predictions start, and that it is disabled by default (predictive method none). An implementer must not assume it works with other metrics or on a new managed instance group and must enable it explicitly. Predictive autoscaling is covered by gcp-compute.

## Related

- [performance-optimization.md](./performance-optimization.md)
- [plan-resource-allocation.md](./plan-resource-allocation.md)
- [promote-modular-design.md](./promote-modular-design.md)
