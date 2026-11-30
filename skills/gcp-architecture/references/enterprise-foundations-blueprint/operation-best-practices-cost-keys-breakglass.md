---
source: https://docs.cloud.google.com/architecture/blueprints/security-foundations/operation-best-practices
---

# Enterprise Foundations Blueprint: Operations Best Practices (Cost, SIEM, Controls Library, Keys, Secrets, Breakglass)

The second half of the operations guidance: budget alerts, cost allocation, ingesting detective-control findings into a SIEM, continuously developing controls, Cloud KMS, Secret Manager, and breakglass access. Governance and access topics are in [operation-best-practices-governance.md](./operation-best-practices-governance.md).

## Signature / Usage

### Mitigate overspending by planning budget alerts

- The blueprint implements Well-Architected Framework cost optimization practices: use a single billing account across all projects in the enterprise foundation; assign each project a `billingcode` metadata label used to allocate cost between cost centers; set budgets and alert thresholds.
- "It's your responsibility to plan budgets and configure billing alerts." The blueprint creates budget alerts for workload projects when the forecasted spending is on track to reach 120% of the budget. Significant unexpected spending increases without a clear cause can indicate a security incident and should be investigated from both cost-control and security perspectives.
- Budget alerts relate to consumption of budgets defined per project; they differ from the Billing category of Essential Contacts, which covers pricing updates, errors, and credits.
- Depending on the use case, set a budget based on an entire environment folder or all projects of a cost center instead of per project. "We also recommend that you delegate budget and alert setting to workload owners" who might set more granular thresholds. For cost guidance, the source points to FinOps hub.

### Allocate costs between internal cost centers

- Besides the prebuilt billing reports in the console, "we recommend that you export billing data to a BigQuery dataset in the `prj-c-billing-export` project" to allocate cost on custom dimensions such as internal cost centers, based on project label metadata like `billingcode`.
- Sample query grouping costs of all projects by the `billingcode` label:

```sql
#standardSQL
SELECT
   (SELECT value from UNNEST(labels) where key = 'billingcode') AS costcenter,
   service.description AS description,
   SUM(cost) AS charges,
   SUM((SELECT SUM(amount) FROM UNNEST(credits))) AS credits
FROM PROJECT_ID.DATASET_ID.TABLE_NAME
GROUP BY costcenter, description
ORDER BY costcenter ASC, description ASC
```

- For internal accounting or chargeback between cost centers, "it's your responsibility to incorporate the data that is obtained from this query into your internal processes."

### Ingest findings from detective controls into your existing SIEM

- It is your responsibility to decide how to consume the aggregated audit logs and security findings.
- If you must aggregate logs across all cloud and on-premises environments into an existing SIEM, decide how to ingest logs from `prj-c-logging` and findings from Security Command Center. Create a single export for all logs and findings if one team monitors security across the entire environment, or multiple filtered exports for multiple teams with different responsibilities.
- If log volume and cost are prohibitive, avoid duplication by retaining Google Cloud logs and findings only in Google Cloud, ensuring your teams have the right access and training to work with them there.
- For audit logs, design log views to grant access to a subset of logs in the centralized logs bucket to individual teams, instead of duplicating logs to multiple buckets, which increases storage cost.
- For security findings, grant folder-level and project-level Security Command Center roles so teams view and manage findings only for their own projects, directly in the console.

### Continuously develop your controls library

The blueprint starts with a baseline of controls to detect and prevent threats; review them and add controls based on your requirements. The mechanisms and how to extend them are in the controls table below. "These controls might evolve as your requirements and maturity on Google Cloud change."

### Manage encryption keys with Cloud Key Management Service

- Google Cloud provides default encryption at rest for all customer content; Cloud KMS gives additional control over keys. "We recommend that you evaluate whether the default encryption is sufficient, or whether you have a compliance requirement that you must use Cloud KMS to manage keys yourself."
- The blueprint provides a `prj-c-kms` project in the common folder and a `prj-{env}-kms` project in each environment folder to manage keys centrally, letting a central team audit and manage keys used by workload projects to meet regulatory and compliance requirements.
- Depending on your operational model, use a single centralized Cloud KMS project under one team, manage keys separately in each environment, or use multiple distributed instances to delegate accountability. Modify the Terraform code sample to fit.
- Optionally enforce CMEK organization policies so certain resource types always require a CMEK key and only CMEK keys from an allowlist of trusted projects can be used.

### Store and audit application credentials with Secret Manager

- "We recommend that you never commit sensitive secrets (such as API keys, passwords, and private certificates) to source code repositories." Commit the secret to Secret Manager and grant the Secret Manager Secret Accessor role to the user or service account that needs it; grant the role to an individual secret, not to all secrets in the project.
- When possible, generate production secrets automatically within CI/CD pipelines and keep them inaccessible to human users except in breakglass situations; don't grant IAM roles to view these secrets to any users or groups.
- The blueprint provides `prj-c-secrets` in the common folder and `prj-{env}-secrets` in each environment folder to manage secrets centrally. Operational models: a single centralized instance under one team, separate per environment, or multiple distributed instances so each workload team manages its own secrets. Modify the Terraform code sample as needed.

### Plan breakglass access to highly privileged accounts

- Changes to foundation resources should go through version-controlled IaC deployed by the foundation pipeline, but exceptional or emergency scenarios may need direct privileged access. "We recommend that you plan for breakglass accounts (sometimes called firecall or emergency accounts)" for emergencies or when automation breaks down.
- Example mechanisms: use existing privileged access management tools to temporarily add a user to a group predefined with highly privileged IAM roles, or use the credentials of a highly privileged account; pre-provision accounts intended only for administrator usage (for example, `dana@example.com` for daily use and `admin-dana@example.com` for breakglass); use a just-in-time privileged access application that lets a developer self-escalate.
- Operationally address: the scope and granularity of breakglass access (for example a different mechanism per business unit so they cannot disrupt each other); how the mechanism prevents abuse (approvals, for example split operations where one person holds credentials and another the MFA token); how to audit and alert on breakglass access (for example a custom Event Threat Detection module creating a finding when a predefined breakglass account is used); how to remove breakglass access and resume normal operations after the incident.
- For common privilege escalation tasks and rolling back changes, design automated workflows where a user can perform the operation without escalating their identity, to reduce human error and improve security. For systems that need regular intervention, automating the fix might be best; "Google encourages customers to adopt a zero-touch production approach to make all production changes using automation, safe proxies, or audited breakglass."

## Options / Props

### Controls library: blueprint mechanism and how to extend it

| Policy controls enforced by the blueprint | Guidance to extend these controls |
|---|---|
| Security Command Center detects vulnerabilities and threats from multiple security sources. | Define custom modules for Security Health Analytics and custom modules for Event Threat Detection. |
| The Organization Policy service enforces a recommended set of organization policy constraints on Google Cloud services. | Enforce additional constraints from the premade list of available constraints or create custom constraints. |
| Open Policy Agent (OPA) policy validates code in the foundation pipeline for acceptable configurations before deployment. | Develop additional constraints based on the guidance at GoogleCloudPlatform/policy-library. |
| Alerting on log-based metrics and performance metrics configures log-based metrics to alert on changes to IAM policies and configurations of some sensitive resources. | Design additional log-based metrics and alerting policies for log events that you expect shouldn't occur in your environment. |
| A custom solution for automated log analysis regularly queries logs for suspicious activity and creates Security Command Center findings. | Write additional queries to create findings for security events that you want to monitor, using security log analytics as a reference. |
| A custom solution to respond to asset changes creates Security Command Center findings and can automate remediation actions. | Create additional Cloud Asset Inventory feeds to monitor changes for particular asset types and write additional Cloud Run functions with custom logic to respond to policy violations. |

### Breakglass purposes

| Breakglass purpose | Description |
|---|---|
| Super admin | Emergency access to the Super admin role used with Cloud Identity, to, for example, fix issues that are related to identity federation or multi-factor authentication (MFA). |
| Organization administrator | Emergency access to the Organization Administrator role, which can then grant access to any other IAM role in the organization. |
| Foundation pipeline administrator | Emergency access to modify the resources in your CICD project on Google Cloud and external Git repository in case the automation of the foundation pipeline breaks down. |
| Operations or SRE | An operations or SRE team needs privileged access to respond to outages or incidents. This can include tasks like restarting VMs or restoring data. |

## Notes

- Billing, Cloud KMS, Secret Manager, and Security Command Center setup belong to `gcp-foundation`, `gcp-security`, and `gcp-security-compliance`; the SQL sample runs against the Cloud Billing export in BigQuery (`gcp-bigquery`). Replace `PROJECT_ID.DATASET_ID.TABLE_NAME` with your export table.
- Source: https://docs.cloud.google.com/architecture/blueprints/security-foundations/operation-best-practices (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [operation-best-practices-governance.md](./operation-best-practices-governance.md)
- [detective-controls.md](./detective-controls.md)
- [organization-structure.md](./organization-structure.md)
