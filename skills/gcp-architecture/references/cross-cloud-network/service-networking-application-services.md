---
source: https://docs.cloud.google.com/architecture/ccn-distributed-apps-design/service-networking
---

# Cross-Cloud Network service networking: defining and privately accessing application services

First part of the "Service networking for distributed applications in Cross-Cloud Network" guide: deciding whether the application is regional or global, defining application services (own or third-party), choosing the scope and load balancer type, serverless backends, and the methods for accessing services privately.

## Signature / Usage

### Decisions and steps

The guide covers these decisions: create the service yourself or consume a third-party service; global or regional availability; consumed from on-premises, other clouds, or neither; access through a shared services VPC or endpoints distributed through all relevant application VPCs.

Steps: (1) decide if the application is global or regional; (2) choose third-party managed services or create and publish your own; (3) set up private access to the service endpoints in shared or dedicated mode; (4) assemble the services into applications matching a global or regional archetype.

Developers define the service networking layer; administrators have already designed the connectivity layer. Constraints from limited cross-VPC transitivity are described where they affect design decisions. "We recommend you read through the entire document once before following the steps."

### Decide whether your application is regional or global

- Regional resiliency: spread loads across the zones of a region. Global resiliency: spread loads across regions.
- Factors: the availability requirements of the application, the location where the application is consumed, and cost.
- Supported archetypes: the multi-regional deployment archetype and the global deployment archetype.
- In a cross-cloud distributed application different services can be delivered from different CSPs or private data centers. "To help ensure a consistent resiliency structure, put services hosted in different CSPs into CSP data centers that are geographically near each other."

### Define and access application services

- Use existing third-party managed services, create and host your own services, or a combination.

#### Use existing third-party managed services

- Decide which third-party managed services you can use for your application; determine which are regional or global and which private access options each supports. Then decide which services you need to create.

#### Create and access application services

- A service is hosted by one or more workload instances accessed as a single endpoint or group of endpoints. A workload instance can be a Compute Engine VM, a GKE cluster, or another backend that runs code, organized as backends associated with a load balancer.
- A frontend load balancer achieves load distribution and automates failovers. With managed instance groups (MIGs) you can autoscale the endpoints behind the load balancer. Depending on the service, the load balancer can also provide authentication, TLS termination and other connection-specific services.

### Determine the scope of the service: regional or global

- A regional software service can be designed for synchronization within a regional latency budget; a global service can support synchronous failovers across nodes distributed across regions.
- If your service requires synchronization among instances to support failover, consider latency between regions; you might have to rely on regional services with redundancy in the same or nearby regions for low-latency synchronization.
- Cloud Load Balancing supports endpoints in a single region or distributed across regions, so a global customer-facing layer can talk to global, regional or hybrid service layers. Choose service deployments so that dynamic network failover (or load balancing across regions) aligns with the resiliency state and capabilities of the application logic.
- Global service from regional load balancers: a global backend is a collection of regional backends accessed by one or more load balancers; the frontend of each load balancer is regional; load balancers primarily distribute traffic within their region but can balance to other regions when local resources are unavailable; a set of regional frontends, each reachable from other regions (global access) and able to reach backends in other regions, forms an aggregate global service. To assemble a global application stack, use DNS routing and health checks for cross-regional failover of the frontends.
- The same pattern applies to published services with global failover. Cross-regional failover of the service "must be implemented both in the service application logic and in the load balancing design of the service producer"; adding global failover in the consumer environment gives resilience to regional failures in the consumer load balancing infrastructure.
- Load balancer choice by traffic type:
  - Use an Application Load Balancer for HTTP(S) traffic.
  - Use a proxy Network Load Balancer for non-HTTP(S) TCP traffic (also supports TLS offload).
  - Use a passthrough Network Load Balancer to preserve the client source IP address in the header, or to support additional protocols like UDP, ESP and ICMP.
  - See "Choose a load balancer" (https://docs.cloud.google.com/load-balancing/docs/choosing-load-balancer).

### Services with serverless backends

- A serverless backend in the producer environment can be organized in a Serverless NEG as a backend to a load balancer.
- Publish it with Private Service Connect by creating a service attachment associated with the frontend of the producer load balancer; consume it through Private Service Connect endpoints or backends.
- If the service requires producer-initiated connections, use a Serverless VPC Access connector so Cloud Run, App Engine standard and Cloud Run functions environments can send packets to internal IPv4 addresses of resources in a VPC network (and to other networks connected to the selected VPC network).

### Methods for accessing services privately

Service types: Google public APIs; Google serverless APIs; published managed services from Google; published managed services from vendors and peers; your published services. Depending on how you allocate services you can use one or more private access options. The guide assumes all interaction between services is private; how two external services interact directly is out of scope. The organization that assembles, publishes and manages a service is the service producer; you and your application are the service consumer.

- Some managed services are published exclusively using private services access. The designs in the connectivity guide accommodate services published with private services access and Private Service Connect.
- "We recommend using Private Service Connect to connect to managed services whenever possible."
- Two Private Service Connect types: endpoints and backends.
  - Services published as **endpoints** can be consumed directly by other workloads and rely on the authentication and resiliency provisioned by the producer. A Private Service Connect endpoint is deployed in the consumer VPC, making the producer service available to VMs and GKE nodes; consumer and producer networks must be deployed in the same region. Endpoints are regional resources reachable from other regions because of global access.
  - **Backends** use a load balancer configured with Private Service Connect network endpoint group (NEG) backends. They enable: customer-owned domains and certificates in front of managed services; consumer-controlled failover between managed services in different regions; centralized security configuration and access control for managed services. Use backends if you want additional control over service authentication and resiliency. No further networking configuration is required; data is carried over Google's SDN fabric.
- Most services are designed for consumer-initiated connections. When services need to initiate connections from the producer, use Private Service Connect interfaces.
- Transitivity is a key consideration for private services access and Private Service Connect:
  - Private Service Connect consumer access points are reachable over Network Connectivity Center.
  - Published services are "not reachable across a VPC Network Peering connection" for either Private Service Connect or private services access consumer access points.
  - Without inter-VPC transitivity for all consumer access points, the location of the service access subnet or endpoints in the VPC topology dictates whether you design for shared or dedicated service deployment.
  - HA VPN and customer managed proxies provide ways to allow inter-VPC transitive communication.
  - Private Service Connect endpoints aren't reachable over VPC Network Peering; if you need that, deploy an internal load balancer with a Private Service Connect NEG as a backend.
- Google APIs can be accessed privately with Private Service Connect endpoints and backends. Endpoints are generally recommended because the Google API producer provides resiliency and certificate based authentication. Create a Private Service Connect endpoint in every VPC where the service must be accessed. Because the consumer IP address is a private global IP address, a single DNS mapping per service is required even with endpoint instances in multiple VPCs.

## Options / Props

### Load balancer by traffic type

| Traffic | Load balancer |
|---|---|
| HTTP(S) | Application Load Balancer |
| Non-HTTP(S) TCP (with TLS offload support) | Proxy Network Load Balancer |
| Preserve client source IP in the header; UDP, ESP, ICMP | Passthrough Network Load Balancer |

### Private Service Connect consumption types

| Type | Consumer controls | Notes |
|---|---|---|
| Endpoint | Relies on the authentication and resiliency provisioned by the producer | Same region for consumer and producer; reachable cross-region via global access; not reachable over VPC Network Peering; reachable across NCC spoke VPCs |
| Backend (load balancer + PSC NEG) | Domains and certificates, failover between regions, centralized security and access control | Can be used to give reachability over VPC Network Peering via an internal load balancer |
| Interface | — | Use when services need to initiate connections from the producer |

## Notes

- The tables in Options / Props summarize the source's prose; the source has no such tables.
- Source: https://docs.cloud.google.com/architecture/ccn-distributed-apps-design/service-networking (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Product setup of Private Service Connect and private services access belongs to the `gcp-networking` skill; load balancer, NEG and URL map setup belongs to `gcp-load-balancing`; Cloud Run belongs to `gcp-run`.

## Related

- [service-networking-consumption-and-stacks.md](./service-networking-consumption-and-stacks.md)
- [connectivity-internal-dns.md](./connectivity-internal-dns.md)
- [ccn-distributed-apps-design.md](./ccn-distributed-apps-design.md)
