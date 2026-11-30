---
source: https://docs.cloud.google.com/architecture/framework/operational-excellence/manage-and-optimize-cloud-resources
---

# Manage and optimize cloud resources

This operational excellence principle covers right-sizing resources based on actual usage and demand, autoscaling for dynamic allocation, cost optimization strategies, and regular review of utilization and costs. Many topics are covered in detail in the Cost optimization pillar.

## Signature / Usage

### Principle overview

- Resource management and optimization play a vital role in optimizing cloud spending, resource usage, and infrastructure efficiency, aiming to maximize value and return from spending.
- Goals beyond cost reduction: efficiency (automation and data analytics for peak performance and cost savings); performance (scaling resources to meet fluctuating demand); scalability (adapting infrastructure and processes to rapid growth and diverse workloads).
- The balance between cost and functionality enables informed provisioning, scaling, and migration decisions and insight into consumption patterns.

### Right-size resources

Focus area: governance. Continuously monitor utilization and adjust allocation to actual demand; over-provisioning leads to unnecessary costs, under-provisioning causes performance bottlenecks.

- Adopt a proactive approach to right-sizing.
- Cloud Monitoring provides real-time utilization metrics; Recommender analyzes utilization data and recommends allocation changes.
- Consider custom metrics to trigger automated right-sizing actions, and configure alerts to notify administrators when predefined thresholds are met so they can adjust allocation.

### Use autoscaling

Focus area: processes. Autoscaling dynamically adjusts capacity to workload fluctuations, avoiding over-provisioning.

- Compute Engine managed instance groups (MIGs): policies specify the minimum and maximum number of VMs and the conditions that trigger autoscaling (for example, add VMs at a CPU utilization threshold, remove VMs below a different threshold).
- GKE autoscaling tools:
  - Cluster Autoscaler adds or removes nodes based on Pod resource demands.
  - Horizontal Pod Autoscaler changes the number of Pod replicas based on CPU, memory, or custom metrics.
  - Vertical Pod Autoscaler fine-tunes Pod resource requests and limits based on usage patterns.
  - Node Auto-Provisioning automatically creates optimized node pools for workloads.
- Cloud Run: serverless platform with built-in autoscaling that adjusts the number of instances to incoming traffic (scales up as traffic increases, down as it decreases to reduce costs).

### Leverage cost optimization strategies

Focus area: governance. Google Cloud tools and techniques help identify areas where costs can be reduced, such as underutilized resources or more cost-effective instance types. Regularly review pricing models and consider alternative features, because pricing models and features change over time.

- Committed use discounts (CUDs): discounts for committing to a certain level of usage over a period of time.
- Sustained use discounts in Compute Engine: discounts for consistent usage of a service.
- Spot VMs: access to unused VM capacity at a lower cost than regular VMs.
- Cost Management tools such as budgets and alerts let users set budgets and receive alerts when budgets are exceeded.

### Track resource usage and costs

Focus areas: governance and tooling.

- Use tagging and labeling (for example by project or department) to categorize resources and analyze spending patterns.
- Cloud Billing and Cost Management give insight into usage, trends, and forecasts.
- Custom dashboards visualize KPIs and progress toward cost goals; reports allow deeper analysis filtered by time period or resource type.
- Regularly review and update tags, labels, and cost analysis tools; conduct cost postmortems or proactive cost reviews to promptly identify unexpected spending increases.

### Establish cost allocation and budgeting

Focus area: governance.

- Clear mechanisms for cost allocation and chargeback: allocate costs to specific teams, projects, or individuals to foster ownership; chargeback lets the organization recover cloud costs from internal customers, align incentives with performance, and promote fiscal discipline.
- Establish budgets for teams or projects to define spending limits and track actual expenses; monitor spending against budgets to identify variances and address overruns promptly.
- Use Cloud Billing budgets and alerts for real-time insight and notification of potential overruns.

## Options / Props

| Recommendation | Focus areas | Google Cloud products named |
| --- | --- | --- |
| Right-size resources | governance | Cloud Monitoring, Recommender |
| Use autoscaling | processes | MIGs, GKE (Cluster Autoscaler, Horizontal Pod Autoscaler, Vertical Pod Autoscaler, Node Auto-Provisioning), Cloud Run |
| Leverage cost optimization strategies | governance | CUDs, sustained use discounts, Spot VMs, Cost Management budgets and alerts |
| Track resource usage and costs | governance, tooling | Cloud Billing, Cost Management |
| Establish cost allocation and budgeting | governance | Cloud Billing budgets and alerts |

## Notes

- Source inconsistency: the source says Cloud Billing budgets and alerts "provide real-time insights into cloud spending". The Cloud Billing documentation (https://docs.cloud.google.com/billing/docs/how-to/budgets, retrieved 2026-11-30) states that "After you create a budget, it may take several hours before receiving the first email or Pub/Sub notification. Additionally, there is a delay between your use of Google Cloud resources, and the usage costs reporting to Cloud Billing." The programmatic notifications documentation (https://docs.cloud.google.com/billing/docs/how-to/budgets-programmatic-notifications, retrieved 2026-11-30) states that "Budget notifications are sent to the Pub/Sub topic multiple times per day with the current status of your budget." Budget alerts are based on delayed cost data and do not stop spending; do not rely on them to detect a sudden spending spike immediately. The same caution applies to the "real-time insight and notification" wording in the budgeting bullet above. Budgets are covered by gcp-foundation.
- Billing, budgets, and quotas setup belongs to the `gcp-foundation` skill; GKE autoscaling to `gcp-gke`; Compute Engine MIGs and discounts to `gcp-compute`; Cloud Run to `gcp-run`.
- The table in Options / Props summarizes the source's prose; the source has no such table.
- Source: https://docs.cloud.google.com/architecture/framework/operational-excellence/manage-and-optimize-cloud-resources (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [operational-excellence.md](./operational-excellence.md)
- [cost-optimization.md](./cost-optimization.md)
- [optimize-resource-usage.md](./optimize-resource-usage.md)
