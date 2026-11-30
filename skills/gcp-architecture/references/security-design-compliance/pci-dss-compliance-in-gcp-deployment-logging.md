---
source: https://docs.cloud.google.com/architecture/pci-dss-compliance-in-gcp
---

# PCI DSS compliance on Google Cloud: deployment, logging and monitoring, and app security

How to deploy and configure instances from the base image, implement immutable audit logging, flow logs, intrusion detection, Security Command Center, Access Transparency, VPC Service Controls, alerting, log analysis, data sanitization, administrator interface requirements, and Cloud KMS. "To ensure PCI DSS compliance under section 10, ensure that every step taken in your payment-processing environment is monitored and recorded."

## Signature / Usage

### Deploying your environment

- Deployment and configuration: set up the deployment and configuration of your instances from your base image.

- Ensure you deploy the correct app every time, deploy it securely, and install no other packages during deployment. Consider an automated deployment with Terraform, which can describe the whole environment (firewall rules, gateways, load balancers, instances) in code.
- In an automated deployment you must verify the integrity of the software being deployed, third-party or your own: run an automated hash against each package as it is installed, then use an automated testing framework to run security and other tests and verify they passed.
- When deploying Compute Engine instances, design a recovery plan for instance failure. A manual plan might be sufficient if the acceptable downtime window is large enough; if not, you must design an automated recovery plan. The source points to the Disaster recovery planning guide, Designing robust systems, and Building scalable and resilient web apps for guidance.

### Configuring your environment

- Install additional software on each instance base image as needed. To avoid the complexity and risk of manual configuration, use an automated configuration management tool such as Skaffold, Chef, Puppet, Ansible or Salt.
- Automating app deployment: build the tool to securely retrieve and launch the latest app version from any secure location such as Cloud Storage. Many tools support CI/CD, which can also run automated scanning (section 11.3) and ensure code is reviewed (requirement 6.2.3).
- Capturing configuration manager logs: ensure it logs all installation details and delivers the logs to Logging and Monitoring after configuration.

### Implementing immutable audit logging

- Logging automatically produces audit logs across many products. For long-term, immutable storage use Cloud Storage bucket locks (section 10.3), a policy that makes all objects immutable and non-deletable for a specified time, from seconds to years.

### Implementing Virtual Private Cloud Flow Logs

- Setting up VPC Flow Logs: VPC Flow Logs record network flows sent or received by VM instances for network monitoring, forensics and real-time security analysis (section 10.2). Each subnet can enable or disable them independently; minimize log data by enabling them only on the in-scope CDE. Combined with egress firewall rules they let you limit outbound traffic to authorized endpoints in a way that is auditable and difficult to circumvent (requirements 1.2.1 and 1.3.4).
- For more detail than Flow Logs give, such as individual HTTP request logging, implement controls in your app or proxy outbound requests through your own reverse proxy that forwards access logs to Logging (for example a Squid proxy on Compute Engine). To avoid bottlenecks set up at least two redundant proxy servers.

### Installing the Logging agent

- After iptables is set up each server logs activity to block storage. To retain logs and alert on suspicious activity, stream them to Logging and Monitoring by installing the Logging agent on each server (section 10.3).

### Integrating an intrusion detection system

- Section 11.5 calls for an IDS. Two placements: at every entry point, or on every server. To reduce complexity and simplify compliance with 11.5, install an IDS on each server and make installation part of the startup script.
- Cloud IDS provides threat detection for intrusions, malware, spyware and command-and-control attacks, with visibility into north-south and east-west traffic (VM-to-VM, to detect lateral movement); it can simplify compliance with requirement 11.5.
- IDS logs fall in scope of PCI DSS and must be sent to Logging and Monitoring for reporting, alerting and auditing.

### Implementing Security Command Center

- Helps security teams gather data, identify threats and respond; view an inventory of cloud assets, scan storage for sensitive data, detect common web vulnerabilities and review access rights to critical resources from one dashboard. It can help comply with several requirements, including sections 5 and 6.4.

### Enabling Access Transparency

- Through Access Transparency, Logging offers near real-time logs when Google Cloud admins access your content. Cloud Audit Logs already provide visibility into the actions of your own admins, but this audit trail typically excludes actions taken by your cloud provider's support or engineering team. Example in the source: before Access Approval logging, a ticket with Google Support that required data access wouldn't have been tracked in Cloud Audit Logs; Access Approval closes that gap, capturing near real-time logs of manual, targeted access by either support or engineering. Access Approval lets you explicitly approve access to your data or configurations before it occurs and gives insight into access by Google Support and Engineering.

### Enabling Firewall Rules Logging

- Enables logging at the individual rule level; records TCP and UDP connections inside a VPC for rules you create. Useful for auditing network access or early warning of unapproved use.

### Using VPC Service Controls

- Define a security perimeter around resources such as Cloud Storage buckets, Bigtable instances and BigQuery datasets to constrain data in a VPC network and mitigate exfiltration risks (requirements 1.3.1 and 1.3.2).

### Logging internal access data

- Also log the activity of individuals with administrator access (section 10.2). Log shell commands; open source tools such as OSSEC or Tripwire can audit them and send them to logging.

### Setting up monitoring alerts

- Configure Monitoring to alert if something goes wrong (section 10.6). Cover environmental, audit and internal app events; base the strategy on the risk or attack vectors of each component. For example alert if the IDS detects intrusion attempts, successful or unsuccessful; Firewall Rules Logging can trigger alerts on attempts to violate specific network policies.

### Streaming logs to BigQuery

- Optionally route Logging logs to BigQuery (sinks) for later analysis; BigQuery is optimized for large datasets. Logging can log directly to BigQuery for logs needing near real-time analysis (requirement 10.4.1).

### Using Sensitive Data Protection to sanitize data

- For uses of in-scope app data that are not themselves in scope (analytics, development), "grant apps access to PCI data only after it has been sanitized with Sensitive Data Protection (requirement 6.5.1)."

### App security

- **Evaluating the administrator interface**: most ecommerce apps have a non-console admin interface (for example a customer service billing portal). It must have robust access controls, individualized access using multi-factor authentication (section 8.4), and audit logging (section 10.2). Logs should answer who did what, where, and when. Per section 2.2.7 all access must use strong transport encryption. Use Sensitive Data Protection to filter sensitive information before displaying it in any admin tool.
- **Using Cloud Key Management Service (Cloud KMS)**: Cloud KMS lets you manage encryption keys; generate, use, rotate and destroy AES-256, RSA 2048, RSA 3072, RSA 4096, EC P256 and EC P384 keys. It lets you remove plain-text passwords stored in code or config files, simplifying compliance with sections 2.2.2, 3.6, 3.7 and 8.2.

## Options / Props

| Capability | PCI DSS section named in the source | Google Cloud product |
|---|---|---|
| Immutable long-term logs | 10.3 | Cloud Storage bucket locks |
| Network flow records | 10.2; 1.2.1 and 1.3.4 | VPC Flow Logs |
| Ship server logs | 10.3 | Logging agent, Cloud Logging, Cloud Monitoring |
| Intrusion detection | 11.5 | Cloud IDS (or an IDS on each server) |
| Asset inventory, sensitive data scan, web vulnerabilities | 5 and 6.4 | Security Command Center |
| Exfiltration perimeter | 1.3.1 and 1.3.2 | VPC Service Controls |
| Alerting | 10.6 | Cloud Monitoring, Firewall Rules Logging |
| Near real-time log analysis | 10.4.1 | Logging to BigQuery |
| Data sanitization | 6.5.1 | Sensitive Data Protection |
| Key management | 2.2.2, 3.6, 3.7, 8.2 | Cloud KMS |
| Google-admin access visibility | not stated | Access Transparency, Access Approval |

## Notes

- Source inconsistency: the source says "before Access Approval logging, if you opened a ticket with Google Support that required data access, it wouldn't have been tracked in Cloud Audit Logs. Access Approval closes that gap, capturing near real-time logs of manual, targeted access by either support or engineering", after introducing the same logs as Access Transparency; the Access Transparency documentation (https://docs.cloud.google.com/assured-workloads/access-transparency/docs/overview, retrieved 2026-11-30) states that "Access Approval lets you authorize requests from Google personnel to access Customer Data, and Access Transparency helps you discover information about when Customer Data is accessed" and that "Access Transparency logs record the actions that Google personnel take when accessing Customer Data." Use Access Transparency for the logs of access by Google personnel, and Access Approval to approve such access before it happens; Access Approval does not replace Access Transparency logging. Both are covered by gcp-security-compliance.
- Source: https://docs.cloud.google.com/architecture/pci-dss-compliance-in-gcp (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Product names such as "Logging agent" and "Logging and Monitoring" are copied as the source writes them.
- The table in Options / Props summarizes the source's prose; the source has no such table.
- Source inconsistency: the source says "It can generate, use, rotate, and destroy AES-256, RSA 2048, RSA 3072, RSA 4096, EC P256, and EC P384 encryption keys"; the Cloud KMS documentation (https://docs.cloud.google.com/kms/docs/algorithms, retrieved 2026-11-30) states that Cloud KMS supports further algorithms such as AES-128 and ECDSA secp256k1, with availability depending on the protection level (software, HSM, single-tenant HSM, external). An implementer must treat the source's list as examples and check the supported algorithm and protection-level combination before choosing a key type. Cloud KMS is covered by gcp-security.
- Source inconsistency: the source says "Logging now offers near real-time logs when Google Cloud admins access your content"; the Access Transparency documentation (https://docs.cloud.google.com/assured-workloads/access-transparency/docs/overview, retrieved 2026-11-30) states that Access Transparency logs are produced only by the services on its supported-services list. An implementer must not assume every Google Cloud service in the PCI scope produces these logs and must check that list. Access Transparency is covered by gcp-security-compliance.
- Product setup belongs to gcp-observability (Logging, Monitoring, Firewall Rules Logging), gcp-networking (Flow Logs, Cloud IDS), gcp-security (Cloud KMS, VPC Service Controls), gcp-security-compliance (Security Command Center, Access Transparency), gcp-storage (bucket locks), gcp-bigquery, gcp-iac (Terraform).

## Related

- [pci-dss-compliance-in-gcp-overview.md](./pci-dss-compliance-in-gcp-overview.md)
- [pci-dss-compliance-in-gcp-environment-setup.md](./pci-dss-compliance-in-gcp-environment-setup.md)
