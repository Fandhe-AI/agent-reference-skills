---
source: https://docs.cloud.google.com/architecture/landing-zones/decide-security
---

# Decide the security for your landing zone: encryption and cloud provider access

Third part of the landing zone security decisions: meeting compliance requirements for encryption at rest and in transit, and additional controls for managing cloud service provider (CSP) access, followed by general security best practices. "We recommend option 1 for most use cases" in each decision.

## Signature / Usage

### Decide how to meet compliance requirements for encryption at rest

- Google Cloud automatically encrypts all content stored at rest using one or more encryption mechanisms. Depending on compliance requirements you might have to manage the keys yourself.

#### Option 1: Accept use of default encryption at rest

- Sufficient for many use cases without particular compliance requirements for key management. Example: an online gaming company that requires encryption at rest but has no key-management regulations.
- Use when: no particular requirements on how to encrypt data or manage keys; you prefer a managed service over the cost and overhead of managing keys.
- Avoid when you have compliance requirements to manage your own encryption keys.

#### Option 2: Manage encryption keys using Cloud KMS

- Cloud KMS protects data with customer-managed encryption keys (CMEK), for more control over the keys used in a project. Example: financial services needing to report to auditors how you manage keys for sensitive data.
- For additional layers of control, configure hardware security modules (HSM) or external key management (EKM) with CMEK.
- "Customer-supplied encryption keys (CSEK) are not recommended; scenarios that historically were addressed by CSEK are now better addressed by Cloud External Key Manager (Cloud EKM) because Cloud EKM has support for more services and higher availability."
- This option shifts some responsibility to application developers to follow the mandated key management. The security team can enforce it by blocking creation of non-compliant resources with CMEK organization policies.
- Use when one or more is true: you must manage the lifecycle of your own keys; you must generate key material with a FIPS 140-2 Level 3 certified HSM; you must store key material outside Google Cloud using Cloud EKM.
- Avoid when: no particular requirements for how to encrypt data or manage keys; you prefer a managed service over the cost and overhead.

#### Option 3: Tokenize data at the application layer before persisting in storage

- In addition to default encryption, develop your own solution to tokenize data before storing it. Example: a data scientist must analyze a dataset with PII without reading raw values of some sensitive fields; build an ingestion pipeline with Sensitive Data Protection to ingest and tokenize data, then persist the tokenized data to BigQuery.
- "Tokenizing data is not a control that you can centrally enforce in the landing zone." It shifts responsibility to application developers, or to a platform team building an encryption pipeline as a shared service.
- Use when particular workloads have highly sensitive data that must not be used in its raw form.
- Avoid when Cloud KMS is sufficient; additional encryption and decryption pipelines add cost, latency and complexity to applications.

### Decide how to meet compliance requirements for encryption in transit

- Google Cloud has several measures for authenticity, integrity and privacy of data in transit; depending on requirements you might also configure application layer encryption. Options 2 and 3 are additional features if option 1 is insufficient.

#### Option 1: Evaluate whether Google Cloud encryption in transit is sufficient

- VM-to-VM connections within VPC networks and peered VPC networks inside Google's production network are integrity-protected and encrypted.
- Traffic from the internet to Google services and from your VPC network to Google services terminate at the Google Front End (GFE), which also provides DDoS attack countermeasures and routes and load balances traffic to the Google Cloud services.
- Google's infrastructure uses ALTS for authentication, integrity and encryption of connections from the GFE to a Google Cloud service, and between Google Cloud services.
- Use when default encryption in transit is sufficient for your internal workloads.
- Add additional protection when you allow internet ingress traffic into your VPC network, or you're connecting to your on-premises environment (options 2 and 3).

#### Option 2: Configure additional encryption for traffic to or from your customer applications

- Configure Layer 7 encryption for application traffic to your customer applications; managed services include managed certificates and Cloud Service Mesh. Example: an external Application Load Balancer with Google-managed SSL certificates.
- Application layer encryption "is not a control that you can enforce centrally in the landing zone"; it shifts some responsibility to application developers.
- Use when applications require HTTPS or SSL traffic between components.
- Consider a limited exception when migrating compute workloads that didn't previously require encryption in transit for internal traffic on-premises; during a large-scale migration, forcing legacy applications to modernize first might cause unacceptable delay.

#### Option 3: Configure additional encryption to your on-premises environment

- With Cloud Interconnect (a direct physical connection), "traffic from your on-premises environment to Google Cloud isn't encrypted in transit by default. Therefore, if you're using Cloud Interconnect, we recommend that you enable MACsec for Cloud Interconnect as part of your landing zone."
- HA VPN for private traffic between Google Cloud and your data centers uses IPsec encryption by default.

### Decide which additional controls are necessary for managing cloud service provider access

- Auditing CSP access can be a concern during cloud adoption; Google Cloud provides multiple layers of control to verify provider access. Option 2 is an additional feature if option 1 is insufficient.

#### Option 1: Enable Access Transparency logs

- Access Transparency logs record actions taken by Google Cloud personnel in your environment, such as when troubleshooting a support case; example: a log showing the actions support staff took, including the support case number that justified it.
- Use when: you must verify that Google Cloud personnel access your content only for valid business reasons (fixing an outage or attending to support requests); you have a compliance requirement to track access to sensitive data.

#### Option 2: Enable Access Transparency logs and provider access management

- If you must grant explicit approval before a CSP can access your environment, in addition to option 1:
  - Access Approval: a manual solution that ensures that Customer Care and Google engineering require your explicit approval (through email or through a webhook) whenever they need to access your content.
  - Key Access Justifications: set a policy on Cloud KMS keys to view, approve and deny key access requests depending on the provided justification code.
- Use when: a central team should directly manage Google personnel access to your content; for Access Approval, you accept that the central capability to approve or deny each request is more important than the operational trade-off (possibly slower resolution of support cases); for Key Access Justifications, you already use Assured Workloads as part of your compliance strategy and want programmatic control over all types of access to encrypted data.
- Avoid when the operational delay from a central team with Access Approval authority responding is an unacceptable risk for workloads needing high availability and rapid Customer Care response.

### Security best practices for Google Cloud landing zones

- Provision the identities in your environment (decide-how-to-onboard-identities).
- Design a network that meets your use cases (decide-network-design).
- Implement the organization policy constraints defined in the enterprise foundations blueprint; they help prevent common issues such as creating unnecessary external IP addresses, or granting the Editor role to all service accounts.
- Review the full list of organization policy constraints to assess whether other controls are relevant. All organizations created after May 23, 2024 have Google Cloud security baseline constraints enforced when the organization resource is first created.

## Options / Props

### Encryption at rest options

| Option | Use when | Avoid when |
|---|---|---|
| 1. Default encryption at rest (recommended for most use cases) | No particular key-management requirements; prefer a managed service | Compliance requires managing your own keys |
| 2. Cloud KMS (CMEK, optionally HSM / EKM) | Manage key lifecycle; FIPS 140-2 Level 3 certified HSM key material; key material outside Google Cloud with Cloud EKM | No particular key requirements; prefer managed service |
| 3. Application-layer tokenization | Highly sensitive workloads whose data must not be used raw | Cloud KMS suffices (extra cost, latency, complexity) |

### Encryption in transit options

| Option | Use when | Notes |
|---|---|---|
| 1. Default encryption in transit (recommended for most use cases) | Default is sufficient for internal workloads | Add controls for internet ingress or on-premises connections |
| 2. Layer 7 encryption | Applications require HTTPS or SSL between components | Not centrally enforceable; consider a limited exception during large-scale migration |
| 3. MACsec for Cloud Interconnect | Using Cloud Interconnect | Traffic isn't encrypted in transit by default over Cloud Interconnect; HA VPN uses IPsec by default |

### Cloud service provider access options

| Option | Use when | Avoid when |
|---|---|---|
| 1. Access Transparency logs (recommended for most use cases) | Verify Google personnel access has valid business reasons; track access to sensitive data | Not stated |
| 2. Access Transparency + Access Approval / Key Access Justifications | Central team directly manages Google personnel access; Assured Workloads for Key Access Justifications | Approval delay unacceptable for high-availability workloads |

## Notes

- Source: https://docs.cloud.google.com/architecture/landing-zones/decide-security (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Per the official page: "The *enterprise foundations blueprint* (formerly known as the *security foundations blueprint*) is intended for architects, security practitioners, and" (https://docs.cloud.google.com/architecture/blueprints/security-foundations).
- Product setup belongs to gcp-security (Cloud KMS, CMEK, EKM), gcp-security-compliance (Access Transparency, Access Approval, Assured Workloads) and gcp-networking (MACsec, HA VPN).
- Source inconsistency: the source says Access Approval "ensures that Customer Care and Google engineering require your explicit approval (through email or through a webhook) whenever they need to access your content"; the Access Approval documentation (https://docs.cloud.google.com/assured-workloads/access-approval/docs/overview, retrieved 2026-11-30) states that a request may be approved automatically, without customer action, to address time-sensitive outages (logged in an auto approved state), that the exclusions of Access Transparency also apply, and that it is enabled per supported service. Do not assume every Google personnel access needs your explicit approval; review auto-approval, the exclusions and the supported services against your requirements. Access Approval is covered by gcp-security-compliance.
- Source inconsistency: the source says "if you're using Cloud Interconnect, we recommend that you enable MACsec for Cloud Interconnect as part of your landing zone"; the Cloud Interconnect documentation (https://docs.cloud.google.com/network-connectivity/docs/interconnect/concepts/overview, retrieved 2026-11-30) states that MACsec for Cloud Interconnect is used between your router and Google's edge routers on supported circuits. Do not assume MACsec can be enabled on every Cloud Interconnect connection; check that your circuits support it, or use HA VPN over Cloud Interconnect where it applies. Cloud Interconnect is covered by gcp-networking.
- Source inconsistency: the source says "All organizations created after May 23, 2024 have Google Cloud security baseline constraints enforced when the organization resource is first created"; the organization resource documentation (https://docs.cloud.google.com/resource-manager/docs/creating-managing-organization, retrieved 2026-11-30) states that the security baseline constraints are enforced automatically for organizations created on or after May 3, 2024 (some from February to April 2024). Do not rely on the May 23, 2024 date to decide whether a given organization already enforces the baseline; check the effective organization policies of your organization. Organization policy constraints are covered by gcp-foundation.
- The tables in Options / Props summarize the source's prose; the source has no such tables.
- Compliance statements (FIPS 140-2 Level 3, encryption behavior) are copied from the source; no additional legal claims are made here.

## Related

- [decide-security.md](./decide-security.md)
- [decide-security-monitoring-logging.md](./decide-security-monitoring-logging.md)
- [landing-zones.md](./landing-zones.md)
