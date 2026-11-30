---
source: https://docs.cloud.google.com/architecture/framework/reliability/perform-testing-for-recovery-from-failures
---

# Perform testing for recovery from failures

This principle in the reliability pillar provides recommendations to design and run tests for recovery in the event of failures. It is relevant to the learning focus area of reliability.

## Signature / Usage

### Principle overview

- To be sure the system can recover from failures, periodically run tests that include regional failovers, release rollbacks, and data restoration from backups.
- Testing practices responses to events that pose major risks to reliability (such as the outage of an entire region) and verifies that the system behaves as intended during a disruption.
- If an entire region goes down, all traffic must fail over to another region. During normal operation, modified data must be synchronized from the primary region to the failover region; verify that replicated data is always very recent so users don't experience data loss or session breakage.
- The load balancing system must be able to shift traffic to the failover region at any time without service interruptions. Operations engineers also need to be able to manually and efficiently shift user traffic away from a region in as little time as possible; this is sometimes called *draining a region* (stop inbound traffic to the region and move all traffic elsewhere).

### Define the testing objectives and scope

- Example objectives: validate RTO and RPO; assess resilience and fault tolerance under various failure scenarios; test the effectiveness of automated failover mechanisms.
- Decide which components, services, or regions are in scope: specific application tiers (frontend, backend, database) or specific Google Cloud resources (for example Cloud SQL instances or GKE clusters). The scope must also specify external dependencies such as third-party APIs or cloud interconnections.

### Prepare the environment for testing

- Choose an appropriate environment, preferably staging or sandbox that replicates production. If you test in production, have safety measures ready, like automated monitoring and manual rollback procedures.
- Create a backup plan: take snapshots or backups of critical databases and services to prevent data loss during the test. Ensure the team is prepared for manual intervention if automated failover fails.
- Ensure IAM roles, policies, and failover configurations are correctly set up, and necessary permissions are in place for test tools and scripts.
- Inform stakeholders (operations, DevOps, application owners) about schedule, scope, and potential impact, with an estimated timeline and expected behaviors.

### Simulate failure scenarios

- Plan and execute failures with tools like Chaos Monkey. Custom scripts can simulate failures of critical services, such as a shutdown of a primary node in a multi-zone GKE cluster or a disabled Cloud SQL instance, or a region-wide network outage by using firewall rules or API restrictions, based on the test scope. Gradually escalate the failure scenarios.
- Introduce load testing alongside failure scenarios to replicate real-world usage during outages. Test cascading failure impacts, such as how frontend systems behave when backend services are unavailable.
- Test misconfiguration scenarios to validate configuration changes and resilience against human errors, for example incorrect DNS failover settings or incorrect IAM permissions.

### Zone and region disconnect testing in production (note in the source)

- Google Cloud conducts resilience testing in a dedicated, production-equivalent environment: an internal-only Google Cloud region architecturally identical to customer-facing regions, whose network connectivity is physically disconnected to validate how products behave during a total zonal or regional failure.
- The goal is that local services within the affected area might go offline as expected, while control planes and services in other zones and regions remain unaffected. Validation occurs on a consistent, periodic schedule.
- For guidance on testing your own services, the source points to Fault Injection Testing.

### Monitor system behavior

- Monitor how load balancers, health checks, and other mechanisms reroute traffic. Use Cloud Monitoring and Cloud Logging to capture metrics and events.
- Observe changes in latency, error rates, and throughput during and after the failure simulation, and the overall performance impact; identify degradation or inconsistencies in user experience.
- Ensure logs are generated and alerts are triggered for key events such as service outages or failovers, to verify alerting and incident response.

### Verify recovery against your RTO and RPO

- Measure how long the system takes to resume normal operations, compare with the defined RTO, and document gaps.
- Ensure data integrity and availability align with the RPO. To test database consistency, compare snapshots or backups before and after a failure.
- Evaluate service restoration and confirm all services return to a functional state with minimal user disruption.

### Document and analyze results

- Document each test step, failure scenario, and system behavior, with timestamps, logs, and metrics.
- Highlight bottlenecks, single points of failure, or unexpected behaviors; categorize issues by severity and impact to prioritize fixes.
- Suggest improvements to architecture, failover mechanisms, or monitoring; update failover policies and playbooks; present a postmortem report summarizing outcomes, lessons learned, and next steps.

### Iterate and improve

- Plan periodic testing (for example, quarterly).
- Run tests under different scenarios, including infrastructure changes, software updates, and increased traffic loads.
- Automate failover tests by using CI/CD pipelines to integrate reliability testing into the development lifecycle.
- During the postmortem, use feedback from stakeholders and end users to improve the test process and system resilience.

## Notes

- Chaos Monkey: https://netflix.github.io/chaosmonkey/ ; Fault Injection Testing: https://docs.cloud.google.com/fault-injection-testing ; Basics of DR planning: https://docs.cloud.google.com/architecture/dr-scenarios-planning-guide#basics_of_dr_planning
- Source: https://docs.cloud.google.com/architecture/framework/reliability/perform-testing-for-recovery-from-failures (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [reliability.md](./reliability.md)
- [perform-testing-for-recovery-from-data-loss.md](./perform-testing-for-recovery-from-data-loss.md)
- [conduct-postmortems.md](./conduct-postmortems.md)
- [build-highly-available-systems.md](./build-highly-available-systems.md)
