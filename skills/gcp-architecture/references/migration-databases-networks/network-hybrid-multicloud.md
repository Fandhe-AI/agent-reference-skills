---
source: https://docs.cloud.google.com/architecture/network-hybrid-multicloud
---

# Networking for hybrid and multi-cloud workloads: Reference architectures

Part of the series on networking and security architectures for enterprises migrating data center workloads to Google Cloud. This page covers networking when workloads run in more than one place, such as on-premises and the cloud, or in multiple cloud environments, for the lift-and-shift, hybrid services and zero-trust distributed patterns.

## Signature / Usage

### Lift-and-shift architecture

#### Establishing private connectivity

- Connect to on-premises networks with Dedicated Interconnect or Partner Interconnect. Four Dedicated Interconnect connections in two different metros and different edge availability domains achieve 99.99% availability (99.99% is also achievable with Partner Interconnect). The enterprise foundations blueprint has more detail: "Hybrid connectivity between an on-premises environment and Google Cloud" (https://docs.cloud.google.com/architecture/blueprints/security-foundations/networking#hybrid-connectivity).
- For connectivity between Google Cloud networks and networks hosted by another cloud provider, use Cross-Cloud Interconnect.
- Note: consider Cloud Router properties when advertising prefixes and assigning route priorities (https://docs.cloud.google.com/network-connectivity/docs/router/concepts/advertised-routes#advertised-priority).
- Network Connectivity Center (NCC) lets you use Google's network for data transfer between multiple on-premises or cloud-hosted sites. Existing Cloud VPN, Cloud Interconnect, SD-WAN router appliances and VPC networks can be NCC spokes supporting data transfer between on-premises networks, branch sites, other cloud providers and Google Cloud VPC networks.

#### SD-WAN appliances

- NCC lets you use a third-party router appliance as an NCC spoke to connect an external site and VPC network resources. A router appliance can be a third-party SD-WAN router supported by a partner or another virtual appliance that exchanges routes with the Cloud Router instance. These are in addition to Cloud VPN and Cloud Interconnect spokes.
- Third-party appliances can perform security functions, integrated in the router appliance. A common pattern: a networking virtual appliance where on-premises traffic lands in a transit VPC network and the appliance establishes connectivity with the workload VPC network.

### Hybrid services architecture

- As in the intra-cloud case, NCC enables connectivity from branch sites and on-premises networks to Google Cloud. Private Service Connect provides private access to Google-managed services or lets you consume other services built and deployed in the cloud.
- Network security can combine VPC Service Controls, Google Cloud firewalls and network virtual appliances.

### Zero Trust Distributed Architecture

- Microservices run in service meshes deployed across different cloud providers and on-premises environments. Secure communication with mutual TLS (mTLS) and authorization policies. Enterprises commonly build meshes in the cloud and extend them on-premises. End-to-end mTLS between services (on-premises services accessing cloud services) is enabled using the east-west gateway and Server Name Indication (SNI)-based routing.
- Cloud Service Mesh helps secure service-to-service communications: configure authorization policies and deploy certificates and keys from a managed certificate authority.
- Hybrid environments typically have multiple mesh deployments (for example multiple GKE clusters). SNI routing at each cluster's GKE east-west gateway allows direct-to-workload mTLS routing by the gateway while preserving end-to-end mTLS connectivity.
- Across clouds, Cloud Service Mesh provides workload identity and an intermediate in-cluster certificate authority (CA) using CA Service. The intermediate CA can be chained to an external CA or hosted in Google; CA attributes such as region and signature algorithm can be customized using enterprise-owned HSMs and Cloud HSM.
- Workload identity assigns distinct, fine-grained identities and authorization to each microservice. Cloud Service Mesh manages certificate issuance and automatic rotation of keys and certificates without disrupting communications, and provides a single root of trust across GKE clusters.
- Services in the mesh can access Google Cloud services using workload identity federation, acting with the authority of a Google service account when invoking Google Cloud APIs; this also lets a mesh installed in other cloud providers access Google Cloud APIs.
- Routing from the mesh to on-premises or another cloud: for example create Cloud Service Mesh services called `on-prem-service` and `other-cloud-service` and add hybrid connectivity network endpoint groups (NEGs) with endpoints `10.1.0.1:80` and `10.2.0.1:80`. Cloud Service Mesh sends traffic to its clients (mesh sidecar proxies alongside applications); a request to `on-prem-service` is inspected by the client and directed to the `10.2.0.1:80` endpoint.
- Advanced functionality such as weight-based traffic steering enables needs such as cloud migration; Cloud Service Mesh is a versatile, globally managed control plane for service meshes.

## Options / Props

| Pattern | Hybrid / multicloud building blocks named |
|---|---|
| Lift-and-shift | Dedicated Interconnect or Partner Interconnect (99.99% topologies); Cross-Cloud Interconnect; NCC with VPN, Interconnect, router appliance and VPC spokes; transit VPC with network virtual appliance |
| Hybrid services | NCC; Private Service Connect; VPC Service Controls; Google Cloud firewalls; network virtual appliances |
| Zero-trust distributed | Cloud Service Mesh; mTLS; east-west gateway with SNI routing; CA Service; Cloud HSM; workload identity federation; hybrid connectivity NEGs |

## Notes

- Source inconsistency: the source says you can create services "called on-prem-service and other-cloud-service and add hybrid connectivity network endpoint groups (NEGs) that have endpoints 10.1.0.1:80 and 10.2.0.1:80", listing the services and endpoints in the same order, but then says that a request to "the on-prem-service service" is directed "to the 10.2.0.1:80 endpoint". The source does not state which NEG belongs to which service. Do not copy the address pairing from this example: attach to each Cloud Service Mesh service the hybrid connectivity NEG whose endpoints are in the matching environment (the on-premises NEG to on-prem-service, the other-cloud NEG to other-cloud-service), and check that requests to each service reach that NEG. Cloud Service Mesh is covered by gcp-gke and hybrid connectivity NEGs by gcp-load-balancing.
- The table in Options / Props summarizes the source's prose; the source has no such table.
- Product setup belongs to `gcp-networking` (Interconnect, NCC, Cloud Router, Private Service Connect), `gcp-gke` (Cloud Service Mesh) and `gcp-security` (CA Service, Cloud HSM, VPC Service Controls).
- Source: https://docs.cloud.google.com/architecture/network-hybrid-multicloud (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [network-architecture.md](./network-architecture.md)
- [network-secure-intra-cloud-access.md](./network-secure-intra-cloud-access.md)
- [network-application-delivery.md](./network-application-delivery.md)
