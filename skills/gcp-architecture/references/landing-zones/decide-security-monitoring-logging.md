---
source: https://docs.cloud.google.com/architecture/landing-zones/decide-security
---

# Decide the security for your landing zone: monitoring and log aggregation

Second part of the landing zone security decisions: how to continuously monitor for insecure configurations and threats, and how to centrally aggregate necessary logs. In each decision "We recommend option 1 for most use cases"; the others are alternatives if option 1 doesn't apply.

## Signature / Usage

### Decide how to continuously monitor for insecure configurations and threats

- Cloud adoption brings new challenges: existing tools that monitor long-lived servers may not suit autoscaling or ephemeral services and might not monitor serverless resources at all. Evaluate security tools that work with the full range of cloud services you might adopt, and continuously monitor for cloud standards like the CIS Benchmark for Google Cloud.

#### Option 1: Use Security Command Center

- "We recommend that you activate Security Command Center at the organization level." It helps you: evaluate your security and data attack surface; provide asset inventory and discovery; identify misconfigurations, vulnerabilities and threats; mitigate and remediate risks.
- Enabling it at the beginning of the landing zone build gives the security team near real-time visibility on insecure configurations, threats and remediation options, to assess whether the landing zone meets requirements and is ready for developers.
- Use when: you want posture management and threat detection integrated with all Google Cloud services without additional integration effort; you want the same threat intelligence, machine learning and advanced methods Google uses to protect its own services; your SOC lacks the skills or capacity to generate threat insights from a large volume of cloud logs.
- Avoid when your existing security tools can fully address ephemeral or serverless cloud resources, monitor for insecure configurations and identify threats at scale.

#### Option 2: Use your existing security tools for cloud security posture management and threat detection

- Third-party tools with similar functions exist, and you might already have cloud-native multi-cloud tools. Security Command Center and third-party tools can be used together: ingest finding notifications from Security Command Center into another tool, or add a third-party security service to the Security Command Center dashboard.
- Example: instead of ingesting a large volume of logs into an existing SIEM for the SOC to analyze, configure the SIEM to ingest only the finding notifications Security Command Center produces.
- Use when your existing tools can fully address ephemeral or serverless resources, monitor for insecure configurations and identify threats at scale.
- Avoid when: your SOC lacks the skills or capacity to generate insights from the vast volume of cloud logs; integrating multiple third-party tools with multiple Google Cloud services adds more complexity than value.

### Decide how to centrally aggregate necessary logs

- Most audit logs are stored in the project that produced them. As the environment grows, it can be untenable for an auditor to check logs in every project, so decide how logs are centralized and aggregated for internal audit and security operations.

#### Option 1: Retain logs in Google Cloud by using aggregated logs sinks

- "We recommend that you configure a centralized organization-wide log sink for audit logs and other logs that are required by your security team." Use the logs scoping tool to identify the required logs and whether those types need explicit enablement.
- Example: the security team wants a central record of resources users create and an immutable record of data access for certain highly sensitive workloads. One sink aggregates administrator activity audit logs from all projects into an Observability Analytics bucket in a central project for impromptu investigations; a second sink sends data access audit logs from projects with sensitive workloads into a Cloud Storage bucket for long-term retention.
- Use when: the security team expects a central record of all audit logs or specific log types; logs must be stored in a restricted-access environment outside the control of the workload or teams that produced them.
- Avoid when: there is no central requirement for consistent audit logs across workloads; individual project owners fully manage their own audit logs.

#### Option 2: Retain audit logs in Google SecOps with direct ingestion

- If you use Google Security Operations as a SIEM, automatically ingest supported log types (including Cloud Logging, Cloud Asset Inventory metadata and Security Command Center findings) in real time via direct ingestion.
- You may combine options 1 and 2: for example a platform team that needs centralized logs in Google Cloud without access to Google SecOps, and a security operations team that needs logs from multiple cloud providers and only has access to Google SecOps.
- For log types beyond those supported for export, configure your own log feeds (feed management, default parsers).
- Use when you're using Google SecOps. Avoid when you're not, or you need more granular control over log ingestion than direct ingestion's defaults.

#### Option 3: Export required audit logs to storage outside of Google Cloud

- After centralizing log types in an aggregate sink, ingest its contents to another platform outside Google Cloud (for example a third-party SIEM aggregating audit logs across multiple cloud providers, where the tool works with serverless resources and the SOC has the skills and capacity).
- "This option can potentially be very expensive because of the network egress cost in Google Cloud, as well as the storage cost and capacity in the other environment. Rather than exporting every available log, we recommend that you be selective about which logs are required in the external environment."
- Use when you must store logs from all environments and cloud providers in a single central location.
- Avoid when: existing systems lack capacity or budget for a large volume of additional cloud logs; they need integration effort for each log type and format; you collect logs without a clear goal of how they'll be used.

## Options / Props

### Monitoring options

| Option | Use when | Avoid when |
|---|---|---|
| 1. Security Command Center at the organization level (recommended for most use cases) | Integrated posture management and threat detection; Google's threat intelligence; SOC lacks skills or capacity for raw cloud logs | Existing tools fully handle ephemeral/serverless resources, insecure configurations and threats at scale |
| 2. Existing security tools (alone or with Security Command Center) | Existing tools fully handle ephemeral/serverless resources, insecure configurations and threats at scale | SOC lacks skills/capacity for raw logs; integration complexity exceeds value |

### Log aggregation options

| Option | Use when | Avoid when |
|---|---|---|
| 1. Aggregated log sinks, logs retained in Google Cloud (recommended for most use cases) | Central record of audit logs or specific log types; restricted-access storage outside producing teams' control | No central audit log requirement; project owners manage their own audit logs |
| 2. Google SecOps direct ingestion | You use Google SecOps | You don't use it; you need more granular ingestion control than the defaults |
| 3. Export outside Google Cloud | Need all environments and cloud providers' logs in one place | Insufficient capacity or budget; per-type integration effort; no clear goal for the logs |

## Notes

- Source: https://docs.cloud.google.com/architecture/landing-zones/decide-security (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source inconsistency: the source says Security Command Center is "a security posture management and threat detection tool that is integrated with all Google Cloud services without additional integration effort"; the Security Command Center documentation (https://docs.cloud.google.com/security-command-center/docs/service-tiers, retrieved 2026-11-30) states that threat detection services such as Event Threat Detection and Virtual Machine Threat Detection are available in the Premium and Enterprise tiers and not in the Standard tiers, and that the Enterprise tier will shut down on May 21, 2027 (organizations on it move to Premium on or after that date). Do not assume threat detection comes with every activation; choose the service tier that includes the detections you need. Security Command Center is covered by gcp-security-compliance.
- The tables in Options / Props summarize the source's prose; the source has no such tables.
- Per the official page: "The *enterprise foundations blueprint* (formerly known as the *security foundations blueprint*) is intended for architects, security practitioners, and" (https://docs.cloud.google.com/architecture/blueprints/security-foundations). The source points to its Detective controls page for log guidance.
- Product setup belongs to gcp-security-compliance (Security Command Center) and gcp-observability (log sinks, Cloud Audit Logs, Observability Analytics); Cloud Storage retention to gcp-storage.

## Related

- [decide-security.md](./decide-security.md)
- [decide-security-encryption-provider-access.md](./decide-security-encryption-provider-access.md)
- [decide-resource-hierarchy.md](./decide-resource-hierarchy.md)
