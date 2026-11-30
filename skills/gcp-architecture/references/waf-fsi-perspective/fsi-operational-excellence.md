---
source: https://docs.cloud.google.com/architecture/framework/perspectives/fsi/operational-excellence
---

# FS perspective: Operational excellence

Principles and recommendations to build, deploy, and operate robust financial services (FS) workloads in Google Cloud, aligned with the operational excellence pillar of the Well-Architected Framework. Operational excellence is critical for FS workloads "due to the highly regulated and sensitive nature of such workloads"; failures could result in significant financial losses, regulatory penalties, and reputational damage. Core principles: define SLAs and corresponding SLOs and SLIs; define and test incident management processes; continuously improve and innovate.

## Signature / Usage

### Benefits of operational excellence for FS workloads

- **Maintain trust and reputation**: operational disruptions or security breaches can erode customer trust and cause attrition.
- **Meet stringent regulatory compliance requirements**: examples listed are the EU General Data Protection Regulation (GDPR), the EU Digital Operational Resilience Act (DORA), the California Consumer Privacy Act (CCPA), and industry-specific regulations. Robust operational processes, monitoring, and incident management are essential for demonstrating compliance and avoiding penalties.
- **Ensure business continuity and resilience**: financial markets and services often operate continuously; high availability and effective disaster recovery are paramount (see the reliability page).
- **Protect sensitive data**: strong operational controls, security monitoring, and rapid incident response (see the security page).
- **Optimize performance for critical applications**: trading platforms and real-time analytics demand high performance and low latency, needing highly optimized compute, networking, and storage design (see the performance optimization page).
- **Manage costs effectively**: practices for optimizing resource utilization and managing cloud spending (see the cost optimization page).

### Define SLAs and corresponding SLOs and SLIs

- Across many FS organizations, application availability is typically classified by recovery time objective (RTO) and recovery point objective (RPO). For business-critical applications that serve external customers, a service level agreement (SLA) might also be defined.
- SLAs need a framework of metrics that represents system behavior from the user-satisfaction perspective. Site reliability engineering (SRE) practices offer a way to reach the desired reliability. Metrics like latency and error rates are service level indicators (SLIs); effective SLIs provide the raw data needed to objectively assess reliability.

Recommendations:

- Develop and define SLIs for each critical service. Set target values that define acceptable performance levels.
- Develop and define the service level objectives (SLO) that correspond to the SLIs. Example: "99.9% of requests must have a latency that's less than 200 milliseconds".
- Identify the internal remedial actions to take if a service doesn't meet SLOs (for example focus development resources on fixing issues to improve platform resilience).
- Validate the SLA requirement for each service and recognize the SLA as the formal contract with service users.

Monitoring with SLIs:

- Use SLI data to monitor whether systems are within SLOs and SLAs are met. Engineers and developers can monitor FS applications directly within the service they are deployed on (such as Google Kubernetes Engine or Cloud Run) and by using logs provided by infrastructure components such as the load balancer.
- OpenTelemetry is an open source standard and set of technologies to capture metrics, traces, and logs. Google Cloud Managed Service for Prometheus provides a fully managed, highly scalable backend for metrics and operation of Prometheus at scale.
- For alerting and monitoring dashboards and mechanisms, use Google Cloud Observability tools together with Cloud Monitoring. For security-specific monitoring and detection, see the security pillar page of this perspective.
- For SLI, SLO, and error budgets, see the SRE handbook (https://sre.google/sre-book/service-level-objectives/).

### Define and test incident management processes

Well-defined, regularly tested incident management processes contribute directly to value, performance, security, and reliability of FS workloads and help meet regulatory requirements, protect sensitive data, maintain business continuity, and uphold customer trust. Regular testing provides these benefits:

- **Maintain performance under peak loads**: performance and load testing ensure applications and infrastructure handle peak transaction volumes, market volatility, and other high-demand scenarios without degradation.
- **Identify potential bottlenecks and limitations**: stress testing pushes systems to their limits to find bottlenecks before they affect critical operations.
- **Validate reliability and resilience**: regular testing, including chaos engineering or simulated failures, validates that systems recover gracefully and maintain high availability.
- **Perform effective capacity planning**: performance testing yields resource utilization data under different load conditions to anticipate future capacity needs.
- **Deploy new features and code changes successfully**: automated testing in CI/CD pipelines validates changes before production and reduces errors and regressions.
- **Meet regulatory requirements for system stability**: financial regulations often require robust testing practices; regular testing helps demonstrate compliance.

Recommendations:

#### Establish clear incident response procedures

- Roles and responsibilities defined for incident commanders, investigators, communicators, and technical experts.
- Communication protocols and escalation paths defined so information is shared promptly during incidents.
- Procedures documented in a runbook or playbook that outlines steps for communication, triage, investigation, and resolution.
- Regular training and preparation so teams respond effectively.

#### Implement performance and load testing regularly

- Load testing simulates realistic traffic patterns; stress testing exercises the system to its limits to identify bottlenecks and performance limitations.
- Products named: Cloud Load Balancing and load testing services to simulate real-world traffic.
- Based on results, adjust cloud infrastructure and applications (for example adjust resource allocation or tune application configurations).

#### Automate testing within CI/CD pipelines

- Validate changes before deployment to reduce the risk of errors and regressions. Include unit testing, integration testing, and end-to-end testing.
- Use Cloud Build and Cloud Deploy to create and manage CI/CD pipelines.

### Continuously improve and innovate

For FS workloads migrating to the cloud "is merely the initial step". Ongoing enhancement is needed to: accelerate innovation (new technologies like AI); reduce costs (eliminate inefficiencies, optimize resource use); enhance agility (adapt to market and regulatory changes quickly); improve decision making (data analytics products like BigQuery and Looker).

#### Conduct regular retrospectives

- Retrospectives improve incident response procedures and optimize testing strategies based on performance and load testing outcomes.
- Give teams an opportunity to reflect, identify what went well, and pinpoint areas for improvement.
- Hold retrospectives after project milestones, major incidents, or significant testing cycles.
- Use a structured approach like the start-stop-continue model so sessions lead to actionable steps.
- Use retrospectives to identify where automation of change management can be further enhanced to improve reliability and reduce risks.

#### Foster a culture of learning

- Facilitate safe exploration of new technologies in Google Cloud, such as AI and ML capabilities to enhance services like fraud detection and personalized financial advice.
- Encourage teams to experiment, share knowledge, and learn continuously.
- Adopt a blameless culture where failures are opportunities for growth.
- Create a psychologically safe environment that lets teams take risks and consider innovative solutions.
- Share knowledge gained from incident management processes and testing exercises.

#### Stay up-to-date with cloud technologies

- Stay informed about the latest Google Cloud advancements, features, and best practices.
- When new features and services are introduced, identify opportunities to further automate processes, enhance security, and improve performance and scalability.
- Participate in conferences, webinars, and training sessions.
- Encourage team members to obtain Google Cloud certifications.

## Options / Props

### Examples of service levels for a payment platform

| Business metric | SLI | SLO | SLA |
|-----------------|-----|-----|-----|
| Payment transaction success | A quantitative measure of the percentage of all initiated payment transactions that are successfully processed and confirmed. Example: (number of successful transactions ÷ total number of valid transactions) × 100, measured over a rolling 5-minute window. | An internal target to maintain a high percentage of successful payment transactions over a specific period. Example: Maintain a 99.98% payment transaction success rate over a rolling 30-day window, excluding invalid requests and planned maintenance. | A contractual guarantee for the success rate and speed of payment transaction processing. Example: The service provider guarantees that 99.0% of payment transactions initiated by the client will be successfully processed and confirmed within one second. |
| Payment processing latency | The average time taken for a payment transaction to be processed from initiation by the client to final confirmation. Example: Average response time in milliseconds for transaction confirmation, measured over a rolling 5-minute window. | An internal target for the speed at which payment transactions are processed. Example: Ensure that 99.5% of payment transactions are processed within 400 milliseconds over a rolling 30-day window. | A contractual commitment to resolve critical payment processing issues within a specified timeframe. Example: For critical payment processing issues (defined as an outage that affects more than 1% of transactions), the service provider commits to a resolution time of within two hours from the time when the issue is reported or detected. |
| Platform availability | The percentage of time when the core payment processing API and user interface are operational and accessible to clients. Example: (total operational time − downtime) ÷ total operational time × 100, measured per minute. | An internal target for the uptime of the core payment platform. Example: Achieve 99.995% platform availability per calendar month, excluding scheduled maintenance windows. | A formal, legally binding commitment to clients regarding the minimum uptime of the payment platform, including consequences for failure to meet. Example: The platform will maintain a minimum of 99.9% availability per calendar month, excluding scheduled maintenance windows. If the availability falls below the minimum level, the client will receive a service credit of 5% of the monthly service fee for each 0.1% drop. |

## Notes

- SLI and SLO pairing: the source's payment processing latency row pairs an SLI of "Average response time in milliseconds for transaction confirmation, measured over a rolling 5-minute window" with an SLO of "Ensure that 99.5% of payment transactions are processed within 400 milliseconds over a rolling 30-day window." An average cannot show what share of transactions finished within 400 ms, so that SLI cannot evaluate that SLO. Collect either counts of transactions within 400 ms and of all transactions, or a latency distribution. The Cloud Monitoring documentation (https://docs.cloud.google.com/stackdriver/docs/solutions/slo-monitoring/api/api-structures, retrieved 2026-11-30) describes a `DistributionCut` SLI in which "The good-service value is the count of items that fall into the histogram buckets in a specified range, and the total is the count of all values in the distribution." Cloud Monitoring SLOs are covered by gcp-observability.
- Source: https://docs.cloud.google.com/architecture/framework/perspectives/fsi/operational-excellence (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- The SLI / SLO / SLA values above are the source's examples for a payment platform.
- Regulation names (GDPR, DORA, CCPA) are listed in the source as examples.
- Product-level how-to belongs to `gcp-observability` (Monitoring, Managed Service for Prometheus, OpenTelemetry), `gcp-devops` (Cloud Build, Cloud Deploy), and `gcp-load-balancing`.

## Related

- [fsi.md](./fsi.md)
- [fsi-reliability.md](./fsi-reliability.md)
- [fsi-security.md](./fsi-security.md)
