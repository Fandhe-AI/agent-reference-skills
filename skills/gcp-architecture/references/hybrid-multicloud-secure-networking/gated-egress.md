---
source: https://docs.cloud.google.com/architecture/hybrid-multicloud-secure-networking-patterns/gated-egress
---

# Gated egress

Exposes select APIs from the on-premises environment or another cloud environment to workloads deployed in Google Cloud, without exposing them directly to the public internet, through an API gateway, proxy or load balancer acting as a facade.

## Signature / Usage

### The pattern

- The limited exposure is facilitated through an API gateway or proxy, or a load balancer that serves as a facade for existing workloads; the gateway functionality can be deployed in an isolated perimeter network segment (like a DMZ).
- Applies primarily to (but isn't limited to) tiered and partitioned application architecture patterns. With backend workloads in an internal network, it helps maintain a higher level of security in the on-premises environment.
- Communication requirements:
  - Workloads deployed in Google Cloud communicate with the API gateway or load balancer (or a Private Service Connect endpoint) that exposes the application using internal IP addresses.
  - Other systems in the private computing environment can't be reached directly from within Google Cloud.
  - Communication from the private computing environment to any workload deployed in Google Cloud isn't allowed.
  - Traffic to the private APIs in other environments is only initiated from within Google Cloud.
- The guide focuses on environments connected over a private hybrid network. If the organization's security requirements permit, API calls to remote target APIs with public IP addresses can be reached directly over the internet, but then consider these mechanisms: API OAuth 2.0 with TLS; rate limiting; threat protection policies; mutual TLS configured to the backend of the API layer; IP address allowlist filtering to only allow communication with predefined API sources and destinations from both sides. See also Best practices for securing your applications and APIs using Apigee.

### Architecture

- On the Google Cloud side, deploy workloads into VPCs (single or multiple, shared or non-shared) aligned with the projects and resource hierarchy design.
- The VPC networks are extended to the other environments (on-premises or another cloud) using a suitable hybrid and multicloud connectivity so environments communicate over internal IP addresses.
- To limit traffic that originates from specific VPC IP addresses and is destined for remote gateways or load balancers, use IP address allowlist filtering. Return traffic is allowed when using stateful firewall rules. Use any combination of: firewall rules or firewall policies; an NVA with NGFW inspection capabilities in the network path; Cloud Next Generation Firewall Enterprise with IPS for deep packet inspection for threat prevention.
- All environments share overlap-free RFC 1918 IP address space.

### Variations

The gated egress pattern can be combined with other approaches to meet different design requirements that still consider the communication requirements of this pattern. The pattern offers two options: use Google Cloud API gateway and global frontend, and expose remote services using Private Service Connect.

### Variation: Use Google Cloud API gateway and global frontend

- API exposure and management reside within Google Cloud, for example with Apigee as the API platform; whether to deploy an API gateway or load balancer in the remote environment depends on your needs and configuration. Apigee provides two options for provisioning connectivity: with VPC peering, or without VPC peering.
- Google Cloud global frontend capabilities (Cloud Load Balancing, Cloud CDN when accessed over Cloud Interconnect, and Cross-Cloud Interconnect) speed up user access to applications with backends in on-premises or other cloud environments. Content is delivered from Google Cloud points of presence (PoP), present on over 180 internet exchanges and at over 160 interconnection facilities. Apigee with Cloud CDN can reduce latency, host APIs globally and increase availability for peak traffic.
- The example design is based on Private Service Connect without VPC peering.
  - Northbound: a load balancer where client requests terminate and are routed to a Private Service Connect backend; the Private Service Connect backend lets a Google Cloud load balancer send client requests over a Private Service Connect connection associated with a producer service attachment to the published service (the Apigee runtime instance) using Private Service Connect network endpoint groups (NEGs).
  - Southbound: a Private Service Connect endpoint that references a service attachment associated with an internal load balancer (ILB) in the customer VPC; the ILB is deployed with hybrid connectivity NEGs; hybrid services are accessed through the hybrid connectivity NEG over hybrid network connectivity such as VPN or Cloud Interconnect. See Set up a regional internal proxy Network Load Balancer with hybrid connectivity and Private Service Connect deployment patterns.
- Depending on requirements, the APIs of the on-premises backends can be exposed through Apigee Hybrid, a third party API gateway or proxy, or a load balancer.

### Variation: Expose remote services using Private Service Connect

Use it for these scenarios:

- You aren't using an API platform, or you want to avoid connecting the entire VPC network directly to an external environment because of security restrictions or compliance requirements, or an IP address range overlap (such as in a merger and acquisition scenario).
- To enable secure uni-directional communications between clients, applications and services across environments even when you have a short deadline.
- You might need connectivity to multiple consumer VPCs through a service-producer VPC (transit VPC) for highly scalable multi-tenant or single-tenant service models, to reach published services on other environments.

Details:

- Private Service Connect provides an internal IP address for published applications consumed as APIs, enabling secure access within the private network across regions and over hybrid connectivity.
- Publish with a service attachment that references a regional internal proxy Network Load Balancer or an internal Application Load Balancer; the load balancer uses a hybrid network endpoint group (hybrid connectivity NEG) in a producer VPC that acts as a transit VPC. This provides an alternative to peering to a transit VPC.
- Multiple frontends, backends or endpoints can connect to the same service attachment, so multiple VPC networks or consumers can access the same service, including multi-tenant scenarios where consumer VPC IP ranges overlap.
- IP address overlap is one of the most common issues when integrating applications in different environments; Private Service Connect avoids it without provisioning or managing extra components like Cloud NAT or an NVA for IP translation.
- Advantages: avoids potential shared scaling dependencies and complex manageability at scale; improves security with fine-grained connectivity control; reduces IP address coordination between the service producer and consumer and the remote external environment.
- The design can later be expanded to integrate Apigee as the API platform.
- A Private Service Connect endpoint can be made accessible from other regions with Private Service Connect global access (client in the same or a different region, for high availability across regions or to reach single-region services). Inter-regional outbound charges apply to the traffic destined to endpoints with global access.

### Best practices

- Consider Apigee and Apigee Hybrid as the API platform: a proxy layer and facade for backend service APIs with security capabilities, rate limiting, quotas and analytics. Use Apigee Adapter for Envoy with an Apigee Hybrid deployment with Kubernetes where applicable.
- VPC and project design should be driven by your resource hierarchy and secure communication model requirements.
- When API gateways are used, also use an IP address allowlist to limit communications to the specific sources and destinations of API consumers and gateways, which may be hosted in different environments.
- Use VPC firewall rules or firewall policies to control access to Private Service Connect resources through the Private Service Connect endpoint.
- If an application is exposed externally through an application load balancer, consider Google Cloud Armor as an extra layer against DDoS and application layer threats.
- If instances need internet access, use Cloud NAT in the application (consumer) VPC, avoiding external public IP addresses on VMs deployed behind an API gateway or load balancer; for outbound web traffic use Secure Web Proxy.
- Review the general best practices.

## Notes

- To chain an internal Application Load Balancer with an external Application Load Balancer for distributed wellness checks and for connecting multiple VPCs to on-premises over multiple hybrid connections, see "Explicit Chaining of Google Cloud L7 Load Balancers with PSC" (referenced by the source).
- Private Service Connect, hybrid NEGs and Cloud NAT belong to `gcp-networking` / `gcp-load-balancing`; Apigee to `gcp-apigee` (API proxies and policies) and `gcp-apigee-ops` (provisioning, networking and Apigee hybrid).
- Source inconsistency: the source says you "can make the Private Service Connect endpoint accessible from other regions" by using Private Service Connect global access; the Private Service Connect documentation (https://docs.cloud.google.com/vpc/docs/about-vpc-hosted-services and https://docs.cloud.google.com/vpc/docs/configure-private-service-connect-services, retrieved 2026-11-30) states that consumer global access works only if the producer service supports it (for some producer types only if global access is enabled on the load balancer or forwarding rule, and for regional internal Application and proxy Network Load Balancers only if enabled before the attachment is created), and that connecting a global access endpoint to a service that is not configured for global access breaks health checks, so traffic may go to unhealthy backends and be dropped. Enable global access on the producer load balancer or service attachment first, and do not assume every producer supports it. Private Service Connect is covered by gcp-networking.
- Source inconsistency: the source says Cloud Next Generation Firewall Enterprise with IPS is used "to implement deep packet inspection for threat prevention" for traffic toward remote gateways and load balancers; the Cloud NGFW documentation (https://docs.cloud.google.com/firewall/docs/about-firewall-endpoints and https://docs.cloud.google.com/firewall/docs/about-intrusion-prevention, retrieved 2026-11-30) states that a firewall endpoint is zonal, that the endpoint and the protected workloads must be in the same zone (zones without an attached endpoint get no inspection), that intranode visibility for GKE is unsupported, and that inspecting egress traffic from serverless workloads is not supported. Plan a firewall endpoint in each zone that hosts the workloads whose egress you inspect, and do not count on inspection of serverless egress or GKE intranode traffic. Cloud NGFW is covered by gcp-networking.
- Source: https://docs.cloud.google.com/architecture/hybrid-multicloud-secure-networking-patterns/gated-egress (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [gated-patterns.md](./gated-patterns.md)
- [gated-ingress.md](./gated-ingress.md)
- [gated-egress-ingress.md](./gated-egress-ingress.md)
- [general-best-practices.md](./general-best-practices.md)
