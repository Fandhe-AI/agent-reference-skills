---
source: https://docs.cloud.google.com/vmware-engine/docs/best-practices-networking
---

# Networking best practices

Networking best practices for VMware Engine: preventing routing issues, choosing an internet access option, and service chaining with third-party virtual network appliances.

## Signature / Usage

The twin has no code. The command below, from the gcloud help, creates a network policy that enables the VMware Engine internet access service, one of the options compared below.

```bash
gcloud vmware network-policies create my-network-policy \
    --location=us-west2 --project=my-project \
    --vmware-engine-network=my-vmware-engine-network \
    --edge-services-cidr=192.168.0.0/26 --internet-access \
    --no-external-ip-access
```

### Prevent routing issues

Traffic within VMware Engine and to the internet is routed at Layer 3, except networks stretched from on-premises or from other private clouds.

- Configure the Cloud Router for the hybrid Cloud VPN or Cloud Interconnect connection with summary custom advertisements for VMware Engine ranges and ranges of other Google compute services (such as GKE and Compute Engine).
- Use contiguous IP address space for NSX segment subnets.
- Summarize NSX segment routes at tier-0: summarize NAT IPs rather than /32's if NAT is required, and summarize IPsec endpoint IPs (/32's) and DNS profile IPs (/32's).
- Enable NSX-T DHCP Relay depending on whether DHCP services reside in VMware Engine or elsewhere.
- When redistributing tier-0 static routes into BGP, apply a route map to prevent 0/0 from being redistributed.

### Service chaining behind a tier-1 gateway

A third-party appliance is the default gateway for several networks; it inspects traffic between them and traffic entering and exiting the environment. Configure static routes on tier-1 pointing to the appliance VM, and on tier-0 redistribute tier-1 static routes into BGP. VMware guest workloads are limited to 10 virtual NICs for guest inter-VLAN routing; to connect more than 10 VLANs use VLAN tagging to the ISV, and size the ISV guest VMs to distribute traffic between multiple appliance sets.

### Service chaining behind a tier-0 gateway

A tier-0 gateway is the default gateway for the appliance, with one or more tier-1 gateways behind it. Configure a default static route on each tier-1 gateway pointing to the NGFW, configure static routes to reach workload segments on tier-0 with the NGFW as next hop, and redistribute them into BGP with a route map that prevents 0/0 from being redistributed. This allows large-scale segment-to-segment communication without Layer 7 inspection.

## Options / Props

### Internet access options

| Internet access option | Advantages | Disadvantages |
|---|---|---|
| VMware Engine internet and public IP service | No additional charges (included in the service cost); easy to set up; SLA backed | Fixed configuration; no BYOIP; limited quota and bandwidth (more suitable for PoC or small deployments); no visibility into ingress/egress metrics; mutually exclusive with the other two options; needs third-party appliances for advanced traffic management (L7 firewall inspection, complex load balancing); no Application Level Gateway (ALG) |
| Data transfer through the customer's VPC internet edge | Scalable configuration; BYOIP; full visibility and monitoring; can be combined with L7 inspection, advanced load balancing and third-party products; integrates with Google-native load balancers, Cloud Service Mesh and Google Cloud Armor (DDoS protection) | Incurs data transfer and public IP costs; more complex configuration; no SLA for the combined service |
| Data transfer through on-premises connections | Uses existing configurations; centralizes security and load balancing on-premises; no added Google Cloud costs except Cloud Interconnect data transfer charges | Allows the least amount of changes; limited global support; might lead to split internet services for some workloads |

## Notes

- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/vmware/network-policies/create (gcloud 593.0.0 help). `--internet-access` enables outbound internet for VMware workloads; the help says `--edge-services-cidr` must be an RFC 1918 CIDR block with a `/26` prefix and that only one network policy applies to a VMware Engine network per region. If `--external-ip-access` is not provided, access through external IP addresses is disabled; enabling it requires `--internet-access`.
- The internet and public IP option exposes workloads to the internet; the source does not add controls beyond choosing among the options above.
- The source also shows diagrams of both service-chaining topologies.
- Cloud Router, Cloud VPN, Cloud Interconnect and VPC are covered by `gcp-networking`; Cloud Load Balancing and Cloud Service Mesh routing by `gcp-load-balancing`; Cloud Armor by `gcp-security`. Internet access for workload VMs is detailed in the networking category of this skill.
- Source: https://docs.cloud.google.com/vmware-engine/docs/best-practices-networking (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [best-practices-compute.md](./best-practices-compute.md)
- [best-practices-migration.md](./best-practices-migration.md)
- [best-practices-costs.md](./best-practices-costs.md)
