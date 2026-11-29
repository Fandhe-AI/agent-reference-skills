---
source: https://docs.cloud.google.com/architecture/ccn-distributed-apps-design/ccn-nva-ra
---

# Cross-Cloud Network with NVAs reference architecture: deployment

Deployment sequence for the NVA-based Cross-Cloud Network reference architecture: VPC networks and subnets, resource tags, firewall policies, external / services-access / workload connections, NVA installation, service routing, internet access and testing.

## Signature / Usage

### Overview

- The architecture creates three sets of connections to a central routing VPC network plus a connection among workload VPC networks. Once fully configured, all networks in the deployment can communicate with all other networks.
- Assumes connections between the external network and routing VPC in one region; workload subnets can be in any region (if workloads are in one region only, create subnets only there).
- Tasks: (1) identify regions; (2) create VPC networks and subnets; (3) create resource tags to govern firewall rules; (4) create and associate network firewall policies; (5) connect external networks to the routing VPC; (6) connect routing VPC to services-access VPCs; (7) connect routing VPC to workload VPCs; (8) connect workload VPCs; (9) install NVAs; (10) create service routing; (11) set up internet access; (12) test connectivity.

### 1. Identify regions to place connectivity and workloads

Place connectivity, VPC subnets and workloads in close proximity to on-premises networks or other cloud clients (see Google Cloud Region Picker and Best practices for Compute Engine regions selection).

### 2. Create your VPC networks and subnets

1. Create or identify the projects: a routing project for external-facing connectivity, and another project hosting services-access and workload VPC networks. If using Shared VPC networks, provision projects as Shared VPC host projects.
2. Plan IP address allocations; you can preallocate and reserve ranges by creating internal ranges. "Allocating address blocks that can be aggregated makes later configuration and operations more straightforward."
3. Create a routing VPC network and subnet in the routing project; enable global routing if you think you'll have more than one region.
4. Create an internet access VPC network and subnet in the routing project.
5. Create a services-access VPC network and subnet in the host project (global routing if more than one region).
6. Create workload VPC networks and subnets in the host projects (global routing if more than one region).

### 3. Create resource tags to govern Cloud Next Generation Firewall rules

Names are examples only.

- Routing VPC network: key `routing-vpc-tags`, value `routing-vpc-multinic`, purpose `GCE_FIREWALL`, purpose-data the routing VPC network name.
- Each workload VPC network: key `WORKLOAD_NAME-tags`, values `WORKLOAD_NAME-clients` and `WORKLOAD_NAME-www`, purpose `GCE_FIREWALL`, purpose-data the workload VPC network name.
- Internet access network: key `internet-tag`, value `internet-vpc`, purpose `GCE_FIREWALL`, purpose-data the internet access network name.

### 4. Create and associate network firewall policies

1. Create a global network firewall policy in the routing project.
2. Create rules: allow ingress from health-check IP ranges for the ports in use (such as `tcp:80,443`); allow Identity-Aware Proxy traffic; allow ingress from internal ranges such as services-access, workload and external networks.
3. Associate the policy with the routing VPC network.
4. Based on workloads in workload and services-access VPCs, create firewall policies and rules in the workload hosting project.

### 5. Create connections between external networks and your routing VPC network (single region)

1. Set up connectivity between external networks and the routing network (see External and hybrid connectivity; "Choosing a Network Connectivity product").
2. Configure BGP:
   - On the router at the external location: announce all subnets for that location using the same BGP MED on both interfaces, such as 100. If both interfaces announce the same MED, Google Cloud can use ECMP to load balance across both connections.
   - On the external-facing Cloud Router in the routing VPC of the connected region: using custom route advertisements, announce all subnet ranges from all regions over both external-facing Cloud Router interfaces, aggregating them if possible, with the same MED on both interfaces, such as 100.

### 6. Create connections between your routing VPC network and services-access VPC networks

The services-access VPC uses HA VPN to connect to the routing VPC; the VPN allows transitive routing between the services-access VPC and both external and workload networks.

1. Estimate how much traffic must travel between routing and services-access VPCs and scale the number of tunnels accordingly.
2. Configure HA VPN between the routing VPC and the services-access VPC (Create HA VPN gateways to connect VPC networks). Create a dedicated HA VPN Cloud Router in the routing network; leave the external-facing router for external connections.
   - Routing VPC Cloud Router: use custom route advertisements to announce external-network and workload VPC subnets to the services-access VPC.
   - Services-access VPC Cloud Router: use custom route advertisements to announce services-access subnets to the routing VPC; if a managed services VPC connects through private services access, use custom routes to announce those subnets as well.
3. If a managed services VPC connects to the services-access VPC by private services access, after the VPC Network Peering connection is established update the services-access VPC side to export custom routes.

### 7. Create connections between your routing VPC network and workload VPC networks

Create VPC Network Peering connections between the routing VPC and each workload VPC:

- Enable **Export custom routes** on the routing VPC side of each connection.
- Enable **Import custom routes** on the workload VPC side.
- By default only workload VPC subnet routes are exported to the routing VPC; you don't need to export custom routes from workload VPCs.

### 8. Connect your workload VPC networks

- Connect workload VPC networks using NCC VPC spokes; make all spokes part of the same NCC spoke peer group, and use a core peer group to allow full mesh communication.
- Use Cloud NGFW to govern traffic within and between workload VPC networks.
- The NCC connection announces specific routes among the workload VPC networks; traffic follows those routes.

### 9. Install NVAs

Assumes you have a VM image for the NVAs. Create a load-balanced group of NVAs (see Set up internal passthrough Network Load Balancer for third-party appliances).

- Create an instance template based on your NVA image with: network tag `nva-REGION` (replace `REGION` with the region name); Resource Manager tag `routing-vpc-tags=routing-vpc-multinic`; a network interface for the routing VPC network with no external IP address; a network interface for the internet access VPC network with no external IP address; `can IP forward` set for the VM and operating system; `ip route` routes and `iptables` rules to send traffic between the routing and internet access networks.
- Create a regional managed instance group (MIG) with enough VMs to handle the expected traffic.

### 10. Create service routing

Send traffic through the NVAs or bypass them as appropriate:

1. In the routing VPC network, create a policy-based route: source `0.0.0.0/0`, destination `0.0.0.0/0`, next hop the IP address of the internal passthrough Network Load Balancer forwarding rule, no network tags (so it applies to all traffic from a VLAN attachment, VPN tunnel or another VM in the network).
2. In the routing network, create a skip policy-based route: source `0.0.0.0/0`, destination `0.0.0.0/0`, next hop set to skip other policy-based routes and use default routing, network tag `nva-REGION`. It applies only to traffic leaving the NVA VMs and makes it skip the first route and follow the VPC routing table.
3. In each workload network, create policy-based routes for each subnet: source the workload subnet range, destination `0.0.0.0/0`, next hop the IP of the internal passthrough Network Load Balancer forwarding rule in the routing network.
4. In each workload network, create a skip policy-based route for intra-subnet traffic: source and destination both the workload subnet range, next hop skip and use default routing.
5. In each workload network, create a skip policy-based route for inter-subnet traffic (one per other workload subnet unless aggregated): source the workload subnet range, destination the range of the other workload subnets, next hop skip.

These instructions assume all traffic other than within a VPC subnet and between workload VPC subnets goes through the NVAs. To let traffic between workload VPCs and the services-access VPC skip the NVAs, install additional policy-based skip routes and configure additional Cloud NGFW rules.

### 11. Set up internet access in the internet access network

Set up Cloud NAT in the internet access network for outbound access.

### 12. Test connectivity to workloads

Test access to workloads already deployed in your VPC networks; if you connected networks before deploying workloads, deploy them now and test.

## Options / Props

### Resource tags

| Network | Key | Value(s) | Purpose |
|---|---|---|---|
| Routing VPC | `routing-vpc-tags` | `routing-vpc-multinic` | `GCE_FIREWALL` |
| Each workload VPC | `WORKLOAD_NAME-tags` | `WORKLOAD_NAME-clients`, `WORKLOAD_NAME-www` | `GCE_FIREWALL` |
| Internet access | `internet-tag` | `internet-vpc` | `GCE_FIREWALL` |

### Service-routing policy-based routes

| Where | Route | Source | Destination | Next hop | Tags |
|---|---|---|---|---|---|
| Routing VPC | Steer to NVAs | `0.0.0.0/0` | `0.0.0.0/0` | NVA internal passthrough Network Load Balancer forwarding rule IP | none |
| Routing VPC | Skip for NVA egress | `0.0.0.0/0` | `0.0.0.0/0` | Skip other policy-based routes (default routing) | `nva-REGION` |
| Each workload VPC, per subnet | Steer to NVAs | workload subnet range | `0.0.0.0/0` | NVA load balancer forwarding rule IP in routing network | — |
| Each workload VPC | Skip intra-subnet | workload subnet range | workload subnet range | Skip | — |
| Each workload VPC | Skip inter-subnet | workload subnet range | other workload subnet ranges | Skip | — |

## Notes

- The tables in Options / Props summarize the source's parameter lists; the source has no such tables.
- Source: https://docs.cloud.google.com/architecture/ccn-distributed-apps-design/ccn-nva-ra (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- The source gives these steps as parameter lists and contains no gcloud or Terraform code. Product setup belongs to `gcp-networking`, `gcp-load-balancing` and `gcp-compute`.

## Related

- [ccn-nva-ra-architecture.md](./ccn-nva-ra-architecture.md)
- [security.md](./security.md)
