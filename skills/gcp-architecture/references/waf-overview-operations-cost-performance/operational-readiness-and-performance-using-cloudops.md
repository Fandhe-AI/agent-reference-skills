---
source: https://docs.cloud.google.com/architecture/framework/operational-excellence/operational-readiness-and-performance-using-cloudops
---

# Ensure operational readiness and performance using CloudOps

This operational excellence principle helps ensure operational readiness and performance of cloud workloads: clear expectations and commitments for service performance, robust monitoring and alerting, performance testing, and proactive capacity planning.

## Signature / Usage

### Principle overview

- Different organizations interpret operational readiness differently. Operational readiness is how your organization prepares to successfully operate workloads on Google Cloud.
- Preparing to operate a complex, multilayered cloud workload needs careful planning for both go-live and day-2 operations, often called CloudOps.
- The four focus areas (Workforce, Processes, Tooling, Governance) are listed in the table below; every operational excellence recommendation is relevant to one or more of them.

### Define SLOs and SLAs

Relevant focus area: governance. A core responsibility of the cloud operations team is to define SLOs and SLAs for all critical workloads.

- Define SLOs: they "must be specific, measurable, achievable, relevant, and time-bound (SMART)" and reflect the level of service and performance you want.
  - Specific: clearly articulates required service and performance level.
  - Measurable: quantifiable and trackable.
  - Achievable: attainable within the organization's capabilities and resources.
  - Relevant: aligned with business goals and priorities.
  - Time-bound: defined timeframe for measurement and evaluation.
  - Examples from the source: "99.9% availability" or "average response time less than 200 ms".
- Define SLAs: commitments to customers on availability, performance, and support, including penalties or remedies for noncompliance. They must include specifics about the services provided, the expected level of service, the responsibilities of provider and customer, and any penalties or remedies. SLAs serve as a contractual agreement.
- Track SLOs: use Cloud Monitoring and service level indicators (SLIs); SLIs are the specific metrics used to measure and track SLOs over time.

### Implement comprehensive observability

Relevant focus areas: processes and tooling. Use a combination of Google Cloud Observability tools and third-party solutions.

- Google Cloud Observability is a unified platform for collecting, analyzing, and visualizing metrics, logs, and traces from Google Cloud services, applications, and external sources.
- Monitor metrics aligned with system health indicators: CPU utilization, memory usage, network traffic, disk I/O, and application response times. "You must also consider business-specific metrics."
- Set up alerts to notify relevant teams proactively about potential issues or anomalies.
- Third-party solutions can add advanced analytics, machine learning-powered anomaly detection, and incident management capabilities.

### Implement performance and load testing

Relevant focus areas: processes and tooling. Load testing simulates realistic traffic patterns; stress testing pushes the system to its limits to identify bottlenecks and performance limitations.

- Test performance: use load testing services to simulate real-world traffic and stress-test applications.
- Optimize performance based on results: adjust resource allocation, tune configurations, or implement caching. Example: if the application slows during high traffic, increase the number of VMs or containers allocated, or adjust the web server or database configuration.

### Plan and manage capacity

Relevant focus areas: processes and tooling.

- Consider service limits and manage resource quotas: start with the hard limits (fixed constraints) of the services you plan to use.
  - Estimate quota requirements for compute, storage, API limits and other resources; request suitable quota adjustments before you need the resources.
  - Load Cloud Monitoring metrics into BigQuery to identify traffic patterns and track system load over time.
  - Forecast demand based on upcoming marketing campaigns, user signups, and feature rollouts; also consider current and planned SLA commitments.
- Design for flexibility and efficiency: decouple application components from specific machine types (pinning to one machine type prevents using newer hardware or adapting to regional capacity changes).
  - For specialized hardware (high-memory instances, GPUs), ensure you can obtain resources; use future reservations to get an assurance of capacity for critical machine types "up to a year ahead".
  - For batch-processing or model-training workloads that tolerate variable start times, schedule capacity dynamically with Flex-start VMs (they use Dynamic Workload Scheduler to queue requests and reduce compute costs).
  - Avoid reserving older machine families or resources for transient development environments.
  - Plan for resources in secondary regions so you can fail over efficiently for disaster recovery (DR).
- Implement automatic scaling: autoscaling algorithms evaluate metrics such as CPU utilization, memory pressure, and queue depth; resources scale out at peak and in during low-utilization windows.
  - Configure managed instance groups (MIGs) with mixed instance templates combining current and newer generation machine types.
  - Include both instance flexibility (multiple compatible machine types) and location flexibility (spreading targets across multiple zones in a region); the system then provisions the next preferred machine type from the fallback list without dropping requests or limiting compute resources.

### Continuously monitor and optimize

Relevant focus areas: processes and tooling.

- Track and gather data about the cloud environment to proactively find improvements and keep infrastructure meeting performance expectations.
- Review logs and traces: logs show system events, errors, and warnings; traces show request flow through the application. Metrics such as round-trip time between services help identify bottlenecks.
- Tune for performance, for example: caching (store frequently accessed data in memory); database optimization (indexing and query optimization); code profiling (find code that consumes excessive resources).

## Options / Props

### Focus areas of operational readiness

| Focus area | Activities and components |
| --- | --- |
| Workforce | Defining clear roles and responsibilities for teams that manage and operate cloud resources; ensuring team members have appropriate skills; developing a learning program; establishing a clear team structure; hiring the required talent. |
| Processes | Observability; managing service disruptions; cloud delivery; core cloud operations. |
| Tooling | Tools that are required to support CloudOps processes. |
| Governance | Service levels and reporting; cloud financials; cloud operating model; architectural review and governance boards; cloud architecture and compliance. |

### Recommendations and focus areas

| Recommendation | Focus areas | Products / mechanisms named |
| --- | --- | --- |
| Define SLOs and SLAs | governance | Cloud Monitoring, SLIs |
| Implement comprehensive observability | processes, tooling | Google Cloud Observability, Cloud Monitoring, third-party solutions |
| Implement performance and load testing | processes, tooling | load testing services |
| Plan and manage capacity | processes, tooling | Cloud Monitoring, BigQuery, future reservations, Flex-start VMs, MIGs |
| Continuously monitor and optimize | processes, tooling | logs, traces, caching, indexing, code profiling |

## Notes

- Observability product setup belongs to the `gcp-observability` skill; BigQuery loading belongs to `gcp-bigquery`; MIG and reservation setup belongs to `gcp-compute`.
- The table "Recommendations and focus areas" in Options / Props summarizes the source's prose; the source has no such table.
- Source: https://docs.cloud.google.com/architecture/framework/operational-excellence/operational-readiness-and-performance-using-cloudops (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [operational-excellence.md](./operational-excellence.md)
- [manage-incidents-and-problems.md](./manage-incidents-and-problems.md)
- [manage-and-optimize-cloud-resources.md](./manage-and-optimize-cloud-resources.md)
