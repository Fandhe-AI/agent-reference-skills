---
source: https://docs.cloud.google.com/architecture/landing-zones/decide-security
---

# Decide the security for your Google Cloud landing zone (overview, service account credentials, data exfiltration)

Security decisions and recommended options for a landing zone, for security specialists, CISOs and architects. It assumes a central team (security or platform team) enforces these controls; because the focus is enterprise-scale environments, some strategies might be less relevant for small teams. This page covers the decision list, the example architecture, limiting persistent service account credentials and mitigating data exfiltration through Google APIs. Monitoring and log aggregation are in decide-security-monitoring-logging; encryption and provider access in decide-security-encryption-provider-access.

## Signature / Usage

### Decision points for securing your Google Cloud landing zone

- How to limit persistent credentials for service accounts.
- How to mitigate data exfiltration through Google APIs.
- How to continuously monitor for insecure configurations and threats.
- How to centrally aggregate necessary logs.
- How to meet compliance requirements for encryption at rest.
- How to meet compliance requirements for encryption in transit.
- Which additional controls are necessary for managing cloud service provider access.

### Architecture diagram: example security controls architecture

Controls vary by industry, target workloads and compliance requirements. The example applies:

- Service account key management to mitigate risk from long-lived service account credentials.
- VPC Service Controls: a perimeter around sensitive resources restricting access from outside.
- Security Command Center monitoring for insecure configurations and threats.
- A centralized log sink collecting audit logs from all projects.
- Google default encryption at rest for all data persisted to disk.
- Google default encryption in transit on layer 3 and layer 4 network paths.
- Access Transparency for visibility and control over how Google can access your environment.

### Decide how to limit persistent credentials for service accounts

- Service accounts are machine identities used to grant IAM roles to workloads. "A service account key is a persistent credential, and any persistent credentials are potentially high risk. We don't recommend that you let developers freely create service account keys."
- Risks: a key accidentally committed to a public Git repository lets an external attacker authenticate; a key in an internal repository lets a malicious insider escalate privileges.
- Strategy: provide viable alternatives, limit the proliferation of persistent credentials, and manage how they are used. Alternatives: "Choose the right authentication method for your use case".
- "We recommend option 1 for most use cases." "All organizations created after May 23, 2024 have Google Cloud security baseline constraints enforced when the organization resource is first created. This change makes option 1 the default option."

#### Option 1: Restrict use of persistent service account keys

- "We recommend that you don't permit any users to download service account keys because exposed keys are a common attack vector."
- Implement:
  - Configure the organization policy constraint `constraints/iam.disableServiceAccountKeyCreation` to prevent creating and downloading persistent credentials.
  - Educate teams on alternatives; users and applications outside Google Cloud can authenticate with service account impersonation or workload identity federation instead of a key.
  - Design a process for exceptions when a key is the only viable option (for example, a third-party SaaS product that requires a key to read logs).
- Avoid when you already have tooling that generates short-lived API credentials for service accounts.

#### Option 2: Use additional access management tools to generate short-lived credentials

- Alternative to option 1: generate short-lived credentials for service accounts, which create less risk than persistent keys. Develop your own tooling or use third-party solutions such as Hashicorp Vault.
- Use when you've already invested in a third-party tool for short-lived credentials, or have sufficient budget and capacity to develop your own solution.
- Avoid when you don't have existing tooling to grant short-lived credentials, or lack capacity to build it.

### Decide how to mitigate data exfiltration through Google APIs

- Google APIs have public endpoints available to all customers. Every API resource is subject to IAM controls, but data could be accessed with stolen credentials, exfiltrated by malicious insiders or compromised code, or exposed through a misconfigured IAM policy.
- VPC Service Controls addresses these risks but "also introduces complexity to your access model, so you must design VPC Service Controls to meet your unique environment and use case."
- "We recommend option 1 for most use cases."

#### Option 1: Configure VPC Service Controls broadly across your environment

- "We recommend that you design your environment within one or more VPC Service Controls perimeters that restrict all supported APIs." Configure exceptions with access levels or ingress policies so developers can reach the services they need, including console access where needed.
- Use when: the services you intend to use support VPC Service Controls and workloads don't require unrestricted internet access; you store sensitive data whose exfiltration would be a significant loss; you have consistent attributes for developer access that can be configured as perimeter exceptions.
- Avoid when workloads require unrestricted internet access or services not supported by VPC Service Controls.

#### Option 2: Configure VPC Service Controls for a subset of your environment

- Configure only the subset of projects that contain sensitive data and internal-only workloads: simpler design and operation for most projects while still prioritizing data protection.
- Examples: a perimeter around only the few projects with BigQuery datasets containing sensitive data, with ingress and egress rules for narrow analyst exceptions; in a three-tier application, a presentation tier project outside the perimeter and the application and data tier projects (with sensitive data) inside it, with ingress and egress rules for granular cross-perimeter communication.
- Use when: only limited and well-defined projects contain sensitive data; some workloads are internal only while others need public internet access or depend on unsupported services; configuring all projects creates too much overhead or too many workarounds.
- Avoid when many projects could potentially contain sensitive data.

#### Option 3: Don't configure VPC Service Controls

- Particularly if the operational overhead outweighs the value. Example: no consistent developer access pattern to base an ingress policy on (for example IT operations outsourced to multiple third parties, so no managed devices or consistent IP addresses).
- Use when: you use services that don't support VPC Service Controls; workloads are internet facing and don't contain sensitive data; you lack consistent developer access attributes such as managed devices or known IP ranges.
- Avoid when you have sensitive data in your Google Cloud environment.

## Options / Props

### Service account credential options

| Option | Use when | Avoid when |
|---|---|---|
| 1. Restrict persistent service account keys (recommended for most use cases; default for organizations created after May 23, 2024) | Not stated in the source | You already generate short-lived credentials for service accounts |
| 2. Short-lived credentials via additional tooling | Existing third-party tool, or budget and capacity to build your own | No existing tooling or capacity to build it |

### VPC Service Controls options

| Option | Use when | Avoid when |
|---|---|---|
| 1. Broadly across the environment (recommended for most use cases) | Services support VPC Service Controls; no unrestricted internet access needed; sensitive data; consistent developer access attributes | Unrestricted internet access needed or unsupported services |
| 2. Subset of the environment | Limited, well-defined projects with sensitive data; mixed internal and internet-facing workloads; broad rollout too costly | Many projects could contain sensitive data |
| 3. Not configured | Unsupported services; internet-facing workloads without sensitive data; no consistent developer access attributes | Sensitive data in the environment |

## Notes

- Source: https://docs.cloud.google.com/architecture/landing-zones/decide-security (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- The source links the "Google Cloud enterprise foundations blueprint" preventative controls at https://docs.cloud.google.com/architecture/security-foundations/preventative-controls. Per the official page: "The *enterprise foundations blueprint* (formerly known as the *security foundations blueprint*) is intended for architects, security practitioners, and" (https://docs.cloud.google.com/architecture/blueprints/security-foundations).
- The tables in Options / Props summarize the source's prose; the source has no such tables.
- The page lists the constraint name only inline, so there is no fenced code on this page.
- Product setup (organization policy constraints: gcp-foundation; VPC Service Controls: gcp-security) belongs to the product skills.
- Source inconsistency: the source says "All organizations created after May 23, 2024 have Google Cloud security baseline constraints enforced when the organization resource is first created" and names the constraint `constraints/iam.disableServiceAccountKeyCreation`; the organization resource documentation (https://docs.cloud.google.com/resource-manager/docs/creating-managing-organization, retrieved 2026-11-30) states that the security baseline constraints are enforced automatically for organizations created on or after May 3, 2024 (some from February to April 2024), and lists the managed constraint `constraints/iam.managed.disableServiceAccountKeyCreation`; the service account constraints documentation (https://docs.cloud.google.com/resource-manager/docs/organization-policy/restricting-service-accounts, retrieved 2026-11-30) states that the managed `iam.managed.disableServiceAccountKeyCreation` and the legacy `iam.disableServiceAccountKeyCreation` both exist, and that the legacy one is enforced by default for organizations created on or after May 3, 2024. Do not rely on the May 23, 2024 date or on a single constraint name to decide whether a given organization already enforces the baseline; check the effective organization policies of your organization. Organization policy constraints are covered by gcp-foundation.

## Related

- [decide-security-monitoring-logging.md](./decide-security-monitoring-logging.md)
- [decide-security-encryption-provider-access.md](./decide-security-encryption-provider-access.md)
- [landing-zones.md](./landing-zones.md)
- [decide-network-design.md](./decide-network-design.md)
