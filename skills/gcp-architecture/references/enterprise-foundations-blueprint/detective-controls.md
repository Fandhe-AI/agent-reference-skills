---
source: https://docs.cloud.google.com/architecture/blueprints/security-foundations/detective-controls
---

# Enterprise Foundations Blueprint: Detective Controls

Threat detection and monitoring using a combination of built-in Security Command Center controls and custom solutions: centralized logging, Security Command Center findings and exports, automated log analysis, and automated response to asset changes.

## Signature / Usage

### Centralized logging for security and audit

- Logs are aggregated to a single project (`prj-c-logging`, which holds all resources for log storage and analytics).
- Log sinks are configured at the organization node to aggregate logs from all projects in the hierarchy. Multiple sinks send logs matching a filter to different destinations for storage and analytics.
- Optionally, configure additional tooling to export logs to a SIEM.
- For guidance on enabling additional log types and writing sink filters, the source points to the log scoping tool in the security log analytics guide.

### Threat monitoring with Security Command Center

- "We recommend that you activate Security Command Center to automatically detect threats, vulnerabilities, and misconfigurations in your Google Cloud resources." You must activate it after deploying the blueprint.
- After activation, export the findings to your existing tools or processes for triage and response. The blueprint creates the `prj-c-scc` project with a Pub/Sub topic for this integration.
- Export methods by existing tooling:
  - Console users: configure folder-level and project-level Security Command Center roles so teams view and manage findings only for their own projects.
  - Google SecOps as SIEM: ingest Google Cloud data to Google SecOps.
  - SIEM / SOAR with Security Command Center integrations: Cortex XSOAR, Elastic Stack, ServiceNow, Splunk, or QRadar.
  - External tool that can ingest findings from Pub/Sub: configure continuous exports to Pub/Sub and have the tool ingest from the topic.

### Custom solution for automated log analysis

For alerts on security events based on custom queries against logs. Custom queries supplement a SIEM by analyzing logs on Google Cloud and exporting only events that merit investigation, especially if you can't export all cloud logs to the SIEM.

- The blueprint provides a centralized log source queryable through a linked BigQuery dataset. To automate, implement the `bq-log-alerting` code sample (terraform-google-log-export) and extend the foundation; it regularly queries a log source and sends a custom finding to Security Command Center.
- Flow: logs from various sources aggregate into a centralized logs bucket with log analytics and a linked BigQuery dataset; BigQuery views query logs for the security event to monitor; Cloud Scheduler pushes an event to a Pub/Sub topic every 15 minutes and triggers Cloud Run functions; the function queries the views for new events and pushes them to Security Command Center as custom findings; Security Command Center publishes notifications about new findings to another Pub/Sub topic; an external tool such as a SIEM subscribes to ingest them.
- Example use cases: a login from a list of super admins or other highly privileged accounts you specify, changes to logging settings, changes to network routes. Extend by writing new query views, or use the security log analytics SQL query library.

### Custom solution to respond to asset changes

- "To respond to events in real time, we recommend that you use Cloud Asset Inventory to monitor asset changes." An asset feed triggers Pub/Sub notifications about resource changes in real time, then Cloud Run functions runs custom code to enforce your business logic based on whether the change should be allowed.
- Blueprint example: monitors IAM changes that add highly sensitive roles including Organization Admin, Owner, and Editor. Flow: a change is made to an allow policy; the Cloud Asset Inventory feed sends a real-time notification to Pub/Sub; Pub/Sub triggers a function; the function assesses whether the change added Organization Admin, Owner, or Editor and, if so, creates a custom security finding and sends it to Security Command Center.
- Optionally automate remediation by adding business logic in Cloud Run functions, such as reverting the allow policy to its previous state. The infrastructure and logic can be extended to custom responses for other events.

## Options / Props

### Log sources included in the sink filter

| Log source | Description |
|---|---|
| Admin Activity audit logs | You cannot configure, disable, or exclude Admin Activity audit logs. |
| System Event audit logs | You cannot configure, disable, or exclude System Event audit logs. |
| Policy Denied audit logs | You cannot configure or disable Policy Denied audit logs, but you can optionally exclude them with exclusion filters. |
| Data Access audit logs | By default, the blueprint doesn't enable data access logs because the volume and cost of these logs can be high. To determine whether you should enable data access logs, evaluate where your workloads handle sensitive data and consider whether you have a requirement to enable data access logs for each service and environment working with sensitive data. |
| VPC Flow Logs | The blueprint enables VPC Flow Logs for every subnet. The blueprint configures log sampling to sample 50% of logs to reduce cost. If you create additional subnets, you must ensure that VPC Flow Logs are enabled for each subnet. |
| Firewall policy rules logging format. | The blueprint enables Firewall Rules Logging for every firewall policy rule. If you create additional firewall policy rules for workloads, you must ensure that Firewall Rules Logging is enabled for each new rule. |
| Cloud DNS logging | The blueprint enables Cloud DNS logs for managed zones. If you create additional managed zones, you must enable those DNS logs. |
| Google Workspace audit logging | Requires a one-time enablement step that is not automated by the blueprint. For more information, see Share data with Google Cloud services. |
| Access Transparency logs | Requires a one-time enablement step that is not automated by the blueprint. For more information, see Enable Access Transparency. |

### Log sinks

| Sink | Destination | Purpose |
|---|---|---|
| `sk-c-logging-la` | Logs routed to Cloud Logging buckets with Log Analytics and a linked BigQuery dataset enabled | Actively analyze logs. Run ad hoc investigations by using Logs Explorer in the console, or write SQL queries, reports, and views using the linked BigQuery dataset. |
| `sk-c-logging-bkt` | Logs routed to Cloud Storage | Store logs long-term for compliance, audit, and incident-tracking purposes. Optionally, if you have compliance requirements for mandatory data retention, we recommend that you additionally configure Bucket Lock. |
| `sk-c-logging-pub` | Logs routed to Pub/Sub | Export logs to an external platform such as your existing SIEM. This requires additional work to integrate with your SIEM, such as the following mechanisms: - For many tools, third-party integration with Pub/Sub is the preferred method to ingest logs. - For Google Google Security Operations, you can ingest Google Cloud data to Google Security Operations without provisioning additional infrastructure. - For Splunk, you can stream logs from Google Cloud to Splunk using Dataflow. |

### Security Command Center finding sources named

| Source | What it does |
|---|---|
| Security Health Analytics | Detects common vulnerabilities and misconfigurations across Google Cloud resources. |
| Attack path exposure | Shows a simulated path of how an attacker could exploit your high-value resources, based on vulnerabilities and misconfigurations detected by other sources. |
| Event Threat Detection | Applies detection logic and proprietary threat intelligence against your logs to identify threats in near-real time. |
| Container Threat Detection | Detects common container runtime attacks. |
| Virtual Machine Threat Detection | Detects potentially malicious applications running on virtual machines. |
| Web Security Scanner | Scans for OWASP Top Ten vulnerabilities in web-facing applications on Compute Engine, App Engine, or Google Kubernetes Engine. |

## Notes

- The table in Security Command Center finding sources named summarizes the source's bullet list; the source has no such table.
- Source inconsistency: the source says Security Command Center "creates security findings from multiple sources" and that Event Threat Detection "applies detection logic and proprietary threat intelligence against your logs"; the Security Command Center documentation (https://docs.cloud.google.com/security-command-center/docs/activate-scc-for-a-project and https://docs.cloud.google.com/security-command-center/docs/concepts-event-threat-detection-overview, retrieved 2026-11-30) states that project-level Standard activation enables Security Health Analytics, that Event Threat Detection, Container Threat Detection, Virtual Machine Threat Detection and Web Security Scanner are Premium tier services, and that Event Threat Detection needs logs enabled, with most data access audit logs activated. The blueprint does not enable Data Access audit logs by default (see the log sources table above), so enable the needed Data Access logs and activate the Premium tier before relying on these detectors. Security Command Center is covered by gcp-security-compliance.
- Security Command Center, Cloud Logging, and Cloud Asset Inventory product setup belongs to the `gcp-security-compliance`, `gcp-observability`, and `gcp-foundation` skills; the `bq-log-alerting` Terraform sample to `gcp-iac`.
- Source: https://docs.cloud.google.com/architecture/blueprints/security-foundations/detective-controls (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [preventative-controls.md](./preventative-controls.md)
- [operation-best-practices-cost-keys-breakglass.md](./operation-best-practices-cost-keys-breakglass.md)
- [security-foundations.md](./security-foundations.md)
