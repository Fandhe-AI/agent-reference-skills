---
source: https://docs.cloud.google.com/architecture/hybrid-multicloud-secure-networking-patterns/gated-patterns
---

# Gated patterns

The gated pattern exposes select applications and services in a fine-grained manner, based on specific exposed APIs or endpoints between environments. This page introduces the three options and the design options common to all of them.

## Signature / Usage

### Options

- Gated egress.
- Gated ingress.
- Gated egress and ingress (bidirectional gated in both directions).
- The main landing zone architecture might incorporate one pattern or a combination of patterns simultaneously; the specific deployment is determined by the communication requirements of each gated pattern.
- In general, the gated pattern can be applied with the landing zone design option that exposes services in a consumer-producer model.

### Common design options

- Zero Trust Distributed Architecture for containerized applications with microservice architecture, powered by Cloud Service Mesh, Apigee, and Apigee Adapter for Envoy (a lightweight Apigee gateway deployment within a Kubernetes cluster; popular open source edge and service proxy designed for cloud-first applications). It controls allowed secure service-to-service communications and the direction of communication at the service level; traffic communication policies can be designed, fine-tuned and applied at the service level based on the selected pattern.
- Cloud Next Generation Firewall Enterprise with intrusion prevention service (IPS) can be implemented to perform deep packet inspection for threat prevention without any design or routing modifications; inspection depends on the applications being accessed, the communication model and security requirements.
- If security requirements demand Layer 7 and deep packet inspection beyond Cloud Next Generation Firewall, use a centralized next generation firewall (NGFW) hosted in a network virtual appliance (NVA); several Google Cloud security partners offer NGFW appliances. Integrating NVAs with gated patterns can require multiple security zones within the network design, each with distinct access control levels.

## Options / Props

| Option | Page |
|--------|------|
| Gated egress | [gated-egress.md](./gated-egress.md) |
| Gated ingress | [gated-ingress.md](./gated-ingress.md) |
| Gated egress and ingress (bidirectional gated in both directions) | [gated-egress-ingress.md](./gated-egress-ingress.md) |

## Notes

- Source inconsistency: the source says Cloud Next Generation Firewall Enterprise with IPS performs deep packet inspection "without any design or routing modifications"; the Cloud NGFW documentation (https://docs.cloud.google.com/firewall/docs/about-firewall-endpoints and https://docs.cloud.google.com/firewall/docs/about-intrusion-prevention, retrieved 2026-11-30) states that a firewall endpoint is zonal, that the endpoint and the protected workloads must be in the same zone (zones without an attached endpoint get no inspection), that intranode visibility for GKE is unsupported, and that inspecting egress traffic from serverless workloads is not supported. Plan a firewall endpoint in each zone that hosts protected workloads, and do not count on inspection of serverless egress or GKE intranode traffic. Cloud NGFW is covered by gcp-networking.
- Source: https://docs.cloud.google.com/architecture/hybrid-multicloud-secure-networking-patterns/gated-patterns (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [gated-egress.md](./gated-egress.md)
- [gated-ingress.md](./gated-ingress.md)
- [gated-egress-ingress.md](./gated-egress-ingress.md)
- [meshed-pattern.md](./meshed-pattern.md)
