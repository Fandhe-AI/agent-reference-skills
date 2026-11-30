---
source: https://docs.cloud.google.com/architecture/framework/security/implement-zero-trust
---

# Implement zero trust

This security principle ensures comprehensive security across cloud workloads by eliminating implicit trust, applying least privilege to access control, enforcing explicit validation of all access requests, and adopting an assume-breach mindset to enable continuous verification and security posture monitoring.

## Signature / Usage

### Principle overview

- The zero-trust model shifts security from perimeter-based security to an approach where no user or device is inherently trustworthy; every access request must be verified regardless of origin: authenticate and authorize every user and device, validate their context (location and device posture), and grant least privilege access to only the necessary resources.
- It helps minimize the impact of breaches, protects sensitive data and applications against unauthorized access, and helps ensure confidentiality, integrity, and availability of data and resources.

### Secure your network

Focus area: infrastructure security. A zero-trust model "isn't a singular product or solution"; it is a holistic integration of multiple security layers and best practices.

- Access control: enforce access controls based on user identity and context with Chrome Enterprise Premium and Identity-Aware Proxy (IAP), shifting security from the network perimeter to individual users and devices.
- Network security: secure connections between on-premises, Google Cloud, and multicloud.
  - Use private connectivity from Cloud Interconnect and IPsec VPNs.
  - Use Private Service Connect to secure access to Google Cloud services and APIs.
  - Use Cloud Service Mesh egress gateways to secure outbound access from GKE workloads and related products.
- Network design: delete default networks in existing projects and disable the creation of default networks in new projects; plan network and IP address allocation carefully to avoid conflicts; limit the number of VPC networks per project.
- Segmentation: isolate workloads but keep centralized network management.
  - Use multiple VPC networks and define firewall policies and rules at the organization, folder, and VPC network levels.
  - Use Shared VPC to centralize network administration for resources in separate projects (for example, service project administrators create Compute Engine instances that use approved subnets from the host project).
  - To prevent data exfiltration, establish secure perimeters around sensitive Google Cloud APIs and services with VPC Service Controls, and use strict egress firewall rules to restrict internet-bound traffic.
- Perimeter security: protect against DDoS attacks and web application threats with Google Cloud Armor; configure security policies to allow, deny, or redirect traffic at the Google Cloud edge.
- Automation: automate infrastructure provisioning with IaC (Terraform, Jenkins, Cloud Build) for consistent security configurations, simplified deployments, and rapid rollbacks.
- Secure foundation: use the Enterprise foundations blueprint, which provides prescriptive guidance and automation scripts to implement security best practices and configure Google Cloud resources securely.

### Verify every access attempt explicitly

Focus areas: identity and access management, security operations (SecOps), logging, auditing, and monitoring. Implement strong authentication and authorization for any user, device, or service. "Don't rely on location or network perimeter as a security control. Don't automatically trust any user, device, or service, even if they are already inside the network." Implement strong identity verification such as multi-factor authentication (MFA), with access decisions based on granular policies using context such as user role, device posture, and location.

- Unified identity management: use a single identity provider (IdP). Google Cloud supports federation with most IdPs, including on-premises Active Directory, extending existing identity management and enabling SSO. Without an existing IdP, consider Cloud Identity Premium or Google Workspace.
- Limited service account permissions: use service accounts carefully, grant only the permissions each needs, and use Workload Identity Federation for applications running on GKE or outside Google Cloud.
- Robust processes: implement identity governance to track access, risks, and policy violations; review and update processes for granting and auditing access-control roles and permissions.
- Strong authentication: SSO for user authentication and MFA for privileged accounts (methods include Titan Security Keys); for workload authentication use OAuth 2.0 or signed JSON Web Tokens (JWTs).
- Least privilege: enforce least privilege and separation of duties; avoid overprovisioning user access; consider just-in-time privileged access for sensitive operations.
- Logging: enable audit logging for administrator and data access activities; scan logs with Security Command Center or Google Security Operations; configure log retention to balance security needs with storage costs.

### Monitor and maintain your network

Focus areas: logging, auditing, and monitoring; application security; SecOps; infrastructure security. Assume that an attacker is already inside your environment.

- Centralized logging and monitoring: collect and analyze security logs from all cloud resources; establish baselines for normal network behavior, detect anomalies, and continuously analyze traffic flows for suspicious patterns.
- Insights into network performance and security: use tools like Network Analyzer; monitor for unusual protocols, unexpected connections, or sudden spikes in data transfer.
- Vulnerability scanning and remediation: regularly scan networks and applications; Security Command Center can automatically identify vulnerabilities in Compute Engine instances, containers, and GKE clusters; prioritize remediation by severity and potential impact.
- Intrusion detection: monitor traffic and block or alert on suspicious events with Cloud Intrusion Detection System (Cloud IDS) and the Cloud NGFW intrusion prevention service.
- Security analysis: consider Google SecOps to correlate security events from various sources, analyze alerts in real time, and facilitate incident response.
- Consistent configurations: use configuration management tools.

## Options / Props

| Recommendation | Focus areas | Products named |
| --- | --- | --- |
| Secure your network | infrastructure security | Chrome Enterprise Premium, IAP, Cloud Interconnect, Cloud VPN, Private Service Connect, Cloud Service Mesh, Shared VPC, VPC Service Controls, Cloud Armor, Terraform, Cloud Build |
| Verify every access attempt explicitly | IAM; SecOps; logging, auditing, and monitoring | Cloud Identity Premium, Google Workspace, Workload Identity Federation, Titan Security Keys, Security Command Center, Google Security Operations |
| Monitor and maintain your network | logging, auditing, and monitoring; application security; SecOps; infrastructure security | Network Analyzer, Security Command Center, Cloud IDS, Cloud NGFW intrusion prevention, Google SecOps |

## Notes

- Product setup belongs to `gcp-security` (IAP, Cloud Armor, VPC Service Controls), `gcp-networking` (Private Service Connect, Shared VPC, Cloud VPN, Cloud Interconnect, Cloud IDS, Cloud NGFW), `gcp-security-compliance` (Security Command Center), and `gcp-foundation` (Workload Identity Federation, IAM).
- The Enterprise foundations blueprint (formerly the security foundations blueprint) is covered in the `enterprise-foundations-blueprint` category of this skill; its URL path still uses `security-foundations`: https://docs.cloud.google.com/architecture/blueprints/security-foundations (quote: "The *enterprise foundations blueprint* (formerly known as the *security foundations blueprint*)").
- The table in Options / Props summarizes the source's prose; the source has no such table.
- Source: https://docs.cloud.google.com/architecture/framework/security/implement-zero-trust (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source inconsistency: the source says "for applications that run on GKE or run outside Google Cloud to access resources securely"; the GKE documentation on Workload Identity Federation for GKE (https://docs.cloud.google.com/kubernetes-engine/docs/how-to/workload-identity, retrieved 2026-11-30) states that it is always enabled on Autopilot clusters but must be enabled on a Standard cluster before node pools can use it, and that granting IAM roles directly to the Kubernetes ServiceAccount principal is preferred, with linking to an IAM service account used only when the target API has limitations. An implementer must enable it on Standard clusters and must not assume it is active by default. Workload Identity Federation for GKE is covered by gcp-gke.
- Source inconsistency: the source says "which can automatically identify vulnerabilities in your Compute Engine instances, containers, and GKE clusters"; the Security Command Center service tiers documentation (https://docs.cloud.google.com/security-command-center/docs/service-tiers, retrieved 2026-11-30) states that the detection services depend on the service tier, for example Vulnerability Assessment for Google Cloud on Compute Engine VMs is limited on the Standard tier and full on Premium, and container and VM threat detection are Premium services. An implementer must check that the activated tier includes the services needed and must not assume all of them are active. Security Command Center is covered by gcp-security-compliance.

## Related

- [security.md](./security.md)
- [implement-security-by-design.md](./implement-security-by-design.md)
- [implement-preemptive-cyber-defense.md](./implement-preemptive-cyber-defense.md)
