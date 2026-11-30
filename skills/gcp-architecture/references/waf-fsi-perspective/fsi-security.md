---
source: https://docs.cloud.google.com/architecture/framework/perspectives/fsi/security
---

# FS perspective: Security

Principles and recommendations to address the security, privacy, and compliance requirements of financial services (FS) workloads in Google Cloud, aligned with the security pillar of the Well-Architected Framework. FS organizations "are highly attractive to cybercriminals due to the vast amounts of sensitive data that they manage"; the consequences of a breach include significant financial losses, long-term reputational damage, and significant regulatory fines, so FS workloads need stringent security controls.

## Signature / Usage

### Shared responsibilities

- "Google Cloud is responsible for securing the underlying infrastructure, including physical security and network security. You are responsible for securing data and applications, configuring access control, and configuring and managing security services."
- The Google Cloud partner ecosystem offers security integration and managed services.

Core principles: implement security by design; implement zero trust; implement shift-left security; implement preemptive cyber defense; use AI securely and responsibly, and use AI for security; meet regulatory, compliance, and privacy needs; prioritize security initiatives.

### Implement security by design

Financial regulations like the Payment Card Industry Data Security Standard (PCI DSS), the Gramm-Leach-Bliley Act (GLBA) in the United States, and various national financial data protection laws mandate that security is integrated into systems from the outset.

- Apply least privilege through granular role-based access control (RBAC) in Identity and Access Management (IAM). "The use of RBAC is a key requirement in many financial regulations."
- Enforce security perimeters around sensitive services and data with VPC Service Controls: segment and protect sensitive data and resources, help prevent data exfiltration and unauthorized access.
- Define security configurations as code with infrastructure as code (IaC) tools like Terraform: embeds controls from initial deployment for consistency and auditability.
- Scan application code by integrating Static Application Security Testing (SAST) into the CI/CD pipeline with Cloud Build; establish automated security gates to prevent deployment of non-compliant code.
- Provide a unified interface for security insights with Security Command Center (continuous monitoring and early detection of misconfigurations or threats that could lead to regulatory breaches). To meet standards such as ISO 27001 and NIST 800-53, use posture management templates.
- Track the reduction in vulnerabilities identified in production deployments and the percentage of IaC deployments that adhere to security best practices; Security Command Center can detect and show vulnerabilities and compliance information.

### Implement zero trust

Zero trust protects workloads against internal and external threats; it "advocates for continuous verification of every user and device, which eliminates implicit trust and mitigates lateral movement".

- Enable context-aware access based on user identity, device security, location, and other factors by combining IAM controls with Chrome Enterprise Premium; ensures continuous verification before access to financial data and systems.
- Provide secure and scalable identity and access management with Identity Platform (or your external identity provider if you use Workforce Identity Federation). Set up multi-factor authentication (MFA) and other controls.
- Implement MFA for all user accounts, especially accounts with access to sensitive data or systems.
- Support audits and investigations with comprehensive logging and monitoring of user access and network activity.
- Enable private and secure communication between services within Google Cloud and on-premises, without exposing traffic to the public internet, with Private Service Connect.
- Implement granular identity controls and authorize access at the application level with Identity-Aware Proxy (IAP) "rather than relying on network-based security mechanisms like VPN tunnels"; this helps reduce lateral movement.

### Implement shift-left security

Early security testing and integration reduces the cost and complexity of remediation and the risk of incidents and non-compliance penalties.

- Integrate security scanning tools (such as container vulnerability scanning and static code analysis) into the CI/CD pipeline with Cloud Build.
- Use Artifact Registry as a secure, centralized repository for packages and container images with integrated vulnerability scanning. Use virtual repositories to mitigate dependency confusion attacks by prioritizing private artifacts over remote repositories.
- Integrate Web Security Scanner (part of Security Command Center) into development pipelines to scan web applications for common vulnerabilities.
- Implement security checks for source code, build process, and code provenance with the Supply-chain Levels for Software Artifacts (SLSA) framework; enforce provenance of running workloads with solutions such as Binary Authorization; ensure workloads use only verified open-source libraries with Assured Open Source Software.
- Track vulnerabilities identified and remediated in the development lifecycle, the percentage of code deployments that pass security scans, and the reduction in security incidents caused by software vulnerabilities; for containerized workloads use the container scanning feature of Artifact Registry.

### Implement preemptive cyber defense

Financial institutions are prime targets for sophisticated cyberattacks; regulations often require robust threat intelligence and proactive defense. Preemptive cyber defense focuses on proactive detection and response using advanced analytics and automation.

- Use the threat intelligence, incident response, and security validation services of Mandiant to identify and mitigate threats proactively.
- Protect web applications and APIs from web exploits and DDoS attacks at the network edge with Google Cloud Armor.
- Aggregate and prioritize security findings and recommendations with Security Command Center.
- Validate preemptive defenses and incident response plans with regular security simulations and penetration testing.
- Measure time to detect and respond to incidents, effectiveness of DDoS mitigation, and number of prevented cyberattacks; metrics and data are available from Google Security Operations SOAR dashboards.

### Use AI securely and responsibly, and use AI for security

AI and ML are used for FS use cases such as fraud detection and algorithmic trading; "Regulations require that these technologies be used ethically, transparently, and securely."

- Develop and deploy ML models in a secure and governed environment with Gemini Enterprise Agent Platform; model explainability and fairness metrics can help address responsible-AI concerns.
- Use Google Security Operations (AI and ML to analyze large volumes of security data, detect anomalies, automate threat response) to enhance security posture and compliance monitoring.
- Establish clear governance policies for AI and ML development and deployment, including security and ethics-related considerations.
- Align with elements of the Secure AI Framework (SAIF).
- Track accuracy and effectiveness of AI-powered fraud detection, reduction in false positives in security alerts, and efficiency gains from AI-driven security automation.

### Meet regulatory, compliance, and privacy needs

FS organizations need robust data governance policies and data classification schemes to ensure sensitive data is properly identified, protected, and managed.

- Set up data boundaries for sensitive and regulated workloads with Assured Workloads, to help meet government and industry-specific compliance requirements such as FedRAMP and CJIS.
- Identify, classify, and protect sensitive data, including financial information, with Sensitive Data Protection, to help meet data privacy regulations like GDPR and CCPA.
- Track administrative activities and access to resources with Cloud Audit Logs ("crucial for meeting audit requirements that are stipulated by many financial regulations").
- When choosing Google Cloud regions for workloads and data, consider local regulations related to data residency; the global infrastructure lets you choose regions that can help meet data residency requirements.
- Manage keys used to encrypt sensitive financial data at rest and in transit with Cloud Key Management Service; such encryption is a fundamental requirement of many security and privacy regulations.
- "Implement the controls that are necessary to address your regulatory requirements. Validate that the controls work as expected. Get the controls validated again by an external auditor to prove to the regulator that your workloads are compliant with the regulations."

### Prioritize security initiatives

Prioritize based on risk assessment and regulatory mandates, in a phased approach:

1. **Establish a strong security foundation**: core areas (identity and access management, network security, data protection) for a robust posture and comprehensive defense against evolving threats.
2. **Address critical regulations**: prioritize compliance with key regulations like PCI DSS, GDPR, and relevant national laws (data protection, legal risk mitigation, customer trust).
3. **Implement advanced security**: gradually adopt zero trust, AI-driven security solutions, and proactive threat hunting.

## Options / Props

| Principle | Google Cloud products the source names |
|-----------|----------------------------------------|
| Security by design | IAM (RBAC), VPC Service Controls, Terraform, Cloud Build (SAST), Security Command Center (posture management templates for ISO 27001 and NIST 800-53) |
| Zero trust | IAM, Chrome Enterprise Premium, Identity Platform, Workforce Identity Federation, Private Service Connect, Identity-Aware Proxy |
| Shift-left | Cloud Build, Artifact Registry (virtual repositories, container scanning), Web Security Scanner, SLSA, Binary Authorization, Assured Open Source Software |
| Preemptive cyber defense | Mandiant services, Google Cloud Armor, Security Command Center, Google Security Operations SOAR dashboards |
| AI and security | Gemini Enterprise Agent Platform, Google Security Operations, SAIF |
| Regulatory, compliance, privacy | Assured Workloads, Sensitive Data Protection, Cloud Audit Logs, Google Cloud regions, Cloud Key Management Service |

| Regulation / standard named | Where in the source |
|-----------------------------|---------------------|
| PCI DSS, GLBA, national financial data protection laws | Security by design |
| ISO 27001, NIST 800-53 | Security Command Center posture management templates |
| FedRAMP, CJIS | Assured Workloads |
| GDPR, CCPA | Sensitive Data Protection |

## Notes

- Source: https://docs.cloud.google.com/architecture/framework/perspectives/fsi/security (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- The tables in Options / Props summarize the source's prose; the source has no such tables.
- Product-level how-to belongs to `gcp-security` (VPC Service Controls, IAP, Cloud Armor, Cloud KMS, Binary Authorization, Assured OSS), `gcp-security-compliance` (Security Command Center, Assured Workloads, Audit Manager), `gcp-foundation` (IAM, Workforce Identity Federation), `gcp-networking` (Private Service Connect), `gcp-iac` (Terraform), `gcp-devops` (Cloud Build, Artifact Registry).

## Related

- [fsi.md](./fsi.md)
- [fsi-reliability.md](./fsi-reliability.md)
- [fsi-operational-excellence.md](./fsi-operational-excellence.md)
