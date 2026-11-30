---
source: https://docs.cloud.google.com/architecture/landing-zones/implement-network-design
---

# Landing Zone Network Design: Options 2, 3, and 4

Option-specific steps for hub-and-spoke with centralized appliances (option 2), hub-and-spoke without appliances (option 3), and exposing services in a consumer-producer model with Private Service Connect (option 4). Each option also includes the common steps recorded in [implement-network-design-shared-steps-option-1.md](./implement-network-design-shared-steps-option-1.md): limiting external access with organization policy constraints, designing firewall rules, configuring hierarchical firewall policies, Cloud NAT, hybrid connectivity, and observability.

## Signature / Usage

### Create option 2: Hub-and-spoke topology with centralized appliances

Each option creates a single instance of a VPC; repeat for each environment. Follow the common organization-policy and firewall steps first.

#### Configure your VPC environment
The transit and hub VPC networks provide the networking resources for connectivity between workload spoke VPC networks and on-premises or multi-cloud networks.
1. Create a new project for the transit and hub VPC networks. Both are part of the same project to support connectivity through the virtual network appliances.
2. Enable the Compute Engine API for the project.
3. Create the transit custom mode VPC network.
4. In the transit VPC, create a subnet in the regions where you plan to deploy the virtual network appliances.
5. Create the hub custom mode VPC network.
6. In the hub VPC, create a subnet in the regions where you plan to deploy the virtual network appliances.
7. Configure global or regional network firewall policies to allow ingress and egress traffic for the network virtual appliances.
8. Create a managed instance group for the virtual network appliances.
9. Configure the internal TCP/UDP load balancing resources for the transit VPC, used to route traffic from the transit VPC to the hub VPC through the appliances.
10. Configure the internal TCP/UDP load balancing resources for the hub VPC, used to route traffic from the hub VPC to the transit VPC through the appliances.
11. Configure Private Service Connect for Google APIs for the hub VPC.
12. Modify VPC routes to send all traffic through the network virtual appliances: delete the `0.0.0.0/0` route with next-hop `default-internet-gateway` from the hub VPC, then configure a new route with destination `0.0.0.0/0` and a next hop of the forwarding rule for the load balancer in the hub VPC.

#### Configure Cloud NAT
As in the common steps (create a Cloud NAT gateway in the regions that need outbound internet access; log at least `ERRORS_ONLY`, or `ALL` to include translations).

#### Configure hybrid connectivity
As in the common steps, plus one additional step per region: configure custom advertised routes in the Cloud Routers for the subnet ranges in the hub and workload VPCs.

#### Configure workload projects
Create a separate spoke VPC for each workload:
1. Create a new project to host your workload.
2. Enable the Compute Engine API.
3. Configure VPC Network Peering between the workload spoke VPC and the hub VPC: enable custom route export on the hub VPC; enable custom route import on the workload spoke VPC.
4. Create subnets in the regions where you plan to deploy workloads; enable Private Google Access on each subnet so VM instances with only internal IP addresses can reach Google services.
5. Configure Private Service Connect for Google APIs.
6. To route all traffic through the virtual network appliances in the hub VPC, delete the `0.0.0.0/0` route with next-hop `default-internet-gateway` from the workload spoke VPC.
7. Configure global or regional network firewall policies to allow ingress and egress traffic for your workload.

#### Configure observability
As in the common steps (enable the Network Management API for Connectivity Tests and the Firewall Insights API).

### Create option 3: Hub-and-spoke topology without appliances

#### Configure the hub VPC environment
The hub VPC provides networking resources for connectivity between workload spoke VPC networks and on-premises or multi-cloud networks.
1. Create a new project for the hub VPC network.
2. Enable the Compute Engine API.
3. Create the hub custom mode VPC network.
4. Configure Private Service Connect for Google APIs for the hub VPC.

#### Configure hybrid connectivity
As in option 2 (including configuring custom advertised routes in the Cloud Routers for the subnet ranges in the hub and workload VPCs).

#### Configure workload projects
Create a separate spoke VPC for each workload:
1. Create a new project to host your workload.
2. Enable the Compute Engine API.
3. Configure VPC Network Peering between the workload spoke VPC and the hub VPC: enable custom route export on the hub VPC; enable custom route import on the workload spoke VPC.
4. Create subnets in the regions where you plan to deploy workloads, with Private Google Access enabled for VM instances with only internal IP addresses.
5. Configure Private Service Connect for Google APIs.

#### Configure Cloud NAT and observability
As in the common steps.

### Create option 4: Expose services in a consumer-producer model with Private Service Connect

#### Configure the VPC environment
The transit VPC provides networking resources for connectivity between workload spoke VPC networks and on-premises or multi-cloud networks.
1. Create a new project for the transit VPC network.
2. Enable the Compute Engine API.
3. Create the transit custom mode VPC network.
4. Create a Private Service Connect subnet in each region where you plan to publish services running in your hub VPC or on-premises environment. Consider Private Service Connect subnet sizing when planning IP addressing.
5. For each on-premises service you want to expose to workloads in Google Cloud, create an internal HTTP(S) or TCP proxy load balancer and expose the services using Private Service Connect.
6. Configure Private Service Connect for Google APIs for the transit VPC.

#### Configure hybrid connectivity
As in the common steps (no custom advertised routes step is listed for this option).

#### Configure workload projects
Create a separate VPC for each workload:
1. Create a new project to host your workload.
2. Enable the Compute Engine API.
3. Create a custom-mode VPC network.
4. Create subnets in the regions where you plan to deploy workloads, with Private Google Access enabled for VM instances with only internal IP addresses.
5. Configure Private Service Connect for Google APIs.
6. For each workload you're consuming from a different VPC or your on-premises environment, create a Private Service Connect consumer endpoint.
7. For each workload you're producing for a different VPC or your on-premises environment, create an internal load balancer and service attachment for the service; consider Private Service Connect subnet sizing in the IP addressing plan.
8. If the service should be reachable from your on-premises environment, create a Private Service Connect consumer endpoint in the transit VPC.

#### Configure Cloud NAT and observability
As in the common steps.

#### Next steps
Repeat for additional environments, or continue to "Decide the security for your Google Cloud landing zone". The source also points to "Best practices for VPC network design" and Private Service Connect.

## Options / Props

### Option comparison (steps as written in the source)

| Aspect | Option 2: hub-and-spoke with appliances | Option 3: hub-and-spoke without appliances | Option 4: Private Service Connect consumer-producer |
|---|---|---|---|
| Central VPC(s) | Transit VPC and hub VPC in the same project | Hub VPC | Transit VPC |
| Appliances | Managed instance group of virtual network appliances with internal TCP/UDP load balancers in transit and hub VPCs | None | None |
| Spoke connection | VPC Network Peering to hub, custom route export on hub / import on spoke | VPC Network Peering to hub, custom route export on hub / import on spoke | Each workload has its own VPC; Private Service Connect consumer endpoints and service attachments |
| Default route | Delete `0.0.0.0/0` `default-internet-gateway` route in hub and spoke; new `0.0.0.0/0` route to the hub load balancer forwarding rule | Not changed in the steps | Not changed in the steps |
| Hybrid extra step | Custom advertised routes in Cloud Routers for hub and workload subnet ranges | Same | None listed |
| Private Service Connect | For Google APIs in hub and spokes | For Google APIs in hub and spokes | For Google APIs, consumer endpoints, producer service attachments, PSC subnet in each publishing region |

## Notes

- The Option comparison table summarizes the source's steps; the source has no such table.
- Routing all traffic through the appliances in option 2 requires deleting the default internet gateway route (`0.0.0.0/0`) in both the hub and the workload spoke VPCs, as the source states; with the route removed, internet egress depends on the appliances and Cloud NAT.
- VPC Network Peering, Private Service Connect, Cloud NAT, internal load balancing, and Cloud Router product setup belongs to `gcp-networking` and `gcp-load-balancing`.
- Source: https://docs.cloud.google.com/architecture/landing-zones/implement-network-design (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [implement-network-design-shared-steps-option-1.md](./implement-network-design-shared-steps-option-1.md)
- [deploy-hub-spoke-vpc-network-topology.md](./deploy-hub-spoke-vpc-network-topology.md)
- [best-practices-vpc-design-connectivity.md](./best-practices-vpc-design-connectivity.md)
