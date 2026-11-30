---
source: https://docs.cloud.google.com/architecture/framework/reliability/observability
---

# Detect potential failures by using observability

This principle in the reliability pillar provides recommendations to help you proactively identify areas where errors and failures might occur. It is relevant to the observation focus area of reliability.

## Signature / Usage

### Principle overview

Implement effective observability for workloads in Google Cloud by using metrics, logs, and traces.

- **Metrics** are numerical measurements of activities you want to track at specific time intervals. Examples: technical metrics like request rate and error rate (usable as service-level indicators, SLIs) and application-specific business metrics like orders placed and payments received.
- **Logs** are time-stamped records of discrete events within an application or system (a failure, an error, or a change in state). Logs might include metrics, and can also be used for SLIs.
- **A trace** represents the journey of a single user or transaction through a number of separate applications or the components of an application (for example, microservices). Traces help track which components were used, where bottlenecks exist, and how long the journeys took.

Metrics, logs, and traces help monitor the system continuously. Comprehensive monitoring helps find where and why errors occurred, and detect potential failures before errors occur.

### Gain comprehensive insights

- Use Cloud Monitoring and Cloud Logging to track key metrics like response times and error rates, and to ensure the metrics consistently meet the needs of the workload.
- Analyze default service metrics to understand component dependencies and their impact on overall workload performance.
- Create and publish your own metrics by using the Google Cloud SDK to customize the monitoring strategy.

### Perform proactive troubleshooting

- Implement robust error handling and enable logging across all components of workloads in Google Cloud. Activate logs like Cloud Storage access logs and VPC Flow Logs.
- Consider the associated logging costs. To control them, you can configure exclusion filters on log sinks to exclude certain logs from being stored.

### Optimize resource utilization

- Monitor CPU consumption, network I/O metrics, and disk I/O metrics to detect under-provisioned and over-provisioned resources in services like Google Kubernetes Engine, Compute Engine, and Managed Service for Apache Spark.

### Prioritize alerts

- Focus on critical metrics, set appropriate thresholds to minimize alert fatigue, and ensure timely responses to significant issues.

## Notes

- Related product docs named by the source: Monitoring overview https://docs.cloud.google.com/monitoring/docs/monitoring-overview ; Logging overview https://docs.cloud.google.com/logging/docs/overview ; Cloud Storage access logs https://docs.cloud.google.com/storage/docs/access-logs ; VPC Flow Logs https://docs.cloud.google.com/vpc/docs/flow-logs ; log sink exclusions https://docs.cloud.google.com/logging/docs/routing/overview#exclusions ; Alerting overview https://docs.cloud.google.com/monitoring/alerts ; logging pricing https://cloud.google.com/products/observability/pricing#logging-pricing-summary
- Product how-to belongs to `gcp-observability`.
- Source: https://docs.cloud.google.com/architecture/framework/reliability/observability (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [reliability.md](./reliability.md)
- [define-reliability-based-on-user-experience-goals.md](./define-reliability-based-on-user-experience-goals.md)
