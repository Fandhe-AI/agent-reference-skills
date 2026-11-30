---
source: https://docs.cloud.google.com/architecture/dr-scenarios-planning-guide
---

# Disaster recovery planning guide

First part of a DR series for Google Cloud. It gives an overview of the DR planning process: RTO / RPO, cold / warm / hot DR patterns, how to build a detailed plan, security and compliance controls for the recovered environment, and how to test the plan.

## Signature / Usage

### Basics of DR planning

- DR is a subset of business continuity planning. DR planning begins with a business impact analysis that defines two key metrics.
- Recovery time objective (RTO): the maximum acceptable length of time that your application can be offline. Usually defined as part of a larger service level agreement (SLA).
- Recovery point objective (RPO): the maximum acceptable length of time during which data might be lost from your application due to a major incident. It varies by how the data is used: frequently modified user data could have an RPO of a few minutes; less critical, infrequently modified data could have an RPO of several hours. It describes only a length of time, not the amount or quality of lost data.
- Typically, the smaller your RTO and RPO values (the faster the application must recover), the more the application costs to run. Smaller values often mean greater complexity, so administrative overhead follows a similar curve (for example managing distribution between two physically separated data centers and replication).
- RTO and RPO roll up into the service level objective (SLO), a key measurable element of an SLA. An SLA is the entire agreement (what service is provided, support, times, locations, costs, performance, penalties, responsibilities). SLOs are specific, measurable characteristics of the SLA (availability, throughput, frequency, response time, quality). An SLA can contain many SLOs. RTOs and RPOs are measurable and should be considered SLOs.
- High availability (HA) does not entirely overlap with DR, but often must be taken into account when thinking about RTO and RPO. With a globally distributed system, if something goes wrong in one region the application continues to provide service even if less widely available; in essence that application invokes its DR plan.

### Why Google Cloud

- Google Cloud can greatly reduce the costs associated with RTO and RPO compared with fulfilling them on premises. DR planning must account for: capacity, security (physical), network infrastructure (firewalls, load balancers), support (skilled technicians), bandwidth (peak load), facilities (equipment and power).
- Features relevant to DR: a global network (backbone, software-defined networking, edge caching); redundancy (multiple PoPs; data mirrored automatically across storage devices in multiple locations); scalability (managed services such as Cloud Run, Compute Engine, and Firestore scale automatically); security; compliance (regular independent third-party audits; certifications such as ISO 27001, SOC 2/3, PCI DSS 3.0).

### DR patterns

- Patterns are cold, warm, or hot; they indicate how readily the system can recover. Flat-tire analogy:
  - Cold: no spare tire; call someone to bring a new tire; the trip stops until help arrives.
  - Warm: spare tire and replacement kit; you can get back on the road with what you have, but must stop to repair.
  - Hot: run-flat tires; you might slow down, but no immediate impact on the journey (the issue must eventually be addressed).

### Creating a detailed DR plan

- Design according to your recovery goals: combine application and data recovery techniques; look at RTO and RPO values and which DR pattern meets them. Examples: historical compliance-oriented data does not need speedy access, so a large RTO and cold pattern is appropriate; an interrupted online service needs data and the user-facing part recovered as quickly as possible, so a hot pattern is more appropriate; an email notification system, typically not business critical, is probably a candidate for a warm pattern.
- Design for end-to-end recovery: a plan for backing up or archiving data is not enough; address the full recovery process, from backup to restore to cleanup.
- Make your tasks specific: each task in the plan should consist of one or more concrete, unambiguous commands or actions. "Run the restore script" is too general; "Open a shell and run `/home/example/restore.sh`" is precise and concrete.

### Implementing control measures

- Add controls to prevent disasters and to detect issues before they occur. Example: a monitor that sends an alert when a data-destructive flow (such as a deletion pipeline) exhibits unexpected spikes or unusual activity; the monitor could also terminate the pipeline processes if a certain deletion threshold is reached.

### Preparing your software

- Verify that you can install your software: it can be installed from source or from a preconfigured image; you are appropriately licensed for software deployed on Google Cloud (check with the supplier).
- Make sure needed Compute Engine resources are available in the recovery environment; this might require preallocating or reserving instances.
- Design continuous deployment for recovery (CD): consider where in the recovered environment you will deploy artifacts; plan where to host the CD environment and artifacts so they are available and operational in a disaster.

### Implementing security and compliance controls

- The same controls that apply in production must apply to the recovered environment, and compliance regulations also apply.
- Configure security the same for the DR and production environments:
  - Network controls must provide the same separation and blocking as the source production environment (Shared VPC and firewalls for centralized networking and security control; subnets; inbound and outbound traffic). Use service accounts to implement least privilege for applications that access Google Cloud APIs, and use service accounts as part of the firewall rules.
  - Grant users the same access to the DR environment as in production. Ways to synchronize permissions:
    - Production on Google Cloud: replicating IAM policies is straightforward; use IaC tools like Terraform to deploy IAM policies to production, then the same tools to bind the policies to corresponding resources in the DR environment while standing it up.
    - Production on premises: map functional roles (such as network administrator and auditor) to IAM policies with appropriate IAM roles (the IAM docs have example functional role configurations for networking and audit logging).
    - Configure IAM policies to grant appropriate permissions to products (for example restrict access to specific Cloud Storage buckets).
    - Production on another cloud provider: map the permissions in the other provider's IAM policies to Google Cloud IAM policies.
- Verify your DR security: after configuring permissions, create a test environment and verify that permissions granted to users match those users have on premises.
- Make sure users can access the DR environment: do not wait for a disaster. Grant appropriate access rights to users, developers, operators, data scientists, security administrators, network administrators and other roles. If you use an alternative identity system, make sure accounts are synced with your Cloud Identity account. Get users who need DR access to sign in, resolve authentication issues, and incorporate DR sign-ins into regular DR tests. Enable OS login on the Google Cloud projects that constitute the DR environment to centrally manage administrative access to VMs.
- Train users on how to perform, in Google Cloud, actions they do in production (such as logging in and accessing VMs), using the test environment, in ways that safeguard system security.
- Make sure that the DR environment meets compliance requirements:
  - Restrict access to only those who need it; make sure PII data is redacted and encrypted.
  - If you perform regular penetration tests on production, include the DR environment in that scope and carry out regular tests by standing up a DR environment.
  - While the DR environment is in service, backfill collected logs into the log archive of the production environment; export audit logs collected through Cloud Logging to the main log sink archive using the export sink facilities. For application logs, create a mirror of your on-premises logging and monitoring environment; if production is on another cloud provider, map its logging and monitoring to equivalent Google Cloud services. Have a process to format input into the production environment.
- Treat recovered data like production data: same permissions, encryption and audit requirements. Know where backups are located and who is authorized to restore data. Make the recovery process auditable: after a DR, be able to show who had access to the backup data and who performed the recovery.

### Making sure your DR plan works

- Maintain more than one data recovery path: your connection method to Google Cloud might become unavailable in a disaster. Implement an alternative means of access so you can transfer data to Google Cloud, and regularly test that the backup path is operational.
- Test your plan regularly: note issues and adjust the plan. You can test recovery scenarios at minimal cost on Google Cloud. Recommended:
  - Automate infrastructure provisioning with IaC tools like Terraform. If production is on premises, have a monitoring process that can start the DR process when it detects a failure and trigger the appropriate recovery actions.
  - Monitor your environments with Google Cloud Observability (logging and monitoring accessible through API calls, so recovery scenarios can be deployed by reacting to metrics). When designing tests, have monitoring and alerting in place that can trigger appropriate recovery actions.
  - Test that permissions and user access work in the DR environment as in production; perform penetration testing on the DR environment; perform a test in which your usual access path to Google Cloud does not work.

## Options / Props

### DR patterns

| Pattern | Analogy | Example given in the source |
| --- | --- | --- |
| Cold | No spare tire; trip stops until help arrives | Historical compliance-oriented data (large RTO) |
| Warm | Spare tire and kit; stop the journey to repair | Email notification system (typically not business critical) |
| Hot | Run-flat tires; no immediate impact | Online service that must recover data and user-facing part as quickly as possible |

### Metrics

| Term | Meaning |
| --- | --- |
| RTO | Maximum acceptable length of time that the application can be offline |
| RPO | Maximum acceptable length of time during which data might be lost due to a major incident |
| SLO | Specific, measurable characteristic of an SLA (availability, throughput, frequency, response time, quality); RTOs and RPOs should be considered SLOs |

## Notes

- Source: https://docs.cloud.google.com/architecture/dr-scenarios-planning-guide (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- The tables in Options / Props summarize the source's prose; the source has no such tables.
- Product-level setup of Shared VPC, firewalls, IAM, OS Login and Terraform belongs to the gcp-foundation, gcp-networking and gcp-iac skills.
- The series also contains pages on locality-restricted data analytics use cases and cloud infrastructure outages that are not distilled here: https://docs.cloud.google.com/architecture/dr-scenarios-locality-restricted-data-analytics and https://docs.cloud.google.com/solutions/disaster-recovery/architecture

## Related

- [dr-scenarios-building-blocks.md](./dr-scenarios-building-blocks.md)
- [dr-scenarios-for-data.md](./dr-scenarios-for-data.md)
- [dr-scenarios-for-applications.md](./dr-scenarios-for-applications.md)
- [architecting-disaster-recovery-for-locality-restricted-workloads.md](./architecting-disaster-recovery-for-locality-restricted-workloads.md)
