---
source: https://docs.cloud.google.com/architecture/framework/performance-optimization/continuously-monitor-and-improve-performance
---

# Continuously monitor and improve performance

This performance optimization principle covers continuously monitoring deployed applications with logs, tracing, metrics, and alerts, and using trends to re-assess performance requirements; you might eventually need to redesign parts of applications to maintain or improve performance.

## Signature / Usage

### Principle overview

- Cloud observability tools collect KPIs such as latency, throughput, error rates, and resource utilization; cloud environments offer methods for granular performance assessments across the application, the network, and the end-user experience.
- Mechanisms that help boost performance:
  - Define performance objectives aligned with business goals; set SMART goals (specific, measurable, achievable, relevant, time-bound).
  - Gather KPI metrics to measure performance and identify improvement areas.
  - Continuously monitor systems with visualized workflows in monitoring tools; use architecture process mapping techniques to identify redundancies and inefficiencies.
  - Provide training and programs that support employees' growth.
  - Incentivize employees and customers to give ongoing feedback about application performance.

### Define clear performance goals and metrics

- Define performance objectives aligned with business goals; this requires deep understanding of the application's architecture and each component's performance requirements.
- As a priority, optimize the most critical components that directly influence core business functions and user experience; set specific, measurable targets such as response times, error rates, and resource utilization thresholds.

### Monitor performance

- Continuously monitor for performance issues and set alerts for potential problems so issues are fixed before they affect users. Application profiling can help identify bottlenecks and optimize resource use.
- Use Google Cloud Observability to identify areas with high CPU, memory, or network consumption.
- Network Intelligence Center shows visualizations of the network infrastructure topology and can help identify high-latency paths.

### Incentivize continuous improvement

- Provide training and development opportunities in performance techniques across cloud services; establish a community of practice (CoP) and offer mentorship and coaching.
- To prevent reactive performance management, encourage ongoing feedback from employees, customers, and stakeholders; consider gamifying by tracking performance KPIs and presenting them to teams frequently as a league table.
- Measure user feedback quantitatively and qualitatively. The HEART framework captures user feedback across five categories: Happiness, Engagement, Adoption, Retention, Task success. Using such a framework incentivizes engineers with data-driven feedback, user-centered metrics, actionable insights, and a clear understanding of goals.

## Notes

- Observability and Network Intelligence Center setup belong to `gcp-observability` and `gcp-networking`.
- Source: https://docs.cloud.google.com/architecture/framework/performance-optimization/continuously-monitor-and-improve-performance (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [performance-optimization.md](./performance-optimization.md)
- [elasticity.md](./elasticity.md)
