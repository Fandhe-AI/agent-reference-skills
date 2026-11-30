---
source: https://docs.cloud.google.com/architecture/framework/security
---

# Security, privacy, and compliance pillar overview

The Security, Privacy and Compliance pillar provides recommendations to help design, deploy, and operate cloud workloads that meet security, privacy, and compliance requirements. Recommendations are grouped into core security principles, and each is mapped to one or more focus areas of cloud security.

## Signature / Usage

### Approach

- All stakeholders must adopt a collaborative approach, and "cloud security is a shared responsibility between you and Google".
- Each principle-based recommendation highlights guidance about the use and configuration of Google Cloud products and capabilities to improve security posture.

### Core principles

Every principle is important; depending on organization and workload requirements you might prioritize certain principles.

- Implement security by design: integrate cloud security and network security considerations from the initial design phase; Google Cloud provides architecture blueprints and recommendations.
- Implement zero trust: a "never trust, always verify" approach where access is granted based on continuous verification of trust; supported by products like Chrome Enterprise Premium and Identity-Aware Proxy (IAP).
- Implement shift-left security: implement controls early in the software development lifecycle; avoid security defects before system changes are made, and detect and fix security bugs early, fast, and reliably after changes are committed; supported by Cloud Build, Binary Authorization, and Artifact Registry.
- Implement preemptive cyber defense: a proactive approach with robust fundamental measures like threat intelligence, as a foundation for more effective threat detection and response; aligns with Google Cloud's approach to layered security controls.
- Use AI securely and responsibly: develop and deploy AI systems responsibly and securely; aligned with the AI and ML perspective and Google's Secure AI Framework (SAIF).
- Use AI for security: use AI capabilities (Gemini in Security and platform-security capabilities) to improve existing security systems and processes, increase automation of remedial work, and ensure security hygiene.
- Meet regulatory, compliance, and privacy needs: adhere to industry-specific regulations, compliance standards, and privacy requirements; supported by Assured Workloads, Organization Policy Service, and the compliance resource center.

### Organizational security mindset

A security-focused mindset should be ingrained in organizational culture: think about security during system design, assume zero trust, integrate security features throughout development, think proactively about cyber-defense, use AI securely and for security, and consider regulatory, privacy, and compliance requirements. This builds a security-first culture that proactively addresses threats, protects assets, and helps ensure responsible technology usage.

### Agent skill

The pillar has an agent skill, `google-cloud-waf-security`. Install and update commands:

```bash
npx skills add google/skills --skill google-cloud-waf-security
```

```bash
npx skills update
```

- When prompted, specify the AI agents for which to install the skill and the installation scope (project or global).
- If `npx` is not available, install Node.js (includes `npm` and `npx`).

## Options / Props

### Audiences

| Audience | What this document provides |
| --- | --- |
| Chief information security officers (CISOs), business unit leaders, and IT managers | A general framework to establish and maintain security excellence in the cloud and to ensure a comprehensive view of security areas to make informed decisions about security investments. |
| Security architects and engineers | Key security practices for the design and operational phases to help ensure that solutions are designed for security, efficiency, and scalability. |
| DevSecOps teams | Guidance to incorporate overarching security controls to plan automation that enables secure and reliable infrastructure. |
| Compliance officers and risk managers | Key security recommendations to follow a structured approach to risk management with safeguards that help to meet compliance obligations. |

### Focus areas of cloud security

| Focus area | Activities and components | Related Google Cloud products, capabilities, and solutions |
| --- | --- | --- |
| Infrastructure security | - Secure network infrastructure. - Encrypt data in transit and at rest. - Control traffic flow. - Secure IaaS and PaaS services. - Protect against unauthorized access. | - Cloud Next Generation Firewall (Cloud NGFW) - VPC Service Controls - Google Cloud Armor - Secure Web Proxy |
| Identity and access management | - Use authentication, authorization, and access controls. - Manage cloud identities. - Manage identity and access management policies. | - Cloud Identity - Google's Identity and Access Management (IAM) service - Workforce Identity Federation - Workload Identity Federation |
| Data security | - Store data in Google Cloud securely. - Control access to the data. - Discover and classify the data. - Design necessary controls, such as encryption, access controls, and data loss prevention. - Protect data at rest, in transit, and in use. | - Google's IAM service - Sensitive Data Protection - VPC Service Controls - Cloud Key Management Service - Confidential Computing |
| AI and ML security | - Apply security controls at different layers of the AI and ML infrastructure and pipeline. - Ensure model safety. | - Google's SAIF - Model Armor |
| Security operations (SecOps) | - Adopt a modern SecOps platform and set of practices, for effective incident management, threat detection, and response processes. - Monitor systems and applications continuously for security events. | - Google Security Operations |
| Application security | - Secure applications against software vulnerabilities and attacks. | - Artifact Registry - Artifact Analysis - Binary Authorization - Assured Open Source Software - Cloud Armor - Web Security Scanner |
| Cloud governance, risk, and compliance | - Establish policies, procedures, and controls to manage cloud resources effectively and securely. | - Organization Policy - Cloud Asset Inventory - Security Command Center - Resource Manager |
| Logging, auditing, and monitoring | - Analyze logs to identify potential threats. - Track and record system activities for compliance and security analysis. | - Cloud Logging - Cloud Monitoring - Cloud Audit Logs - VPC Flow Logs |

## Notes

- Google also publishes these guidelines as Agent Skills (`google-cloud-waf-*`), installed with the command above; this page is this repository's own distillation of the same official page.
- Product setup belongs to the product skills: `gcp-security` (KMS, VPC Service Controls, IAP, Cloud Armor, Binary Authorization), `gcp-security-compliance` (Security Command Center, Assured Workloads, Model Armor), `gcp-foundation` (IAM, Organization Policy, Workforce / Workload Identity Federation), `gcp-networking` (Cloud NGFW, Secure Web Proxy), `gcp-observability` (logging and monitoring).
- Source: https://docs.cloud.google.com/architecture/framework/security (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [implement-security-by-design.md](./implement-security-by-design.md)
- [implement-zero-trust.md](./implement-zero-trust.md)
- [implement-shift-left-security.md](./implement-shift-left-security.md)
- [implement-preemptive-cyber-defense.md](./implement-preemptive-cyber-defense.md)
- [use-ai-securely-and-responsibly.md](./use-ai-securely-and-responsibly.md)
- [use-ai-for-security.md](./use-ai-for-security.md)
- [meet-regulatory-compliance-and-privacy-needs.md](./meet-regulatory-compliance-and-privacy-needs.md)
- [shared-responsibility-shared-fate.md](./shared-responsibility-shared-fate.md)
