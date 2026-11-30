---
source: https://docs.cloud.google.com/architecture/hybrid-multicloud-secure-networking-patterns/meshed-pattern
---

# Meshed pattern

Establishes a hybrid network architecture spanning multiple computing environments in which all systems can communicate with one another and aren't limited to one-way communication, subject to the security requirements of the applications.

## Signature / Usage

### When it applies

- Primarily to tiered hybrid, partitioned multicloud, or bursting architectures; also applicable to business continuity design to provision a DR environment in Google Cloud.
- Communication requirements:
  - Workloads communicate across environment boundaries using private RFC 1918 IP addresses.
  - Communication can be initiated from either side; specifics vary with applications and security requirements.
  - Firewall rules must allow traffic between specific IP address sources and destinations per the application requirements; ideally use a multi-layered security approach to restrict traffic flows in a fine-grained fashion between and within environments.

### Architecture

- All environments should use an overlap-free RFC 1918 IP address space.
- On the Google Cloud side, deploy workloads into a single or multiple shared VPCs or non-shared VPCs, aligned with the projects and resource hierarchy design.
- The Google Cloud VPC network extends to other environments (on-premises or another cloud) through one of the hybrid and multicloud connectivity options.
- Limit communications to the allowed source and destination IP addresses with any of, or a combination of: firewall rules or firewall policies; an NVA with next generation firewall (NGFW) inspection capabilities in the network path; Cloud Next Generation Firewall Enterprise with intrusion prevention service (IPS) for deep packet inspection without changing the network design or routing.

### Variations

- One VPC per environment. Reasons: the cloud environment requires network-level separation of VPC networks and resources in line with the resource hierarchy design (optionally a separate project per environment for administrative domain separation; use a shared VPC for each environment such as development, testing and production to centrally manage network resources and isolate environments); scale requirements beyond the VPC quotas of a single VPC or project. Each VPC integrates directly with the on-premises or other cloud environment using VPNs, or Cloud Interconnect with multiple VLAN attachments. It can be applied on a landing zone hub-and-spoke topology where a single (or multiple) hybrid connection is shared with all spoke VPCs via a transit VPC that terminates the hybrid connectivity and the spoke VPCs; the design can be expanded by adding an NVA with NGFW inspection at the transit VPC.
- Use a centralized application layer firewall: if requirements mandate Layer 7 and deep packet inspection beyond Cloud Next Generation Firewall, use an NGFW appliance hosted in an NVA that "must meet the security needs of your organization"; pass all cross-environment traffic through it. Apply it on the landing zone hub-and-spoke topology with centralized appliances. The NVA is the perimeter security layer, enables inline inspection and enforces strict access control; to inspect east-west and north-south flows the design might include multiple segments with different levels of security access controls.
- Microservices zero trust distributed architecture: applicable with containerized applications, as in the mirrored pattern. Key difference: communication between workloads in Google Cloud and other environments can be initiated from either side; traffic must be controlled and fine-grained, based on application and security requirements, using Cloud Service Mesh.

### Meshed pattern best practices

- Before anything else, decide the resource hierarchy design and the design required to support any project and VPC; this helps select the optimal networking architecture.
- Use a zero trust distributed architecture when using Kubernetes within the private environment and Google Cloud.
- With centralized NVAs, define multiple segments with different levels of security access controls and traffic inspection policies based on application security requirements.
- Consider NVA high availability to avoid a single point of failure; follow the HA and redundancy guidance of the security vendor that supplies the NVAs.
- For increased privacy, data integrity and a controlled communication model, expose applications through APIs using API gateways such as Apigee and Apigee hybrid with end-to-end mTLS; a shared VPC with Apigee in the same organization resource can also be used.
- If a Google Cloud based application must be exposed to the public internet, consider the recommendations in Networking for internet-facing application delivery.
- To protect Google Cloud services and mitigate data exfiltration risk, use VPC Service Controls to specify service perimeters at the project or VPC network level; you can extend service perimeters to a hybrid environment over an authorized VPN or Cloud Interconnect.
- Review the general best practices.
- For stricter isolation and more fine-grained access between applications hosted in Google Cloud and other environments, consider one of the gated patterns.

## Notes

- VPC Service Controls belongs to `gcp-security`; VPC / Interconnect / Cloud NGFW to `gcp-networking`; Apigee to `gcp-apigee` (API proxies and policies) and `gcp-apigee-ops` (provisioning, networking and Apigee hybrid).
- Source inconsistency: the source says Cloud Next Generation Firewall Enterprise with IPS implements deep packet inspection "without changing the network design or routing"; the Cloud NGFW documentation (https://docs.cloud.google.com/firewall/docs/about-firewall-endpoints and https://docs.cloud.google.com/firewall/docs/about-intrusion-prevention, retrieved 2026-11-30) states that a firewall endpoint is zonal, that the endpoint and the protected workloads must be in the same zone (zones without an attached endpoint get no inspection), that intranode visibility for GKE is unsupported, and that inspecting egress traffic from serverless workloads is not supported. Plan a firewall endpoint in each zone that hosts protected workloads, and do not count on inspection of serverless egress or GKE intranode traffic. Cloud NGFW is covered by gcp-networking.
- Source: https://docs.cloud.google.com/architecture/hybrid-multicloud-secure-networking-patterns/meshed-pattern (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [mirrored-pattern.md](./mirrored-pattern.md)
- [gated-patterns.md](./gated-patterns.md)
- [general-best-practices.md](./general-best-practices.md)
