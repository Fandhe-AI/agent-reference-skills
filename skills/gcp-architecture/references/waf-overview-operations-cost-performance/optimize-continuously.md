---
source: https://docs.cloud.google.com/architecture/framework/cost-optimization/optimize-continuously
---

# Optimize continuously

This cost optimization principle helps optimize the cost of cloud deployments based on constantly changing business goals. Workloads must adapt to changes in resource requirements and usage patterns; maintain cost-efficiency while supporting business objectives through a proactive, adaptive approach focused on continuous improvement.

## Signature / Usage

### Principle overview

- Proactively monitor and analyze the cloud environment and adjust to current requirements.
- Focus monitoring on KPIs that directly affect end users' experience, align with business goals, and give insights for continuous improvement.
- Balance comprehensive observability with cost effectiveness: understand the costs and benefits of monitoring resource usage and use appropriate process-improvement and optimization strategies.

### Focus on business-relevant metrics

- User experience metrics: latency, error rates, throughput, and customer satisfaction metrics.
- Business outcome metrics: revenue, customer growth, and engagement, correlated with resource usage to find cost optimization opportunities.
- DORA metrics: deployment frequency, lead time for changes, change failure rate, and time to restore; improving them can increase productivity, reduce downtime, and optimize cost.
- SRE metrics: error budgets quantify and manage the acceptable level of service disruption, letting teams innovate and deploy with confidence and preventing excessive operational costs from major outages or prolonged downtime.

### Use observability for resource optimization

- Monitor resource utilization: use CPU and memory utilization metrics to identify idle VM resources and underutilized resources; for GKE, view a detailed breakdown of costs and cost-related optimization metrics; for Google Cloud VMware Engine, review resource utilization to optimize CUDs, storage consumption, and ESXi right-sizing.
- Use cloud recommendations: Active Assist is a portfolio of intelligent tools giving actionable recommendations to reduce costs, increase performance, improve security, and make sustainability-focused decisions (for example VM rightsizing insights).
- Correlate resource utilization with performance to determine whether you can downgrade to less expensive resources without affecting user experience.

### Balance troubleshooting needs with cost

Storing excessive observability data or exporting unnecessary data to external monitoring tools leads to unnecessary costs.

- Collect sufficient data for troubleshooting (logs, traces, and metrics at various levels of granularity).
- Use sampling and aggregation to collect representative data without excessive storage costs.
- Understand the pricing models of monitoring tools and services; consider data volume, retention requirements, and required features.
- Regularly review monitoring configuration and remove unnecessary metrics or logs.

### Tailor data collection to roles and set role-specific retention policies

- Developers might primarily need traces and application-level logs; IT administrators might focus on system logs and infrastructure metrics. Tailoring reduces storage costs and irrelevant information.
- Define retention policies per role and regulatory requirements; for example, developers might need detailed logs for a shorter period, while financial analysts might require longer-term data.

### Consider regulatory and compliance requirements

- In certain industries regulatory requirements mandate data retention; ensure monitoring and retention practices adhere to relevant regulations while maintaining cost efficiency.
- Determine the specific data retention requirements for your industry or region.
- Implement appropriate data archival and retrieval mechanisms to meet audit and compliance needs while minimizing storage costs.

### Implement smart alerting

Balance staying informed against being overwhelmed by notifications.

- Prioritize issues that affect customers: alerts that trigger rapidly for website outages, slow response times, or transaction failures.
- Tune for temporary problems: use appropriate thresholds and delay mechanisms to avoid alerts for temporary problems or self-healing issues that don't affect customers.
- Customize alert severity: differentiate between critical and noncritical alerts.
- Use notification channels wisely: choose email, SMS, or paging based on severity and urgency.

## Options / Props

| Recommendation | Mechanism / product named |
| --- | --- |
| Focus on business-relevant metrics | user experience, business outcome, DORA, and SRE (error budget) metrics |
| Use observability for resource optimization | resource utilization metrics, GKE cost breakdown, Active Assist, VM rightsizing insights |
| Balance troubleshooting needs with cost | sampling, aggregation, pricing model review |
| Tailor data collection to roles and set role-specific retention policies | role-specific data and retention |
| Consider regulatory and compliance requirements | data archival and retrieval |
| Implement smart alerting | thresholds, delays, severity, channels (email, SMS, paging) |

## Notes

- Monitoring and alerting setup belongs to the `gcp-observability` skill.
- The table in Options / Props summarizes the source's prose; the source has no such table.
- Source: https://docs.cloud.google.com/architecture/framework/cost-optimization/optimize-continuously (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [cost-optimization.md](./cost-optimization.md)
- [optimize-resource-usage.md](./optimize-resource-usage.md)
