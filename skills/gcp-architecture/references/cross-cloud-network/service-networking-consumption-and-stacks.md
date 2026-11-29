---
source: https://docs.cloud.google.com/architecture/ccn-distributed-apps-design/service-networking
---

# Cross-Cloud Network service networking: consumption patterns and application stacks

Second part of the Cross-Cloud Network service networking guide: shared versus dedicated consumer access points for published services, assembling regional and global application stacks, private access to services hosted in external networks, centralizing service access, and other considerations (GKE control plane, VPC Service Controls, DNS for APIs and services).

## Signature / Usage

### Define consumption patterns for published services

- Published services can run in your VPC network, another VPC network, an on-premises data center, or the cloud. Your application consumes them through an access point: an IP address in a private services access subnet, a Private Service Connect endpoint, or a VIP for a load balancer using Private Service Connect NEGs.
- Consumer access points can be shared across networks or dedicated to a single network. Decide based on whether your organization delegates creating consumer access points to each application group or manages service access in a consolidated manner.
- Managing service access involves: creating the access points; deploying them in a services access VPC (a VPC with the appropriate reachability); registering the access points' IP addresses and URLs in DNS; managing security certificates and resiliency in the consumer space when adding load balancing in front of the access points.
- Dedicated mode replicates some elements (for example a service registered with multiple DNS names by each application group, with multiple sets of TLS certificates). Shared consumer access points are deployed in service access VPCs, reachable from any other VPC or external network; dedicated ones are deployed in application VPCs, reachable only from within that application VPC.
- The main difference between a service access VPC and an application VPC is the transitive connectivity for service access points. A VPC can host application resources as well as shared access points; then it should be configured and handled as a service VPC.

#### Shared managed services access

For all consumption methods, including Private Service Connect:

- Deploy the consumer access points in a services VPC (transitive reachability to other VPCs).
- If the service access VPC is connected with HA VPN, advertise the subnet for the consumer access point as a custom route advertisement from the Cloud Router that peers over HA VPN. For Google APIs, advertise the host IP address of the API.
- Update multicloud firewall rules to allow the private services access subnet.

Additional for private services access:

- Export custom routes to the service producer's network.
- Create ingress firewall rules to allow the private services access subnet into the application VPCs.
- Create ingress firewall rules to allow the private services access subnet into the services VPC.

For serverless service access:

- The access connector requires a dedicated /28 regular subnet.
- Cloud Router advertises regular subnets by default.
- Create ingress firewall rules to allow the VPC access subnet within the VPC(s).
- Update multicloud firewall rules to allow the VPC access connector subnet.
- Create ingress firewall rule(s) to allow the private services access subnet into the application VPC(s).

#### Dedicated managed services access

- In each application VPC where access is needed, deploy a forwarding rule for the service to create an access point.
- For private services access, create ingress firewall rule(s) to allow the private services access subnet into the application VPC(s).
- For serverless service access: the access connector requires a dedicated /28 regular subnet, and create ingress firewall rules to allow the VPC Access connector subnet within the application VPC(s).

### Assemble the application stack

#### Design regional application stacks

- Use regional stacks for the regional or multi-regional deployment archetypes. A regional stack is a concatenation of regional application service layers (for example web layer, application layer and database layer in the same region).
- Each regional layer uses load balancers to distribute traffic across the layer's endpoints in that region. "Reliability is achieved by distributing the backend resources across three or more zones in the region."
- Layers in other CSPs or on-premises data centers should be deployed in equivalent regions in the external networks; published services must be available in the region of the stack. Layer URLs must resolve to the specific load balancer frontend regional IP address, registered in the relevant DNS zone for each application service.
- Active-standby resiliency: a complete instance of the stack is deployed in each region across cloud data centers. On a regional failure in any layer, the stack in the other region takes over delivery of the entire application, in response to out-of-band monitoring. When a failure is reported for a layer, the application frontend is re-anchored to the backup stack. The application references a set of regional name records so each layer keeps its connections within the same region.

#### Design global application stacks

- With the global archetype each layer includes backends in multiple regions, expanding the resiliency pool beyond a single region and enabling automated failover detection and reconvergence.
- Example components: on-premises services with load balancer frontends reachable over Cloud Interconnect from the transit VPC; a transit VPC hosting hybrid connections; an application VPC hosting the core application behind load balancers reachable from and able to reach backends in any region; a services VPC hosting access points for services in other locations, reachable over HA VPN to the transit VPC; service producer VPCs whose services are reachable through Private Service Connect backends deployed as global backends to regional load balancers in the services VPC.
- To make the application reachable from the internet, add a global external Application Load Balancer pointing at the application workloads in the application VPC.
- Global backends for each layer allow recovery from failure of all backend endpoints in one region. Each region has a regional load balancer frontend per layer; during regional failover the internal regional frontends are reachable across regions through global access. Use DNS geolocation routing policies to select the most appropriate regional frontend, and DNS health checks to automate failover from one frontend to another.
- Services published using Private Service Connect backends benefit from Private Service Connect global access, which makes a backend reachable from any region and lessens disruption from layer failures; the backends can be used as global backends.

#### Provide private access to services hosted in external networks

- To publish a local access point for a service hosted in another network, use an internal regional TCP proxy load balancer with hybrid NEGs. This lets a producer hosted on-premises or in other clouds be available to consumers in your VPC network.
- To make the hybrid service available in a VPC other than the one hosting the load balancer, use Private Service Connect: place a service attachment in front of the internal regional TCP proxy load balancer.
- In a cross-cloud environment a hybrid NEG allows secure application-to-application communication. When a different organization publishes an application service, use a hybrid NEG to extend private access abstractions for it.
- Hybrid load balancers with hybrid NEGs and Private Service Connect service attachments sit in a VPC that is part of a service producer project, usually a different VPC than the transit VPC (it is within the producer's administrative scope). The producer VPC "doesn't need to be connected over VPC peering or HA VPN with the consumer VPC".

#### Centralize service access

- Service access can be centralized in a VPC network and accessed from other application networks (a dedicated services VPC).
- When services are frontended with application load balancers, consolidate onto fewer load balancers by using URL maps to steer traffic to different service backends. In principle a full application stack could use a single application load balancer with service backends and URL mappings.
- In this implementation you must use hybrid NEGs across VPCs for most backend types; the exception is a Private Service Connect NEG or backend.
- Cost of hybrid NEGs across VPCs: "foregoing autohealing and autoscaling for the backends". Published services already have a producer-side load balancer providing autoscaling, so the limitations apply only when you centralize the load balancing for service layers composed natively rather than consumed from publication.
- Services are consumed through an additional layer of load balancing; you also manage certificates, resiliency and additional DNS mappings in the consumer project. Private Service Connect service endpoints are reachable across NCC spoke VPCs.

### Other considerations

#### GKE control plane considerations

- The GKE control plane is deployed in a Google managed tenant project connected to the customer's VPC using VPC Network Peering. Because VPC Network Peering isn't transitive, direct communication to the control plane over a hub-and-spoke peered topology isn't possible.
- If GKE is deployed in a centralized VPC, control plane access is available across clouds and within Google Cloud. If GKE is deployed in decentralized VPCs, direct communication to the control plane isn't possible. If requirements need control plane access with the decentralized pattern, deploy a connect agent that acts as a proxy and overcomes the non-transitive peering limitation.

#### Security: VPC Service Controls

- "For workloads involving sensitive data, use VPC Service Controls" to configure service perimeters around VPC resources and Google-managed services and control data movement across the perimeter boundary. You can group projects and the on-premises network into a single perimeter that prevents data access through Google-managed services.
- VPC Service Controls ingress and egress rules allow projects and services in different perimeters to communicate (including VPC networks that aren't inside the perimeter).
- For recommended deployment architectures, onboarding and operations see Best practices for VPC Service Controls for enterprises and the Security Foundations Blueprint (https://docs.cloud.google.com/architecture/vpc-service-controls-enterprise-best-practices, https://docs.cloud.google.com/architecture/blueprints/security-foundations).

#### DNS for APIs/Services

- Service producers can publish services using Private Service Connect and optionally configure a DNS domain name for the service. If configured and a consumer creates an endpoint targeting that service, Private Service Connect and Service Directory automatically create DNS entries in a private DNS zone in the consumer's VPC network.

## Options / Props

| Aspect | Shared (centralized) access | Dedicated access |
|---|---|---|
| Where access points live | Services access VPC (transitive reachability) | Each application VPC |
| Reachable from | Any other VPC or external network | Only resources in that application VPC |
| Who manages | Central team managing service access in a consolidated manner | Each application group, delegated |
| Side effects | Extra consumer-side load balancing layer to manage (certificates, resiliency, DNS) when centralizing with load balancers | Replicated elements (DNS names, TLS certificates) per application group |

| Application stack | Archetype | Failover |
|---|---|---|
| Regional stack | Regional / multi-regional | Active-standby: re-anchor frontend to the backup regional stack via DNS name records |
| Global stack | Global | Global backends per layer; internal frontends reachable via global access; DNS geolocation routing and health checks |

## Notes

- The tables in Options / Props summarize the source's prose; the source has no such tables.
- The source's link text "Security Foundations Blueprint" is the blueprint now named the enterprise foundations blueprint: "The enterprise foundations blueprint (formerly known as the security foundations blueprint) is intended for architects, security practitioners, and" (https://docs.cloud.google.com/architecture/blueprints/security-foundations, retrieved 2026-11-30).
- Source: https://docs.cloud.google.com/architecture/ccn-distributed-apps-design/service-networking (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Product setup of VPC Service Controls belongs to the `gcp-security` skill; Private Service Connect, Cloud Router and DNS to `gcp-networking`; GKE to `gcp-gke`.

## Related

- [service-networking-application-services.md](./service-networking-application-services.md)
- [connectivity-internal-dns.md](./connectivity-internal-dns.md)
- [security.md](./security.md)
