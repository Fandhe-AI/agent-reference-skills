---
source: https://docs.cloud.google.com/architecture/network-application-delivery
---

# Networking for internet-facing application delivery: Reference architectures

Part of the series on networking and security architectures for enterprises migrating data center workloads to Google Cloud. Describes how Google Cloud products help secure and scale internet-facing applications (for example a multi-tier web application) under the lift-and-shift, hybrid services and zero-trust distributed patterns.

## Signature / Usage

Consider the limitations of Application Load Balancers (see the Limitations section of the "External Application Load Balancer overview": https://docs.cloud.google.com/load-balancing/docs/https#limitations).

### Lift-and-shift architecture

- Internet-facing applications moving to the cloud must scale and have security controls and visibility equivalent to on-premises; network virtual appliances available in the marketplace can provide these.
- Appliances give functionality and visibility consistent with on-premises. You deploy the appliance image by using autoscaled managed instance groups; "It's up to you to monitor and manage the health of the VM instances that run the appliance, and you also maintain software updates for the appliance."
- After the initial shift, you might transition from self-managed network virtual appliances to managed services.
- Example: a network virtual appliance configured as the frontend of a web tier application. Partner solutions: Google Cloud Marketplace (networking category).

### Hybrid services architecture

Approaches to manage internet-facing applications at scale:

- Google's global network of anycast DNS name servers (high availability, low latency) to translate domain names to IP addresses.
- Google's global fleet of external Application Load Balancers to route traffic to an application hosted in Google Cloud, on-premises or on another public cloud; they scale automatically and send each request to a healthy backend. With hybrid connectivity network endpoint groups you bring external Application Load Balancer capabilities to services on existing infrastructure outside Google Cloud, privately connected through a VPN tunnel or Cloud Interconnect.
- Other network edge services: Cloud CDN to distribute content, Google Cloud Armor to protect content, Identity-Aware Proxy (IAP) to control access to services.
- Choosing a load balancer: an Application Load Balancer (HTTP/HTTPS) routes requests by attributes such as the HTTP URI; a proxy Network Load Balancer implements TLS offload, TCP proxy, or external load balancing to backends in multiple regions; a passthrough Network Load Balancer preserves client source IP addresses, avoids proxy overhead and supports additional protocols like UDP, ESP and ICMP.
- Cloud Armor: an edge DDoS defense and WAF product "available to all services that are accessed through load balancers."
- Google-managed SSL certificates: you can reuse certificates and private keys already used for other Google Cloud products, eliminating separate certificate management.
- Enable caching on your application to take advantage of the distributed delivery footprint of Cloud CDN.
- Cloud Next Generation Firewall to inspect and filter traffic in VPC networks.
- Cloud IDS to detect threats in north-south traffic (mirrors and inspects all internet and internal traffic).

### Zero Trust Distributed Architecture

- Extends to application delivery from the internet: the external Application Load Balancer provides global load balancing across GKE clusters with Cloud Service Mesh meshes in distinct clusters.
- Composite ingress model: the first-tier load balancer provides cluster selection; a Cloud Service Mesh-managed ingress gateway provides cluster-specific load balancing and ingress security. Example of multi-cluster ingress: the Cymbal Bank reference architecture in the enterprise application blueprint (https://docs.cloud.google.com/architecture/blueprints/enterprise-application-blueprint/cymbal-bank). See also "From edge to mesh: Expose service mesh applications through GKE Gateway" (https://docs.cloud.google.com/architecture/exposing-service-mesh-apps-through-gke-ingress, title retrieved 2026-12-26; the Architecture Center release notes record the 2026-12-16 change to GKE Gateway, and the source page of this reference still links it under the former title "Exposing service mesh applications through GKE Ingress").
- The external Application Load Balancer directs traffic from the internet to the service mesh through an ingress gateway, a dedicated proxy in the mesh.

## Options / Props

| Load balancer | Use for |
|---|---|
| Application Load Balancer (HTTP/HTTPS) | Routing by request attributes such as HTTP URI |
| Proxy Network Load Balancer | TLS offload, TCP proxy, external load balancing to backends in multiple regions |
| Passthrough Network Load Balancer | Preserve client source IP addresses, avoid proxy overhead, protocols such as UDP, ESP, ICMP |

| Pattern | Products named |
|---|---|
| Lift-and-shift | Marketplace network virtual appliances in autoscaled managed instance groups |
| Hybrid services | Anycast DNS; external Application Load Balancer with hybrid connectivity NEGs; Cloud CDN; Cloud Armor; IAP; Google-managed SSL certificates; Cloud NGFW; Cloud IDS |
| Zero-trust distributed | External Application Load Balancer; GKE; Cloud Service Mesh ingress gateway |

## Notes

- Source inconsistency: the source says of Google-managed SSL certificates "You can reuse certificates and private keys that you already use for other Google Cloud products"; the Certificate Manager documentation (https://docs.cloud.google.com/certificate-manager/docs/core-components, retrieved 2026-11-30) states that Google-managed certificates are "certificates that Google Cloud obtains and manages for you. When a new Google-managed certificate is issued or renewed, Certificate Manager uses a freshly generated private key for the certificate", whereas self-managed certificates are ones that you obtain, provision, and renew yourself. To keep an existing certificate and private key, upload it as a self-managed certificate and renew it yourself; with Google-managed certificates, Google generates a new key at each issuance and renewal. Certificate Manager is covered by gcp-security, and load balancer certificates by gcp-load-balancing.
- Source inconsistency: the source says Cloud Armor is "available to all services that are accessed through load balancers"; the Cloud Armor documentation (https://docs.cloud.google.com/armor/docs/cloud-armor-overview, retrieved 2026-11-30) states that security policies attach to the backend services of specific load balancer types (the external Application Load Balancers, the regional internal Application Load Balancer, the proxy Network Load Balancers and the regional external passthrough Network Load Balancer), that some protections such as Adaptive Protection need a Cloud Armor Enterprise subscription, and that policies can also protect resources not behind a load balancer such as VM instances with external IP addresses. Do not assume every load balancer or every Cloud Armor feature is available for a service; check the load balancer type and the tier before designing the protection. Cloud Armor is covered by gcp-security.
- The tables in Options / Props summarize the source's prose; the source has no such tables.
- Product setup belongs to `gcp-load-balancing` (load balancers, Cloud CDN, managed certificates), `gcp-security` (Cloud Armor, IAP), `gcp-networking` (Cloud NGFW, Cloud IDS) and `gcp-gke` (Cloud Service Mesh). See also "Use Cloud Armor, load balancing, and Cloud CDN to deploy programmable global front ends" (https://docs.cloud.google.com/architecture/deploy-programmable-gfe-cloud-armor-lb-cdn).
- Source: https://docs.cloud.google.com/architecture/network-application-delivery (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [network-architecture.md](./network-architecture.md)
- [network-secure-intra-cloud-access.md](./network-secure-intra-cloud-access.md)
- [network-hybrid-multicloud.md](./network-hybrid-multicloud.md)
