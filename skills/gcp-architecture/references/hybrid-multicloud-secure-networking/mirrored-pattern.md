---
source: https://docs.cloud.google.com/architecture/hybrid-multicloud-secure-networking-patterns/mirrored-pattern
---

# Mirrored pattern

Replicates the design of an existing environment (or environments) to a new one. It applies primarily to architectures that follow the environment hybrid pattern, where development and testing run in one environment and staging and production in another.

## Signature / Usage

### Requirements

- Testing and production workloads aren't supposed to communicate directly with one another, but it should be possible to manage and deploy both groups consistently.
- Connect the two computing environments so that:
  - CI/CD can deploy and manage workloads across all computing environments or specific ones.
  - Monitoring, configuration management and other administrative systems work across environments.
  - Workloads can't communicate directly across environments; if necessary, communication has to be fine-grained and controlled.

### Architecture

- Workloads are distributed by functional environment (development, testing, CI/CD and administrative tooling) across separate VPCs on the Google Cloud side.
- Shared VPC is used for development and testing workloads; an extra VPC is used for CI/CD and administrative tooling. With shared VPCs, applications are managed by different teams per environment and per service project, and the host project administers and controls network communication and security controls between development and test environments and to outside the VPC.
- The CI/CD VPC is connected to the network running production workloads in the private computing environment, using one of the hybrid and multicloud connectivity options. This connection provides private network reachability to deploy and manage production workloads. "All environments should have overlap-free RFC 1918 IP address space."
- Firewall rules permit only allowed traffic. You might also use Cloud Next Generation Firewall Enterprise with intrusion prevention service (IPS) for deep packet inspection for threat prevention without changing the design or routing (Google-managed zonal firewall endpoints that use packet intercept technology).
- Peered VPCs communicate using internal IP addresses; the peering allows CI/CD and administrative systems to deploy and manage development and testing workloads.
- If development and testing instances need internet access: deploy Cloud NAT into the same Shared VPC host project network (avoids making instances directly accessible from the internet); for outbound web traffic, use Secure Web Proxy.

### Variations

- Shared VPC per environment: application- or service-level separation across environments including CI/CD and administrative tools, for organizations whose security requirements limit communication, administrative domain and access control for services managed by different teams. It provides network- and project-level isolation, enabling more fine-grained communication and IAM access control. Networking operations teams can be structured as one team managing all host projects across environments, or different teams managing host projects in their environments, based on team structure, security operations and access requirements. It can be applied to the "Shared VPC network for each environment" landing zone design option; define which communication is allowed between environments, including over the hybrid network.
- Centralized application layer firewall: when requirements mandate Layer 7 and deep packet inspection beyond Cloud Next Generation Firewall, use an NGFW appliance hosted in an NVA (offered by Google Cloud security partners), placed in the network path between VPC and the private environment using multiple network interfaces; it works with multiple shared VPCs too. The NVA acts as the perimeter security layer and enables inline traffic inspection and strict access control. For a robust multilayer strategy including VPC firewall rules and IPS, include traffic inspection and security control for both east-west and north-south flows.
- Hub-and-spoke topology: separate VPCs (including shared VPCs) for development and different testing stages, all connecting with the CI/CD and administrative VPC in hub-and-spoke. Use it if you must separate administrative domains and functions in each environment. It helps when applications need a common set of services (monitoring, configuration management, CI/CD, authentication) and when a common set of security policies must be applied to inbound and outbound traffic centrally through the hub. Inter-VPC communication and hybrid connectivity pass through the hub VPC, where communication can be controlled and restricted. Spoke-to-hub connectivity options: VPC Network Peering; VPN; NVA (with multiple network interfaces, or with Network Connectivity Center). A key factor for selecting VPN over VPC peering is when traffic transitivity (spoke traffic reaching other spokes through the hub) is required.
- Microservices zero trust distributed architecture: hybrid and multicloud can require multiple clusters (for example to separate production from development and testing), so perimeter controls matter; also consider zero trust distributed architectures with microservice-level security policy enforcement, authentication and workload identity. Trust is identity-based and enforced for each service. A distributed proxy architecture such as a service mesh lets services validate callers and implement fine-grained access control per request. Cloud Service Mesh can span Google Cloud and on-premises with a common mesh using authorization policies to secure service-to-service communication. You might also incorporate Apigee Adapter for Envoy (a lightweight Apigee API gateway deployment within a Kubernetes cluster; open source edge and service proxy designed for cloud-first applications).

### Mirrored pattern best practices

- CI/CD systems required for deploying or reconfiguring production must be highly available: all components designed to provide the expected availability.
- Automation is essential to standardize builds, tests and deployments and eliminate configuration errors in repeated processes such as code updates.
- Centralized NVAs might require multiple segments with varying levels of security access controls.
- Consider NVA high availability to avoid a single point of failure that could block all communication; follow the vendor's HA and redundancy guidance.
- By not exporting on-premises IP routes over VPC peering or VPN to the development and testing VPC, you can restrict reachability from development and testing to on-premises (see VPC Network Peering custom route exchange).
- For private-IP workloads that need Google APIs access, expose Google APIs with a Private Service Connect endpoint within a VPC network (see gated ingress).
- Review the general best practices.

## Notes

- In supported cloud regions, and when technically feasible, NVAs can be deployed without multiple VPC networks or appliance interfaces, using load balancing and policy-based routing (see the referenced blog "Deploy network virtual appliances (NVAs) without multiple VPCs").
- Cloud NGFW, Cloud NAT, Secure Web Proxy, VPC peering, Private Service Connect belong to `gcp-networking`; Cloud Service Mesh and Apigee are outside this skill's product coverage (Apigee: `gcp-apigee`; Apigee Adapter for Envoy: `gcp-apigee-ops`).
- Source inconsistency: the source says Google APIs can be exposed with a Private Service Connect endpoint "within a VPC network"; the Private Service Connect documentation (https://docs.cloud.google.com/vpc/docs/about-accessing-google-apis-endpoints, retrieved 2026-11-30) states that a Private Service Connect endpoint for Google APIs is not accessible through VPC Network Peering. Create the endpoint in each VPC network whose workloads need it; do not expect peered VPC networks to reach it. Private Service Connect is covered by gcp-networking.
- Source: https://docs.cloud.google.com/architecture/hybrid-multicloud-secure-networking-patterns/mirrored-pattern (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [meshed-pattern.md](./meshed-pattern.md)
- [gated-patterns.md](./gated-patterns.md)
- [general-best-practices.md](./general-best-practices.md)
