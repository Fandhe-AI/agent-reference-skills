---
source: https://docs.cloud.google.com/architecture/migration-to-google-cloud-best-practices
---

# Migrate to Google Cloud: best practices for validating a migration plan (planning and operations)

Practices for planning the migration (rollback strategies, modernization, gradual rollouts, team alerting, PoC cleanup, retiring the source, updating documents) and for operating source and target environments during the migration.

## Signature / Usage

### Migration planning

Thorough planning helps avoid issues during and after the migration and effort on unanticipated tasks.

#### Develop a rollback strategy for each step of the migration plan

- Any step can produce unanticipated issues; prepare a rollback strategy for each step. To avoid losing time during an outage: periodically review and test each rollback strategy; set a maximum-allowed execution time for each migration step, after which teams start rolling back.
- Some steps are potentially disruptive: they might cause a loss (for example data loss) even if rolled back. Assess which steps are potentially disruptive.
- For each automated step, preplan a procedure for automation failure; review and test it periodically.
- For communication channels set up as part of the migration, provision backup channels so you aren't locked out (for example while setting up Partner Interconnect, also set up a backup access through the public internet in case of provisioning or configuration issues).

#### Plan to modernize and adapt your workloads

- Migration and integration take time and can present challenges. Create an overview document of the workloads' general architecture covering: dependencies on external systems and third-party middleware (storage, messaging, hosting); mechanisms to authenticate and authorize workloads; processes to integrate with IAM; runtime environment requirements; interactions with storage options such as Cloud Storage and Google Cloud databases; data transfer volume and bandwidth requirements; application code changes you might make during migration; options for integrating with Google Cloud Observability.
- Modernizing (for example integrating Google Cloud libraries for authentication, authorization, storage and observability) can require effort; plan enough time to test thoroughly.

#### Plan for gradual rollouts and deployments

- Avoid big-scale changes; deploy changes gradually. Minimize the number and size of changes; after issues in the first small rollout are resolved, later rollouts for similar changes can be larger.

#### Alert development and operations teams

- Alert the teams responsible for each workload to migrate and those responsible for the infrastructure of both environments.
- For follow-the-sun teams: cover time zones with multiple consecutive shifts (issues may not resolve in one shift); prepare to collect detailed issue information so the next shift understands what the previous shift did and why; assign specific people to each shift.

#### Remove proof-of-concept resources from the target production environment

- Before the migration, remove resources created during experiments and PoCs from the production area of the target. You can keep resources in a non-production area during the migration to help diagnose issues (compare configuration and data logs of production workloads with those of the PoCs); delete them after the migration is complete and the target is validated.

#### Define criteria to safely retire the source environment

To avoid running two environments indefinitely, define conditions such as:

- All workloads, including backups and HA and DR mechanisms, are migrated to the target.
- Migrated data is consistent, accessible and usable.
- Accuracy and completeness of migrated data fulfill the defined standard.
- Resources remaining in the source aren't dependencies for workloads out of migration scope.
- Workload performance in the target fulfills SLA targets.
- Monitoring reports no network traffic to the source that should be directed to the target.
- After the workloads run without issue in the target for a period you define, you are confident you no longer need to fall back to the source.

#### Plan to update all documents and dashboards

After the migration, update runbooks, support documents and monitoring dashboards:

- **Architectural diagrams**: reflect the Google Cloud architecture, especially if you modernize and refactor.
- **Connection and authentication**: authentication methods such as IAM, and network configurations.
- **Security**: Google Cloud security features including encryption at rest and in transit, and IAM-based access controls.
- **Maintenance and scaling**: runbooks on managed services maintenance windows, vertical and horizontal scaling, performance optimization.
- **High Availability and failover**: HA configurations, regional and zonal synchronization, failover mechanisms.
- **Backup and recovery**: align with Google Cloud and Backup and Disaster Recovery (DR) Service processes: automated backups, point-in-time recovery, export and import.
- **Disaster recovery**: align the DR plan and procedures with Google Cloud DR capabilities, then test them.
- **Monitoring and logging**: integrate Google Cloud Observability into dashboards and alerting; update Cloud Quotas documentation and how to interpret logs, metrics and alerts.

### Operations

#### Monitor your environments

- Set up a monitoring system for useful metrics, a logging system to observe the flow of operations of workloads and other components, and an alerting system that warns before a problematic event. Google Cloud Observability supports integrated monitoring, logging and alerting.
- Workloads and dependencies span environments, so you might need multiple monitoring and alerting tools. Consider when to migrate monitoring and alerting policies: for example an alert on a server being down fires when you intentionally turn the server down; that is expected but unhelpful. Continuously adjust source alerts and reconfigure them for the target.

#### Manage the migration

- Review migration performance to gather information for a retrospective and potential improvements. Questions: How long did each step take? Did any step take longer than anticipated? Were there missing steps or checks? Did any adverse events occur?

## Options / Props

### Documents to update after migration

| Area | What to update |
|---|---|
| Architectural diagrams | Google Cloud architecture, especially after modernization or refactoring |
| Connection and authentication | IAM and network configuration documentation |
| Security | Encryption at rest and in transit; IAM-based access controls |
| Maintenance and scaling | Managed services maintenance windows; vertical and horizontal scaling; performance optimization |
| High availability and failover | HA configurations; regional and zonal synchronization; failover |
| Backup and recovery | Automated backups; point-in-time recovery; export and import (Backup and DR Service) |
| Disaster recovery | DR plan aligned with Google Cloud capabilities; test it |
| Monitoring and logging | Google Cloud Observability in dashboards and alerts; Cloud Quotas; interpreting logs, metrics, alerts |

## Notes

- Source: https://docs.cloud.google.com/architecture/migration-to-google-cloud-best-practices (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- The table in Options / Props summarizes the source's prose; the source has no such table.
- Backup and DR Service belongs to gcp-storage; Cloud Observability to gcp-observability; Partner Interconnect to gcp-networking (plain-text references only).

## Related

- [migration-to-google-cloud-best-practices-assessment.md](./migration-to-google-cloud-best-practices-assessment.md)
- [migration-to-google-cloud-minimize-costs.md](./migration-to-google-cloud-minimize-costs.md)
