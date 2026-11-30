---
source: https://docs.cloud.google.com/architecture/framework/security/implement-security-by-design
---

# Implement security by design

This security principle incorporates robust security features, controls, and practices into the design of cloud applications, services, and platforms. From ideation to operations, security is more effective when embedded as an integral part of every stage of the design process.

## Signature / Usage

### Principle overview

"Secure by default" and "secure by design" are often used interchangeably but are distinct approaches (per Google's overview of its Secure by Design commitment):

- Secure by default: ensures a system's default settings are a secure mode, minimizing the actions users or administrators must take to secure the system, providing a baseline level of security for all users.
- Secure by design: proactively incorporates security considerations throughout the development lifecycle: anticipating threats and vulnerabilities early and making design choices that mitigate risks, using secure coding practices, conducting security reviews, and embedding security throughout the design process. It is an overarching philosophy so security "isn't an afterthought but is an integral part of a system's design".

### Choose system components that help to secure your workloads

Relevant to all focus areas.

- Select robust hardware and software components; consider deployment patterns and configurations to reduce the attack surface and limit potential damage.
- In application code, use straightforward, safe, and reliable libraries, abstractions, and application frameworks to eliminate classes of vulnerabilities. Scan software libraries with third-party tools, or use Assured Open Source Software, which reduces software supply chain risks by using OSS packages that Google uses and secures.
- Infrastructure must use networking, storage, and compute options that support safe operation and align with security requirements and risk acceptance levels, for both internet-facing and internal workloads.

### Build a layered security approach

Focus areas: AI and ML security, infrastructure security, identity and access management, data security. Implement security at each layer of the application and infrastructure stack with a defense-in-depth approach.

- Use the security features in each platform component. To limit access and identify the blast radius in a security incident: simplify the design for flexibility where possible; document the security requirements of each component; incorporate a robust secured mechanism for resiliency and recovery requirements.
- Perform a risk assessment with an industry-standard framework relevant to cloud and your regulatory requirements (example: Cloud Security Alliance Cloud Controls Matrix, CCM); it gives a catalog of risks and corresponding controls.
- Remember the shared responsibility arrangement: cloud risks differ from on-premises (for example, the provider bears hardware-stack vulnerabilities), and the boundaries differ between IaaS, PaaS, and SaaS for each provider.
- Design a mitigation plan using technical, administrative, and operational controls, contractual protections, and third-party attestations. A threat modeling method such as the OWASP application threat modeling method helps identify gaps.

### Use hardened and attested infrastructure and services

Relevant to all focus areas.

- A mature security program mitigates new vulnerabilities described in security bulletins, remediates existing deployments, and secures VM and container images. Use OS- and application-specific hardening guides and benchmarks such as the CIS benchmark for Google Cloud.
- Compute Engine: custom images must be patched by you; alternatively use Google-provided curated OS images (patched regularly). To run containers on VMs, use Google-curated Container-optimized OS images.
- GKE: "we recommend that you enable node auto-upgrades" so Google updates nodes with the latest patches; Google manages and patches GKE control planes. To further reduce container attack surface, use distroless images (ideal for security-sensitive applications, microservices, and when minimizing image size and attack surface is paramount).
- For sensitive workloads, use Shielded VM: prevents malicious code from being loaded during the VM boot cycle; provides boot security, integrity monitoring, and a Virtual Trusted Platform Module (vTPM).
- OS Login: connect to VMs using IAM permissions as the source of truth instead of SSH keys, so SSH keys need not be managed; access is tied to the employee lifecycle and revoked with the account; supports Google two-factor authentication.
- In GKE, ensure containers are stateless and immutable: employees don't modify or interactively access containers; to change one, build a new image and redeploy. Enable SSH access to underlying containers only in specific debugging scenarios.
- Use organization policies to set constraints or guardrails, applied across the organization or at folder or project level. Examples: disable external IP address allocation to VMs; restrict resource creation to specific geographical locations; disable the creation of service accounts or their keys.

### Encrypt data at rest and in transit

Focus areas: infrastructure security, data security. Encryption is a foundational control and part of data governance; an effective strategy includes access control, data segmentation and geographical residency, auditing, and encryption based on a careful assessment of requirements.

- At rest: Google Cloud encrypts customer data at rest by default, no action required. Options for envelope encryption and key management exist; identify solutions for key generation, storage, and rotation. Customer-managed encryption keys (CMEKs) can be created in Cloud KMS, software-based or HSM-protected to meet regulatory or compliance requirements (such as regular key rotation). Cloud KMS Autokey automates provisioning and assignment of CMEKs. Bring your own keys from a third-party key management system with Cloud External Key Manager (Cloud EKM).
- In transit: "We strongly recommend that data be encrypted in-transit." Google encrypts and authenticates data in transit at one or more network layers when it moves outside physical boundaries not controlled by Google. All VM-to-VM traffic within a VPC network and between peered VPC networks is encrypted. MACsec for traffic over Cloud Interconnect; IPsec for Cloud VPN. Protect application-to-application traffic with TLS and mTLS configurations in Apigee and Cloud Service Mesh for containerized applications.
- In use: data isn't encrypted by default while in use in memory. If handling confidential data, mitigate threats to confidentiality and integrity of the application or data in system memory with Confidential Computing, which provides a trusted execution environment for compute workloads.

## Options / Props

| Recommendation | Focus areas | Google Cloud products named |
| --- | --- | --- |
| Choose system components that help to secure your workloads | all | Assured Open Source Software |
| Build a layered security approach | AI and ML security; infrastructure security; identity and access management; data security | (risk assessment: CSA CCM; OWASP threat modeling) |
| Use hardened and attested infrastructure and services | all | curated OS images, Container-optimized OS, GKE node auto-upgrades, distroless images, Shielded VM (vTPM), OS Login, organization policies |
| Encrypt data at rest and in transit | infrastructure security; data security | Cloud KMS (CMEK, HSM, Autokey), Cloud EKM, MACsec, Cloud VPN (IPsec), Apigee, Cloud Service Mesh, Confidential Computing |

## Notes

- Disabling service account creation or keys, external IPs, and similar organization policies are the source's examples; policy setup belongs to `gcp-foundation`; KMS to `gcp-security`; Confidential Computing to `gcp-compute`.
- The table in Options / Props summarizes the source's prose; the source has no such table.
- Source: https://docs.cloud.google.com/architecture/framework/security/implement-security-by-design (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [security.md](./security.md)
- [implement-shift-left-security.md](./implement-shift-left-security.md)
- [implement-zero-trust.md](./implement-zero-trust.md)
