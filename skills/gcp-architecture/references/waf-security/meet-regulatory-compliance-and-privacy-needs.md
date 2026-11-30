---
source: https://docs.cloud.google.com/architecture/framework/security/meet-regulatory-compliance-and-privacy-needs
---

# Meet regulatory, compliance, and privacy needs

This security principle helps identify and meet regulatory, compliance, and privacy requirements for cloud deployments. These requirements influence many decisions about the security controls used for workloads in Google Cloud.

## Signature / Usage

### Principle overview

- Cloud regulatory requirements depend on: laws and regulations that apply to your organization's physical locations; those that apply to your customers' physical locations; your industry's regulatory requirements.
- Privacy regulations define how you can obtain, process, store, and manage users' data. "You own your own data, including the data that you receive from your users. Therefore, many privacy controls are your responsibility, including controls for cookies, session management, and obtaining user permission."

### Recommendations to address organizational risks

Focus area for all: cloud governance, risk, and compliance.

#### Identify risks to your organization

- Before creating and deploying resources, complete a risk assessment that determines the security features needed for internal security requirements and external regulatory requirements. It yields a catalog of organization-specific risks and informs about capability to detect and counteract threats.
- Perform a risk analysis immediately after deployment and whenever business needs, regulatory requirements, or threats to your organization change.
- Cloud risks differ from on-premises because of the shared responsibility model, which varies by service (IaaS, PaaS, SaaS) and usage. Use a cloud-specific risk assessment framework like the Cloud Controls Matrix (CCM) and threat modeling such as OWASP application threat modeling. For expert help, contact your Google account representative or consult Google Cloud's partner directory.
- After cataloging risks, decide whether to accept, avoid, transfer, or mitigate each.

#### Mitigate your risks

Mitigate risks with technical controls, contractual protections, and third-party verifications or attestations.

- Technical controls: built-in cloud security controls like firewalls and logging, and possibly third-party tools. Two categories: Google Cloud's security controls (for example, secure the on-premises to cloud connection with Cloud VPN and Cloud Interconnect); and Google's internal controls and auditing against insider access to customer data (audit logs give near real-time logs of Google administrator access).
- Contractual protections: legal commitments for Google Cloud services. The Cloud Data Processing Addendum (CDPA) describes commitments on processing and security of data, the access controls limiting Google support engineers' access to customers' environments, and the logging and approval process. "We recommend that you review Google Cloud's contractual controls with your legal and regulatory experts, and verify that they meet your requirements."
- Third-party verifications or attestations: a third-party vendor audits the cloud provider (for example, attestations for ISO/IEC 27017 guidelines); current certifications and letters of attestation are in the Compliance resource center.

### Recommendations to address regulatory and compliance obligations

A typical compliance journey has three stages: assessment, gap remediation, and continual monitoring.

#### Assess your compliance needs

- Start with a thorough review of all regulatory obligations and how the business implements them. The Compliance resource center provides service support for various regulations and Google Cloud certifications and attestations.
- Contact sales to request help from a Google compliance specialist, or your account manager to request a compliance workshop. See "Assuring Compliance in the Cloud" for tools and resources.

#### Automate implementation of compliance requirements

Determine whether you can automate implementation of compliance requirements, using compliance-focused capabilities and blueprints with recommended configurations for a compliance regime.

- Assured Workloads builds on Google Cloud controls. It lets you:
  - Select your compliance regime; the tool automatically sets baseline personnel access controls for it.
  - Set the data location with organization policies so that your data at rest and your resources remain only in that region.
  - Select the key-management option (such as the key rotation period).
  - Select access criteria for Google support personnel to meet certain regulatory requirements such as FedRAMP Moderate (for example, whether personnel have completed appropriate background checks).
  - Use Google-owned and Google-managed encryption keys that are FIPS-140-2 compliant and support FedRAMP Moderate compliance; for an added layer of control and separation of duties, use customer-managed encryption keys (CMEK).
- Blueprints and solution guides include recommended configurations and Terraform modules; modify them to incorporate your security policies.

#### Monitor your compliance

Focus areas: cloud governance, risk, and compliance; logging, monitoring, and auditing. Most regulations require monitoring particular activities, including access-related activities.

- Access Transparency: near real-time logs when Google Cloud administrators access your content.
- Firewall Rules Logging: records TCP and UDP connections inside a VPC network for rules you create; useful for auditing network access or early warning of unapproved use.
- VPC Flow Logs: record network traffic flows sent or received by VM instances.
- Security Command Center Premium: monitor for compliance with various standards.
- OSSEC (or another open source tool): log activity of individuals with administrator access.
- Key Access Justifications: view the reasons for a key-access request.
- Security Command Center notifications: alerts on noncompliance (for example, users disabling two-step verification or over-privileged service accounts); automatic remediation can be set up for specific notifications.

### Recommendations to manage your data sovereignty

Focus area: cloud governance, risk, and compliance. Data sovereignty provides a mechanism to prevent Google from accessing your data; you approve access only for provider behaviors you agree are necessary.

- Store and manage encryption keys outside the cloud.
- Grant access to these keys based on detailed access justifications.
- Protect data in use with Confidential Computing.

#### Manage your operational sovereignty

Assurances that Google personnel can't compromise your workloads: restrict the deployment of new resources to specific provider regions; limit Google personnel access based on predefined attributes such as citizenship or geographic location.

#### Manage software sovereignty

Assurances that you control the availability of workloads and run them wherever you want without dependence or lock-in to a single provider, including the ability to survive events that require quickly changing where workloads are deployed and what outside connection is allowed. Google Cloud supports hybrid and multicloud deployments; for on-premises deployments chosen for data sovereignty, Google Distributed Cloud is a combination of hardware and software that brings Google Cloud into your data center.

### Recommendations to address privacy requirements

Google Cloud controls that promote privacy: default encryption of all data at rest, in transit, and while being processed; safeguards against insider access; support for numerous privacy regulations. The recommendations address additional controls you can implement.

- Control data residency (cloud governance, risk, and compliance): data residency is where data is stored at rest; requirements vary by system design objectives, industry regulatory concerns, national law, tax implications, and culture. Start by understanding data type and location, determining risks and applicable laws, and controlling where data is stored or goes. Use resource location policies to restrict where resources are created and limit where data is replicated between regions; the location property of a resource identifies where the service is deployed and who maintains it.
- Classify your confidential data (data security): define what data is confidential (for example credit card numbers, addresses, phone numbers, other PII). Use Sensitive Data Protection to set classifications, then tag and tokenize data before storing it in Google Cloud. Knowledge Catalog offers a catalog service for storing, managing, and accessing metadata.
- Lock down access to sensitive data (data security; identity and access management): place sensitive data in its own service perimeter with VPC Service Controls to mitigate data exfiltration from Google-managed services; set IAM access controls for that data; configure multifactor authentication (MFA) for all users who require access to sensitive data.

## Options / Props

### Blueprints and solution guides by requirement

| Requirement | Blueprints and solution guides |
| --- | --- |
| FedRAMP | - Google Cloud FedRAMP implementation guide - Setting up a FedRAMP Aligned Three-Tier Workload on Google Cloud |
| HIPAA | - Protecting healthcare data on Google Cloud - Setting up a HIPAA-aligned workload using Data Protection Toolkit |

### Sovereignty types

| Type | Assurance | Mechanisms named |
| --- | --- | --- |
| Data sovereignty | Prevent Google from accessing your data | Encryption keys stored and managed outside the cloud, access justifications, Confidential Computing |
| Operational sovereignty | Google personnel can't compromise your workloads | Resource location restriction, Google personnel access limits by attributes |
| Software sovereignty | Control workload availability and placement without lock-in | Hybrid and multicloud deployments, Google Distributed Cloud |

### Mitigation types

| Type | Meaning |
| --- | --- |
| Technical controls | Built-in cloud controls such as firewalls and logging; possibly third-party tools |
| Contractual protections | Legal commitments such as the CDPA |
| Third-party verifications or attestations | Third-party audits such as ISO/IEC 27017 |

## Notes

- Source inconsistency: the source lists "Default encryption of all data when it's at rest, when it's in transit, and while it's being processed." The Well-Architected Framework page on security by design (https://docs.cloud.google.com/architecture/framework/security/implement-security-by-design, retrieved 2026-11-30) states that "data isn't encrypted by default while it's in use in memory". The Confidential VM documentation (https://docs.cloud.google.com/confidential-computing/confidential-vm/docs/confidential-vm-overview, retrieved 2026-11-30) states that Confidential VM instances "use hardware-based memory encryption to help ensure that your data and applications can't be read or modified while in use". Encryption at rest and in transit is the default; protecting data in use requires a feature you choose, such as Confidential VM. Confidential Computing is covered by gcp-compute.
- Assured Workloads, Access Transparency, Key Access Justifications, and Security Command Center belong to `gcp-security-compliance`; external key management, VPC Service Controls, and Sensitive Data Protection to `gcp-security`; organization policies to `gcp-foundation`; Knowledge Catalog to `gcp-knowledge-catalog`.
- The Sovereignty types and Mitigation types tables in Options / Props summarize the source's prose; the source has no such tables.
- Source: https://docs.cloud.google.com/architecture/framework/security/meet-regulatory-compliance-and-privacy-needs (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source inconsistency: the source says "View near real-time logs when Google Cloud administrators access your content"; the Access Transparency documentation (https://docs.cloud.google.com/assured-workloads/access-transparency/docs/overview, retrieved 2026-11-30) states that only the services on its supported-services list produce Access Transparency logs, and that administrative access is logged once Access Transparency is enabled. An implementer must enable Access Transparency and check that the services in use are supported, and must not assume complete coverage of administrator access. Access Transparency is covered by gcp-security-compliance.
- Source inconsistency: the source says "your data at rest and your resources remain only in that" region; the Assured Workloads data residency documentation (https://docs.cloud.google.com/assured-workloads/docs/data-residency, retrieved 2026-11-30) states that residency commitments apply to Customer Data at rest for services that can be configured for data location, that Customer Data does not include resource identifiers, attributes or other data labels, that Service Data (metadata) is stored as described in the Geography and regions documentation, and that Customer Data in use is processed only within the country of the selected region (or within the European Union for an EU region, not necessarily the same country). An implementer must not assume that every resource, identifier or processing step stays in the selected region and must check which services support data location configuration. Assured Workloads is covered by gcp-security-compliance.
- Source inconsistency: the source says "meet certain regulatory requirements such as FedRAMP Moderate"; the Assured Workloads frameworks documentation (https://docs.cloud.google.com/assured-workloads/docs/frameworks-overview, retrieved 2026-11-30) lists Data Boundary for FedRAMP Moderate as Preview. An implementer must not treat the FedRAMP Moderate data boundary framework as generally available and must check its current status before relying on it. Assured Workloads is covered by gcp-security-compliance.

## Related

- [security.md](./security.md)
- [shared-responsibility-shared-fate.md](./shared-responsibility-shared-fate.md)
- [implement-security-by-design.md](./implement-security-by-design.md)
