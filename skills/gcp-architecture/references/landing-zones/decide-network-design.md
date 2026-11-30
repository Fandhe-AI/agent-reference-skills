---
source: https://docs.cloud.google.com/architecture/landing-zones/decide-network-design
---

# Decide the network design for your Google Cloud landing zone

Describes four common network designs for a landing zone and how to choose between them based on your preference for centralized or decentralized control. For network engineers, architects and technical practitioners. "We recommend option 1 for most use cases"; the others are alternatives for specific edge-case requirements.

## Signature / Usage

### Choose your network design

The choice depends primarily on:

- **Centralized or decentralized control**: centralize control over IP addressing, routing and firewalling between workloads, or give teams autonomy to build network elements in their own environments.
- **On-premises or hybrid cloud connectivity options**: all designs provide on-premises access through Cloud VPN or Cloud Interconnect, but some require multiple connections in parallel while others use the same connection for all workloads.
- **Security requirements**: your organization might require traffic between workloads to pass through centralized network appliances such as next generation firewalls (NGFW), which influences the VPC design.
- **Scalability**: depends on the number of workloads and the VMs, internal load balancers and other resources they consume.

### Decision points for network design

1. Do you require Layer 7 inspection using network appliances between workloads in Google Cloud?
   - Yes: Hub-and-spoke topology with centralized appliances (option 2).
   - No: next question.
2. Do many of your workloads require on-premises connectivity?
   - Yes: go to question 4.
   - No: next question.
3. Can your workloads communicate using private endpoints in a service producer and consumer model?
   - Yes: Expose services in a consumer-producer model with Private Service Connect (option 4).
   - No: next question.
4. Do you want to administer firewalling and routing centrally?
   - Yes: Shared VPC network for each environment (option 1).
   - No: Hub-and-spoke topology without appliances (option 3).
- Multiple designs might suit your organization; choose the one that fits best.

### Network design options

- "We recommend option 1 for most use cases"; the other designs are alternatives that apply to specific organizational edge-case requirements.
- The best fit might combine elements, for example Shared VPC networks in hub-and-spoke topologies for collaboration, central control and fewer VPC spokes; or mostly Shared VPC with a few workloads isolated in separate VPC networks that expose services only through defined Private Service Connect endpoints.
- Where the designs refer to on-premises connections, the same concepts apply to connections to other cloud service providers using Cross-Cloud Interconnect.

### Option 1: Shared VPC network for each environment

- "We recommend this network design for most use cases." Separate Shared VPC networks per deployment environment (development, testing, production): central management of network resources in a common network, with network isolation between environments.
- Use when: you want central control over firewalling and routing rules; you need a simple, scalable infrastructure; you need centralized IP address space management.
- Avoid when: developer teams need full autonomy (own firewall rules, routing, peering to other team networks); you need Layer 7 inspection using NGFW appliances.
- Example: on-premises network in two locations connects through redundant Cloud Interconnect instances to two Shared VPC networks (production, development) with different VLAN attachments; each Shared VPC has service projects hosting workloads; firewall rules are centrally administered in the host project; development has the same VPC structure as production.
- By design, traffic from one environment cannot reach another. If workloads must communicate, allow transfer through controlled channels on-premises, or share data via Cloud Storage or Pub/Sub. "We recommend that you avoid directly connecting separated environments through VPC Network Peering": it increases the risk of accidentally mixing data between environments, and between large environments risks hitting VPC quotas around peering and peering groups.

### Option 2: Hub-and-spoke topology with centralized appliances

- A hub VPC network contains appliance VMs such as NGFWs connected to the spoke VPC networks that contain workloads. Traffic between workloads, on-premises networks or the internet is routed through the appliance VMs for inspection and filtering.
- Use when: you require Layer 7 inspection between workloads or applications; a corporate mandate specifies the security appliance vendor for all traffic.
- Avoid when: most workloads don't need Layer 7 inspection; you want workloads on Google Cloud to not communicate at all with each other; you only need Layer 7 inspection for traffic going to on-premises networks.
- Example: spokes are connected to the hub with VPC Network Peering; the hub has multiple appliance instances in a managed instance group behind an internal passthrough Network Load Balancer; spokes communicate through the appliances using static routes with the internal load balancer as next hop; Cloud Interconnect connects the transit VPC networks to on-premises using separate VLAN attachments; transit VPC networks attach to a separate network interface on the appliances; development mirrors production. No SNAT is used, because Google Cloud uses *symmetric hashing*.
- Spoke-to-spoke traffic cannot reach another spoke by design; if needed set up direct peering between spokes with VPC Network Peering, or share data via Cloud Storage or Pub/Sub.
- To keep latency low, the appliance must be in the same region as the workloads; with multiple regions, use one set of appliances and one hub VPC per environment per region, or use network tags with routes so instances use the closest appliance.
- Firewall rules can restrict connectivity within spoke VPC networks (often administered by workload teams). For central policies use hierarchical firewall policies. If a central network team needs full control over firewall rules, consider deploying them centrally in all VPC networks with a GitOps approach and restrict IAM permissions to only administrators who can change them. Spokes can also be Shared VPC networks if multiple teams deploy in them.
- "We recommend that you use VPC Network Peering to connect the hub VPC network and spoke VPC networks because it adds minimum complexity." The maximum number of spokes is limited by the VPC Network Peering connection limit per VPC network and peering group limits (such as maximum forwarding rules for internal TCP/UDP load balancing per peering group). If you expect to reach them, connect spokes through Cloud VPN, which adds cost and complexity and has a bandwidth limit per tunnel.

### Option 3: Hub-and-spoke topology without appliances

- A hub VPC network connects to on-premises networks and spoke VPC networks contain workloads. Because VPC Network Peering is non-transitive, spokes cannot communicate with each other directly.
- Use when: workloads or environments should not communicate using internal IP addresses but should share on-premises connectivity; you want to give teams autonomy to manage their own firewall and routing rules.
- Avoid when: you require Layer 7 inspection between workloads; you want to centrally manage routing and firewall rules; you require communications from on-premises services to managed services connected to the spokes through another VPC Network Peering (non-transitive).
- Example: hub and spokes connected by VPC Network Peering; on-premises connectivity passes through Cloud Interconnect connections in the hub VPC network using separate VLAN attachments; development mirrors production.
- Often used where teams act autonomously with no central control over firewall and routing rules. Scale is limited by the VPC Network Peering connection limit per VPC network and peering group limits (such as forwarding rules for the internal passthrough Network Load Balancer per peering group), so "this design is not typically used in large organizations that have many separate workloads on Google Cloud."
- Variation: Cloud VPN instead of VPC Network Peering increases the number of spokes but adds a bandwidth limit per tunnel and increases complexity and cost; with custom advertised routes, Cloud VPN also allows transitivity between spokes without directly connecting all of them.

### Option 4: Expose services in a consumer-producer model with Private Service Connect

- Each team or workload gets its own VPC network (can also be Shared VPC), independently managed, and uses Private Service Connect to expose all services that need to be accessed from outside the VPC network.
- Use when: workloads communicate with each other and the on-premises environment only through defined endpoints; teams should be independent and manage their own IP address space, firewalls and routing rules.
- Avoid when: communication uses many different ports or channels, or they change frequently; workloads communicate with protocols other than TCP or UDP; you require Layer 7 inspection between workloads.
- Example: workloads in separate projects and VPC networks; a client VM connects to a workload in another VPC network through a Private Service Connect endpoint attached to a service attachment in the service's VPC network (the service attachment can be in a different region if the endpoint is configured for global access); the service attachment connects to the workload through Cloud Load Balancing. To reach on-premises workloads: the endpoint connects to a service attachment in a transit VPC network, which connects to the on-premises network using Cloud Interconnect; an internal Application Load Balancer attached to the service attachment uses a hybrid network endpoint group to balance traffic to on-premises endpoints. On-premises clients can also reach endpoints in the transit VPC network that connect to service attachments in the workload VPC networks.

### Best practices for network deployment

- Use custom mode VPC networks and delete the default network for better control over IP addresses.
- Limit external access: use Cloud NAT for resources that need internet access and reduce public IP addresses to resources accessible through Cloud Load Balancing.
- If you use Cloud Interconnect, follow the recommended topologies for non-critical or production-level applications; "Use redundant connections to meet the SLA for the service." Alternatively connect through Cloud VPN.
- Enforce the policies in "limit external access by using an organization policy" (implement-network-design) to restrict direct access to the internet from your VPC.
- Use hierarchical firewall policies to inherit firewall policies consistently across the organization or folders.
- Follow DNS best practices for hybrid DNS between on-premises and Google Cloud.
- See "Best practices and reference architectures for VPC design".

## Options / Props

| Option | Use when | Avoid when |
|---|---|---|
| 1. Shared VPC network for each environment (recommended for most use cases) | Central firewall/routing control; simple scalable infrastructure; centralized IP address space management | Teams need full autonomy; Layer 7 inspection with NGFW appliances needed |
| 2. Hub-and-spoke with centralized appliances | Layer 7 inspection between workloads; corporate mandate for a security appliance vendor | Most workloads don't need Layer 7 inspection; no inter-workload communication wanted; Layer 7 inspection only for on-premises traffic |
| 3. Hub-and-spoke without appliances | No internal-IP communication between workloads but shared on-premises connectivity; team autonomy | Layer 7 inspection needed; central firewall/routing management wanted; on-premises must reach managed services peered to spokes (non-transitive) |
| 4. Private Service Connect consumer-producer | Communication only through defined endpoints; independent teams managing own IP space, firewalls and routing | Many or changing ports/channels; protocols other than TCP/UDP; Layer 7 inspection needed |

## Notes

- Source inconsistency: in option 2 the source says "By design, traffic from one spoke network cannot reach another spoke network. However, if specific workloads must communicate with each other, you can set up direct peering between the spoke networks using VPC Network Peering", the same paragraph as in option 3; the option 2 diagram description on the same page says "The spoke VPC networks communicate with each other through the virtual appliances by using static routes with the internal load balancer as the next hop." In option 2, keep spoke-to-spoke traffic that requires inspection on the appliance path; direct peering between spokes sends that traffic over the peering connection instead of through the appliances, so use it only for traffic that does not need Layer 7 inspection. VPC Network Peering and routes are covered by gcp-networking.
- Source: https://docs.cloud.google.com/architecture/landing-zones/decide-network-design (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- The "implement" companion page (landing-zones/implement-network-design) is covered by the vpc-network-design category; the source also links Terraform example foundation and Fabric FAST modules (gcp-iac).
- The table in Options / Props summarizes the source's prose; the source has no such table.
- The source links the VPC Network Peering quotas (https://docs.cloud.google.com/vpc/docs/quota#vpc-peering) for the limits mentioned in options 1, 2 and 3; no numeric limits are given on this page.
- Source inconsistency: the source says "The service attachment can be in a different region from the endpoint if the endpoint is configured for global access"; the Private Service Connect endpoint documentation (https://docs.cloud.google.com/vpc/docs/about-accessing-vpc-hosted-services-endpoints, retrieved 2026-11-30) states that "Private Service Connect endpoints must be created in the same region as the published service that is the target of the endpoint", and that global access lets clients in other regions send traffic to the endpoint. Create the endpoint in the region of the service attachment; global access only lets clients in other regions reach that endpoint. The configuration documentation (https://docs.cloud.google.com/vpc/docs/configure-private-service-connect-services, retrieved 2026-11-30) also states that connecting a global access endpoint to a service that is not configured for global access breaks health checks, so traffic may go to unhealthy backends and be dropped, and the VPC-hosted services documentation (https://docs.cloud.google.com/vpc/docs/about-vpc-hosted-services, retrieved 2026-11-30) states that consumer global access depends on the producer load balancer type: internal passthrough Network Load Balancers and internal protocol forwarding need global access enabled on the load balancer or forwarding rule, and regional internal Application Load Balancers and regional internal proxy Network Load Balancers need it enabled before the service attachment is created. Do not enable global access on the endpoint alone; confirm that the producer load balancer is configured for global access first. Private Service Connect is covered by gcp-networking.
- Network products (Shared VPC, VPC Network Peering, Private Service Connect, Cloud VPN, Cloud Interconnect, Cloud NAT) belong to gcp-networking.

## Related

- [landing-zones.md](./landing-zones.md)
- [decide-resource-hierarchy.md](./decide-resource-hierarchy.md)
- [decide-security.md](./decide-security.md)
