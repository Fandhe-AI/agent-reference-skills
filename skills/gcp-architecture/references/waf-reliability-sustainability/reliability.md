---
source: https://docs.cloud.google.com/architecture/framework/reliability
---

# Well-Architected Framework: Reliability pillar

The reliability pillar of the Google Cloud Well-Architected Framework provides principles and recommendations to help you design, deploy, and manage reliable workloads in Google Cloud. It is intended for cloud architects, developers, platform engineers, administrators, and site reliability engineers.

## Signature / Usage

### Definitions

- *Reliability* is "a system's ability to consistently perform its intended functions within the defined conditions and maintain uninterrupted service." Best practices include redundancy, fault-tolerant design, monitoring, and automated recovery processes.
- *Resilience* (a part of reliability) is "the system's ability to withstand and recover from failures or unexpected disruptions, while maintaining performance." Google Cloud features such as multi-regional deployments, automated backups, and disaster recovery solutions can help improve resilience.

### Why reliability matters

- **Minimal downtime**: downtime can lead to lost revenue, decreased productivity, and damage to reputation; resilient architectures keep functioning during failures or recover efficiently.
- **Enhanced user experience**: resilient systems maintain consistent performance and availability, even during high demand or unexpected issues.
- **Data integrity**: failures can cause data loss or corruption; backups, redundancy, and replication protect data and keep it accurate and accessible.
- **Business continuity**: resilient architectures support continuity after a catastrophic failure and a swift recovery.
- **Compliance**: many industries have regulatory requirements for system availability and data protection.
- **Lower long-term costs**: resilience needs upfront investment but can reduce costs over time by preventing expensive downtime, avoiding reactive fixes, and enabling more efficient resource use.

### Organizational mindset

- A reliable system needs a plan and an established strategy, including education and the authority to prioritize reliability alongside other initiatives.
- Set a clear expectation that the entire organization is responsible for reliability: development, product management, operations, platform engineering, and site reliability engineering (SRE). Even business-focused groups such as marketing and sales can influence reliability.
- Every team must understand the reliability targets and risks of their applications and be accountable to these requirements. Conflicts between reliability and regular product feature development must be prioritized and escalated accordingly.
- Plan and manage reliability holistically across all functions and teams. Consider setting up a Cloud Center of Excellence (CCoE) that includes a reliability pillar.

### Focus areas for reliability

Each principle and recommendation in this pillar is relevant to one of these focus areas.

- **Scoping**: analyze the architecture in detail: components, how they work and interact, how data and actions flow, and what could go wrong. Identify potential failures, bottlenecks, and risks to mitigate them.
- **Observation**: implement comprehensive and continuous observation and monitoring to understand trends and identify potential problems proactively.
- **Response**: respond appropriately and recover efficiently to reduce the impact of failures; automated responses can also help. Failures can still occur even with planning and controls.
- **Learning**: learn from each experience and take appropriate actions to prevent failures from recurring.

### Evaluate workloads using an agent skill

The pillar page lets AI agents evaluate workloads against this pillar with the `google-cloud-waf-reliability` skill from the Google Agent Skills repository on GitHub. Install and update:

```bash
npx skills add google/skills --skill google-cloud-waf-reliability
```

```bash
npx skills update
```

- When prompted, specify the AI agents for which to install the skill and the installation scope (project or global). If `npx` is not available, install Node.js, which includes `npm` and `npx`.

### Core principles

The recommendations in the reliability pillar are mapped to these core principles:

- Define reliability based on user-experience goals
- Set realistic targets for reliability
- Build highly available systems through resource redundancy
- Take advantage of horizontal scalability
- Detect potential failures by using observability
- Design for graceful degradation
- Perform testing for recovery from failures
- Perform testing for recovery from data loss
- Conduct thorough postmortems

## Notes

- Google also publishes these guidelines as Agent Skills (`google-cloud-waf-*`), installed with the command above; this page is this repository's own distillation of the same official page.
- For how Google Cloud manages code changes and rollouts across its own products and services, the pillar page points to "Google Cloud's approach to change": https://docs.cloud.google.com/docs/cloud-approach-to-change
- The pillar page points to the Google Cloud infrastructure reliability guide for the building blocks of infrastructure reliability: https://docs.cloud.google.com/architecture/infra-reliability-guide
- Source: https://docs.cloud.google.com/architecture/framework/reliability (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [define-reliability-based-on-user-experience-goals.md](./define-reliability-based-on-user-experience-goals.md)
- [set-targets.md](./set-targets.md)
- [build-highly-available-systems.md](./build-highly-available-systems.md)
- [horizontal-scalability.md](./horizontal-scalability.md)
- [observability.md](./observability.md)
- [graceful-degradation.md](./graceful-degradation.md)
- [perform-testing-for-recovery-from-failures.md](./perform-testing-for-recovery-from-failures.md)
- [perform-testing-for-recovery-from-data-loss.md](./perform-testing-for-recovery-from-data-loss.md)
- [conduct-postmortems.md](./conduct-postmortems.md)
