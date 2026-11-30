---
source: https://docs.cloud.google.com/architecture/landing-zones/implement-network-design
---

# Landing Zone Network Design: Common Steps and Option 1 (Shared VPC Network for Each Environment)

Steps to implement the chosen landing zone network design after reading "Decide the network design for your Google Cloud landing zone". For network engineers, architects, and technical practitioners creating the network design of an organization's landing zone. This page covers the four design options in brief, the steps common to every option (organization policy constraints, firewall rule design, hierarchical firewall policies, Cloud NAT, hybrid connectivity, observability), and option 1. Options 2 to 4 are in [implement-network-design-options-2-4.md](./implement-network-design-options-2-4.md).

## Signature / Usage

### Network design options

- Option 1: Shared VPC network for each environment.
- Option 2: Hub-and-spoke topology with centralized appliances.
- Option 3: Hub-and-spoke topology without appliances.
- Option 4: Expose services in a consumer-producer model with Private Service Connect.
- Each option's steps create a single instance of a VPC. When you need multiple instances (for example development and production environments), repeat the steps for each VPC.

### Limit external access by using an organization policy (all options)

- "We recommend that you limit direct access to the internet to only the resources that need it." Resources without external addresses can still access many Google APIs and services through Private Google Access, enabled at the subnet level.
- By default users can create resources in all projects given the right IAM permissions. For improved security, "restrict the default permissions for resource types that can cause unintended internet access" and then authorize specific projects only to create these resources. Set these constraints following "Creating and managing organization policies".

#### Restrict Protocol Forwarding Based on type of IP Address
- Protocol forwarding establishes a forwarding rule resource with an external IP address and lets you direct the traffic to a VM. The constraint prevents creation of forwarding rules with external IP addresses for the entire organization. For projects authorized to use external forwarding rules, modify the constraint at the folder or project level.
- Values: Applies to: Customize; Policy enforcement: Replace; Policy values: Custom; Policy type: Deny; Custom value: `IS:EXTERNAL`.

#### Define allowed external IPs for VM instances
- By default individual VM instances can acquire external IP addresses (outbound and inbound internet connectivity). Enforcing the constraint prevents use of external IP addresses with VM instances. For workloads that require them, modify the constraint at a folder or project level to specify the individual VM instances, or override the constraint for the relevant projects.
- Values: Applies to: Customize; Policy enforcement: Replace; Policy values: Deny All.

#### Disable VPC External IPv6 usage
- When set to `True`, prevents configuring VPC subnets with external IPv6 addresses for VM instances. Values: Applies to: Customize; Enforcement: On.

#### Disable default network creation
- A default VPC is automatically created with each new project, useful for quick experiments but not for integration with a larger enterprise network. Configure the **Skip default network creation** constraint to disable it; you can manually create the default network in a project if needed. Values: Applies to: Customize; Enforcement: On.

### Design firewall rules (all options)

- Hierarchical firewall policies are implemented at the organization and folder levels; network firewall policies at the VPC network level. Guidelines regardless of where the policies are applied:
  - Implement least-privilege (microsegmentation) principles: "Block all traffic by default and only allow the specific traffic you need", limited to the protocols and ports each workload needs.
  - Enable firewall rules logging for visibility and to use Firewall Insights.
  - Define a numbering methodology for rule priorities: reserve a range of low numbers in each policy for incident-response rules, and prioritize more specific rules higher than general ones so they aren't shadowed (example ranges in the table below).

#### Configure hierarchical firewall policies
Define hierarchical firewall policies to implement these network access controls:
- **Identity-Aware Proxy (IAP) for TCP forwarding**: allowed through a security policy permitting ingress from IP range 35.235.240.0/20 for TCP ports 22 and 3389.
- **Health checks for Cloud Load Balancing**: the well-known ranges are allowed. For most Cloud Load Balancing instances (Internal TCP/UDP, Internal HTTP(S), External TCP Proxy, External SSL Proxy, HTTP(S)), allow ingress from 35.191.0.0/16 and 130.211.0.0/22 for ports 80 and 443. For Network Load Balancing, enable legacy health checks by allowing ingress from 35.191.0.0/16, 209.85.152.0/22, and 209.85.204.0/22 for ports 80 and 443.

### Create option 1: Shared VPC network for each environment

Follow this if you chose the Shared VPC network for each environment design.

#### Configure your Shared VPC environment
Decide how to share subnets with service projects before implementing: you attach a service project to a host project and assign IAM permissions on the host project or on individual subnets to determine which subnets the service project can use (a different subnet per service project, or shared subnets).
1. Create a new project for the Shared VPC; it becomes the host project and contains the networks and networking resources shared with service projects.
2. Enable the Compute Engine API for the host project.
3. Configure Shared VPC for the project.
4. Create the custom-mode VPC network in the host project.
5. Create subnets in the regions where you plan to deploy workloads; enable Private Google Access on each subnet so VM instances without external IP addresses can reach Google services.

#### Configure Cloud NAT (all options except where noted)
For workloads in specific regions that need outbound internet access (for example to download packages or updates):
1. Create a Cloud NAT gateway in the regions where workloads require outbound internet access; you can restrict outbound connectivity to specific subnets.
2. At a minimum, enable Cloud NAT logging for the gateway to log `ERRORS_ONLY`; to include logs for translations performed by Cloud NAT, configure each gateway to log `ALL`.

#### Configure hybrid connectivity (options 1 to 4)
Dedicated Interconnect, Partner Interconnect, or Cloud VPN can provide hybrid connectivity:
1. If using Dedicated Interconnect (skip for Partner Interconnect or Cloud VPN): create a separate project for the physical interconnect ports; enable the Compute Engine API for it; create Dedicated Interconnect connections.
2. For each region where you terminate hybrid connectivity in the VPC network: create two Dedicated or Partner VLAN attachments, one for each edge availability zone (selecting Cloud Routers and creating BGP sessions); configure the peer network (on-premises or other cloud) routers.

#### Configure workload projects (option 1)
Create a separate service project for each workload:
1. Create a new project to function as a service project for the Shared VPC.
2. Enable the Compute Engine API for the service project.
3. Attach the project to the host project.
4. Configure access to all subnets in the host project or some subnets in the host project.

#### Configure observability (all options)
Network Intelligence Center helps monitor, troubleshoot, and visualize the network and ensure the design functions with the desired intent.
- You must enable the Network Management API before you can run Connectivity Tests (required for the API, the Google Cloud CLI, or the console).
- You must enable the Firewall Insights API before performing any tasks with Firewall Insights.

#### Next steps
Repeat the steps for an additional landing zone environment (such as staging or production), or continue to "Decide the security for your Google Cloud landing zone".

## Options / Props

### Example firewall rule priority ranges

| Firewall rule priority range | Purpose |
|---|---|
| 0-999 | Reserved for incident response |
| 1000-1999 | Always blocked traffic |
| 2000-1999999999 | Workload-specific rules |
| 2000000000-2100000000 | Catch-all rules |
| 2100000001-2147483643 | Reserved |

### Organization policy constraints and values

| Constraint | Applies to | Enforcement / policy | Values |
|---|---|---|---|
| Restrict Protocol Forwarding Based on type of IP Address | Customize | Replace | Policy values: Custom; Policy type: Deny; Custom value: `IS:EXTERNAL` |
| Define allowed external IPs for VM instances | Customize | Replace | Policy values: Deny All |
| Disable VPC External IPv6 usage | Customize | Enforcement: On | `True` |
| Skip default network creation | Customize | Enforcement: On | Not stated in the source |

### Hierarchical firewall policy rules

| Control | Source range | Ports |
|---|---|---|
| IAP for TCP forwarding (ingress) | 35.235.240.0/20 | TCP 22 and 3389 |
| Health checks, most Cloud Load Balancing (ingress) | 35.191.0.0/16, 130.211.0.0/22 | 80 and 443 |
| Health checks, Network Load Balancing legacy (ingress) | 35.191.0.0/16, 209.85.152.0/22, 209.85.204.0/22 | 80 and 443 |

## Notes

- Source inconsistency: the hybrid connectivity steps say "You can use Dedicated Interconnect, Partner Interconnect, or Cloud VPN", but step 2 only says to "Create two Dedicated or Partner VLAN attachments". VLAN attachments are Cloud Interconnect resources; step 2 has no Cloud VPN path. With Cloud VPN, skip step 2 and instead follow the Cloud VPN documentation (https://docs.cloud.google.com/network-connectivity/docs/vpn/how-to/creating-ha-vpn, retrieved 2026-11-30), which says to "create an HA VPN gateway, a peer VPN gateway resource, a pair of tunnels, and BGP sessions", and states that "To receive a 99.99% SLA, you must configure VPN tunnels on both HA VPN gateway interfaces." Cloud VPN and Cloud Interconnect are covered by gcp-networking.
- Steps that appear in several options (organization policy constraints, firewall rules design, Cloud NAT, hybrid connectivity, observability) are the same text in the source for options 1 to 4; they are recorded once here. In option 3 the Cloud NAT section comes after the workload projects section rather than before hybrid connectivity.
- The hierarchical firewall policy rules allow ingress on TCP 22 and 3389 only from the IAP range 35.235.240.0/20, and ingress on ports 80 and 443 only from the listed Cloud Load Balancing health check ranges. The organization policy constraints in the table restrict external IPs, external forwarding rules, external IPv6 subnets and default network creation.
- The Organization policy constraints and values and Hierarchical firewall policy rules tables summarize the source's prose and bullets; the source has no such tables. The firewall priority range table is the source's table.
- Allowing external IPs or external forwarding rules for specific projects opens direct internet exposure for those resources only; the source says to modify the constraints at folder or project level or override for the relevant projects.
- Shared VPC, Cloud NAT, Cloud Router / Interconnect, Cloud NGFW, and organization policy product setup belongs to the `gcp-networking` and `gcp-foundation` skills. Option 4 uses Private Service Connect; the first-party how-to is in `gcp-networking`.
- Source: https://docs.cloud.google.com/architecture/landing-zones/implement-network-design (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [implement-network-design-options-2-4.md](./implement-network-design-options-2-4.md)
- [deploy-hub-spoke-vpc-network-topology.md](./deploy-hub-spoke-vpc-network-topology.md)
- [best-practices-vpc-design-foundations.md](./best-practices-vpc-design-foundations.md)
