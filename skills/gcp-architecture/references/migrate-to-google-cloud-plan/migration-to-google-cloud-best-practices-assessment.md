---
source: https://docs.cloud.google.com/architecture/migration-to-google-cloud-best-practices
---

# Migrate to Google Cloud: best practices for validating a migration plan (assessment)

Best practices for validating the plan to migrate workloads to Google Cloud. The list isn't exhaustive and gives no guarantees of success; it is meant to stimulate discussion about changes and improvements to your plan. This part covers the assessment-related practices; planning and operations are in the companion page.

## Signature / Usage

### Make a complete assessment

Before the steps that follow the assessment phase, complete the assessment of workloads and environments. Often overlooked items:

- **Inventory**: ensure the inventory of workloads to migrate is up to date and the assessment is complete; consider how fresh and reliable the source data is and what gaps might exist.
- **Downtimes**: identify workloads that can handle downtime, when it can occur and how long it can last to minimize disruption (for example late evenings or weekends). Zero or nearly zero downtime migrations are harder: you need to design and implement redundancy for each workload and coordinate the redundant instances. Assess whether the business benefit of zero downtime outweighs the added complexity; "Where possible, avoid creating a zero-downtime requirement for a workload."
- **Clustering and redundancy**: workloads that support them can run multiple instances, even across source and target environments, which might simplify migration because they coordinate with limited intervention.
- **Configuration updates**: assess how you update the configuration of each workload; you might have to update configuration while migrating.
- **Generate multiple assessment reports**: account for different scenarios, such as different load profiles at and off peak.

### Assess the failure modes that your workloads support

- Gather the failure modes and effects the workloads support and can automatically recover from, and which need your intervention. Questions: What happens if a workload loses connectivity to the network? Can it resume where it left off after being stopped? What happens if performance of a workload or its dependencies is inadequate? What happens if two workloads have the same identifier in the architecture? What happens if a scheduled task doesn't run? What happens if two workloads process the same message?
- The migration plan itself can be a source of unsupported failure modes: check whether steps depend on the success of a condition and whether there are contingencies; such conditions indicate the plan or components might fail.
- Validate findings in a non-critical environment by simulating failures and injecting faults (for example forcibly interrupt and restore connectivity to validate automatic recovery).

### Assess your data processing pipelines

The assessment should answer: Are resources correctly sized? How long does it take to migrate the data the workloads need? Can the target accommodate the full volume of data? How do workloads behave under spikes in demand or data produced? Is there any adverse effect (latency, delays) from spikes? Do workloads need time to ramp up to expected performance after start?

- Results are often models of demand and data produced per time window; data points can vary significantly between peak and non-peak windows. For what and how to monitor, see Service Level Objectives in the SRE book.

### Ensure that you can update and deploy each workload to migrate

- During migration you might deploy fixes or roll back changes. For each workload ensure you can apply and deploy changes: where you have the source code, ensure access and the ability to build, package and deploy.
- For workloads you can't change (pre-existing, ready-made software), refactor the migration plan to include additional effort to mitigate issues after migration.

### Assess your network infrastructure

- A functional network is fundamental; load balancers and DNS servers can be used as migration tooling to direct traffic. Assess to what extent the infrastructure can support the migration.
- Load-balancing questions: What happens when you reconfigure load balancers? How long does it take for the updated configuration to take effect? When migrating with zero downtime, what happens on a traffic spike before the updated configuration is in place?
- DNS questions: Which records should be updated to point to the target and when? Which clients use them? How is the time to live (TTL) configured? Can you set the TTL to its minimum value in seconds before the migration? Do DNS clients and intermediaries respect the TTL (for example client-side DNS caching that ignores the TTL)? Remember DNS resolution involves multiple layers of caching; consider using Google Public DNS to avoid ISP DNS issues. Do you detect traffic directed at the source environment even after the migration completed?

### Consider creating a proof of concept

- A POC is a small, preliminary implementation validating feasibility, functionality and potential benefits before full commitment, and whether the migrated workloads function correctly in the target.
- Define the POC scope and specific success criteria (for example full target workload compatibility, minimal migration downtime, specific performance demands), then test and validate; capture findings, challenges and potential solutions in the migration plan documentation.
- Consider a POC to: validate migration feasibility; estimate downtime and plan for rollback (measure downtime for migrating workloads and transferring data; validate rollback scenarios); refine the migration plan (best approach, modernization or refactoring needs, risks or issues, test the migration); perform security and compliance validation (security policies, IAM roles, compliance requirements); build confidence and stakeholder buy-in; estimate costs and optimization possibilities (different target sizes and migration tools).
- Iterate through several POCs, adjusting target workloads and the migration plan until a POC fulfills the success criteria.

## Options / Props

### POC investigation areas

| Area | What to do |
|---|---|
| Validate migration feasibility | Verify applications, workloads and data function as expected in Google Cloud |
| Estimate downtime and plan for rollback | Measure downtime for migrating workloads and transferring data; validate rollback scenarios |
| Refine the migration plan | Identify best approach, modernization needs, risks; test the migration |
| Security and compliance validation | Align security policies, IAM roles and compliance requirements with organization needs |
| Build confidence and stakeholder buy-in | Show tangible benefits to leadership and technical teams |
| Estimate costs and optimization | Estimate migration costs; test target sizes and migration tools |

## Notes

- Source: https://docs.cloud.google.com/architecture/migration-to-google-cloud-best-practices (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- The table in Options / Props summarizes the source's prose; the source has no such table.
- DNS and load balancer product setup belongs to gcp-networking and gcp-load-balancing (plain-text references only).

## Related

- [migration-to-google-cloud-best-practices-planning-operations.md](./migration-to-google-cloud-best-practices-planning-operations.md)
- [migration-to-gcp-assessing-and-discovering-your-workloads-inventory.md](./migration-to-gcp-assessing-and-discovering-your-workloads-inventory.md)
