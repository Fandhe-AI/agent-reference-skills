---
source: https://docs.cloud.google.com/architecture/hybrid-multicloud-secure-networking-patterns/gated-ingress
---

# Gated ingress

Exposes select APIs of workloads running in Google Cloud to the private computing environment without exposing them to the public internet. It is the counterpart to gated egress and suits edge hybrid, tiered hybrid and partitioned multicloud scenarios.

## Signature / Usage

### The pattern

- Limited exposure through an API gateway or load balancer that serves as a facade for existing workloads or services, accessible to private, on-premises or other cloud environments:
  - Workloads in the private computing environment or other clouds communicate with the API gateway or load balancer using internal IP addresses. Other systems deployed in Google Cloud can't be reached.
  - Communication from Google Cloud to the private environment or other clouds isn't allowed. Traffic is only initiated from the private environment or other clouds to the APIs in Google Cloud.

### Architecture

- Workloads are deployed into an application VPC (or multiple VPCs); the Google Cloud network extends to other environments by hybrid or multicloud network connectivity.
- Optionally use a transit VPC to: provide additional perimeter security layers to allow access to specific APIs outside the application VPC; route traffic to the IP addresses of the APIs (VPC firewall rules can prevent some sources from accessing certain APIs through an endpoint); inspect Layer 7 traffic by integrating an NVA.
- Access APIs through an API gateway or a load balancer (proxy or application load balancer) as a proxy layer, abstraction and facade. To distribute traffic across multiple API gateway instances you could use an internal passthrough Network Load Balancer.
- Provide limited, fine-grained access to a published service through a Private Service Connect endpoint, using a load balancer through Private Service Connect.
- All environments should use an overlap-free RFC 1918 IP address space.
- With Apigee as the API platform: gateway or proxy functionality, security capabilities, rate limiting, analytics. Northbound traffic passes through a Private Service Connect endpoint in the application VPC associated with the Apigee VPC; at the application VPC an internal load balancer exposes the application APIs through a Private Service Connect endpoint presented in the Apigee VPC (architecture with VPC peering disabled). Configure firewall rules and traffic filtering at the application VPC for fine-grained, controlled access, to stop systems reaching applications without passing through the Private Service Connect endpoint and API gateway; you can also restrict advertising the backend workload's internal subnet to the on-premises network.
- Where security requires perimeter inspection outside the application VPC (including hybrid connectivity traffic), incorporate a transit VPC with NGFW NVAs with multiple network interfaces, or Cloud Next Generation Firewall Enterprise with IPS, to perform deep packet inspection outside of your application VPC. Northbound traffic then passes through the transit VPC toward the Private Service Connect endpoint in the transit VPC associated with the Apigee VPC.
- Several endpoints can be provisioned in the same VPC network; control network paths using Cloud Router and VPC firewall rules. Example: with multiple hybrid connections, send some traffic to specific Google APIs or published services over one connection and the rest over another; Private Service Connect global access can provide failover options.

### Variations

The gated ingress pattern can be combined with other approaches to meet different design requirements, while still considering the communication requirements of the pattern. The pattern offers three options: access Google APIs from other environments, expose application backends to other environments using Private Service Connect, and use a hub and spoke architecture to expose application backends to other environments.

### Variation: Access Google APIs from other environments

- Private Service Connect enables reachability to supported Google APIs and services (including Google Maps, Google Ads and Google Cloud) from on-premises or other clouds over a hybrid network connection using the IP address of the endpoint, without public internet (for example Cloud Storage or BigQuery).
- The on-premises network must be connected to the transit (consumer) VPC network using Cloud VPN tunnels or a Cloud Interconnect VLAN attachment.
- Endpoints target a bundle of Google APIs; backends target a specific regional Google API.
- Private Service Connect endpoints for Google APIs are registered with Service Directory.

### Variation: Expose application backends to other environments using Private Service Connect

- As in tiered hybrid, you might deploy backends in Google Cloud while keeping frontends in private environments (less common; applicable to heavyweight, monolithic frontends relying on legacy components, or more commonly distributed applications across on-premises and other clouds that need connectivity to backends in Google Cloud).
- Use a local API gateway or load balancer in the private or other cloud environment to expose the frontend to the public internet; Private Service Connect in Google Cloud gives private connectivity to backends exposed through a Private Service Connect endpoint, ideally using predefined APIs.
- The example uses an Apigee Hybrid deployment: a management plane in Google Cloud and a runtime plane in your other environment, installed on a distributed API gateway on a supported Kubernetes platform. Apigee on Google Cloud can be used with Apigee Hybrid (see distributed API gateways in gated egress and ingress).

### Variation: Use a hub and spoke architecture to expose application backends to other environments

- A hub VPC is the central point of interconnection for spoke VPCs, enabling secure communication over private hybrid connectivity. Optionally, local API gateway capabilities in other environments (such as Apigee Hybrid) terminate client requests locally where the frontend is hosted.
- Optionally integrate an NVA with NGFW for Layer 7 inspection (to comply with security policy standards). The design assumes spoke VPCs don't require direct VPC to VPC communication; if spoke-to-spoke communication is required, the NVA can facilitate it. With different backends in different VPCs, use Private Service Connect to expose them to the Apigee VPC.
- With VPC peering between spokes and hub, consider the transitivity limitation of VPC peering. Options to overcome it: use an NVA to interconnect the VPCs; where applicable consider the Private Service Connect model; to connect the Apigee VPC with backends in other Google Cloud projects in the same organization without additional components, use Shared VPC.
- If NVAs are required for traffic inspection (including traffic from other environments), terminate hybrid connectivity on the hybrid-transit VPC; without NVAs, terminate it at the hub VPC.
- If certain load-balancing or security capabilities are needed (Google Cloud Armor DDoS protection or WAF), optionally deploy an external Application Load Balancer at the perimeter through an external VPC before routing external client requests to backends.

### Best practices

- When client requests from the internet must be received locally by a frontend in a private on-premises or other cloud environment, consider Apigee Hybrid as the API gateway; it also facilitates a seamless migration to a fully Google Cloud-hosted environment while keeping Apigee as the API platform.
- Use Apigee Adapter for Envoy with an Apigee Hybrid deployment with Kubernetes where applicable.
- VPC and project design should follow the resource hierarchy and secure communication model requirements.
- A transit VPC gives flexibility to provision additional perimeter security and hybrid connectivity outside the workload VPC.
- Use Private Service Connect to access Google APIs and services from on-premises or other clouds using the endpoint's internal IP address over hybrid connectivity.
- Use VPC Service Controls service perimeters at project or VPC network level to protect Google Cloud services and mitigate data exfiltration; you can extend service perimeters to a hybrid environment over a VPN or Cloud Interconnect.
- Use VPC firewall rules or firewall policies to control network-level access to Private Service Connect resources through the endpoint (for example outbound firewall rules at the application (consumer) VPC restricting VM access to the IP or subnet of your endpoints).
- Consider NVA high availability to avoid a single point of failure; follow the vendor's HA guidance.
- To strengthen perimeter security of the API gateway deployed in the other environment, optionally implement load balancing and web application firewall mechanisms at the perimeter network directly connected to the internet.
- If instances need internet access, use Cloud NAT in the application VPC (avoid external public IP addresses on VMs behind an API gateway or load balancer); for outbound web traffic use Secure Web Proxy.
- Review the general best practices.

## Notes

- VPC Service Controls belongs to `gcp-security`; Private Service Connect / Cloud NAT / Cloud Router to `gcp-networking`; Apigee to `gcp-apigee` (API proxies and policies) and `gcp-apigee-ops` (provisioning, networking and Apigee hybrid).
- Source inconsistency: the source says Private Service Connect global access can be used "to provide failover options"; the Private Service Connect documentation (https://docs.cloud.google.com/vpc/docs/about-vpc-hosted-services and https://docs.cloud.google.com/vpc/docs/configure-private-service-connect-services, retrieved 2026-11-30) states that consumer global access works only if the producer service supports it (for some producer types only if global access is enabled on the load balancer or forwarding rule, and for regional internal Application and proxy Network Load Balancers only if enabled before the attachment is created), and that connecting a global access endpoint to a service that is not configured for global access breaks health checks, so traffic may go to unhealthy backends and be dropped. Enable global access on the producer load balancer or service attachment first, and do not rely on it for failover with a producer that does not support it. Private Service Connect is covered by gcp-networking.
- Source inconsistency: the source says Cloud Next Generation Firewall Enterprise with IPS can "perform deep packet inspection outside of your application VPC"; the Cloud NGFW documentation (https://docs.cloud.google.com/firewall/docs/about-firewall-endpoints and https://docs.cloud.google.com/firewall/docs/about-intrusion-prevention, retrieved 2026-11-30) states that a firewall endpoint is zonal, that the endpoint and the protected workloads must be in the same zone (zones without an attached endpoint get no inspection), that intranode visibility for GKE is unsupported, and that inspecting egress traffic from serverless workloads is not supported. Plan a firewall endpoint in each zone that hosts the workloads you inspect, and do not count on inspection of serverless egress or GKE intranode traffic. Cloud NGFW is covered by gcp-networking.
- Source: https://docs.cloud.google.com/architecture/hybrid-multicloud-secure-networking-patterns/gated-ingress (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [gated-patterns.md](./gated-patterns.md)
- [gated-egress.md](./gated-egress.md)
- [gated-egress-ingress.md](./gated-egress-ingress.md)
- [general-best-practices.md](./general-best-practices.md)
