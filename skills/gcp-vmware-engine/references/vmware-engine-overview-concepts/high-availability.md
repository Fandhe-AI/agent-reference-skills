---
source: https://docs.cloud.google.com/vmware-engine/docs/concepts-high-availability-vmware
---

# Availability, redundancy and stretched private clouds

VMware Engine combines its own features (fast replacement of failed nodes, redundant hardware, placement groups), VMware vSphere HA / vSAN, and Google Cloud features to protect applications. A stretched private cloud spreads a private cloud across two data zones and a witness zone in one region to survive a zone failure.

## Signature / Usage

### Create a stretched private cloud

```bash
gcloud vmware private-clouds create my-private-cloud \
  --project=sample-project --location=us-west2 \
  --cluster=my-management-cluster \
  --node-type-config=type=standard-72,count=6 \
  --management-range=192.168.0.0/24 \
  --vmware-engine-network=my-network --type=STRETCHED \
  --preferred-zone=projects/sample-project/locations/us-west2-a \
  --secondary-zone=projects/sample-project/locations/us-west2-b
```

### Availability features

- **Fast replacement of a failed node:** VMware Engine continuously monitors clusters. On an ESXi node failure it adds a new ESXi host from its pool of ready nodes and removes the failed node, restoring spare capacity for vSAN and vSphere HA resiliency.
- **VMware Engine zones:** a logical collection of VMware resources mapped to a Google Cloud zone; zones can be physically co-located and affected by zonal failures. To survive a zone failure, distribute redundant resources across zones with multiple private clouds or a stretched private cloud.
- **Redundant networking services:** Google networking services for the private cloud (firewall, public IP addresses, internet, Dedicated Interconnect, Partner Interconnect, Cloud VPN) are highly available and support the SLA.
- **Dedicated Interconnect locations:** a zone's communication with Google Cloud or a Dedicated Interconnect location relies on the Interconnect service for non-critical applications (Cloud Dedicated and Partner Interconnect SLA).

### Stretched private cloud operation

- A stretched private cloud is stretched across two data zones and a witness zone in the same Google Cloud region. All clusters, including the primary cluster, are stretched clusters across the same two data zones, sharing one witness zone; each cluster has its own data nodes in each data zone and a witness node.
- "Stretched" qualifies as any two zones in a Google Cloud region more than 10 km geodesic distance apart with less than 5 msec RTT latency between them.
- The witness node is managed by VMware Engine and runs on a Compute Engine instance running ESXi in nested mode; you don't specify a witness zone or manage its lifecycle. The three zones are independent failure domains, and a stretched cluster survives a complete failure of any single zone.
- Nodes are equal in each data zone (3+3, 4+4; 4+3 is not allowed). Only an identical number of nodes per zone can be added or removed (for example add two nodes to each zone).
- vSAN data encryption at rest is enabled by default in all stretched clusters, using a Google key provider (Cloud KMS, highly available across two zones) by default; you can use an external third-party KMS server deployed as an HA pair across the two zones.
- Management VMs run on the first stretched cluster ('cluster 0'), affixed to the primary site with affinity rules, with Site Disaster tolerance=1 (one site failure), FTT=1 for a six-node stretched 'cluster 0' and FTT=2 for a stretched 'cluster 0' of 10 or more nodes. The default storage policy for workload VMs follows the same policy; each stretched cluster can use different storage policies for workload VMs.

## Options / Props

### Failure scenarios

| Failure scenario | Application protected? | VMware Engine HA feature | VMware HA feature | Google Cloud feature |
| --- | --- | --- | --- | --- |
| Disk failure | Yes | Fast replacement of failed node | vSAN default storage policy | N/A |
| Fan failure | Yes | Redundant fans, fast replacement of failed node | N/A | N/A |
| NIC failure | Yes | Redundant NIC, fast replacement of failed node | N/A | N/A |
| Host power failure | Yes | Redundant power supply | N/A | N/A |
| ESXi host failure | Yes | Fast replacement of failed node | VMware vSphere High Availability | N/A |
| VM failure | Yes | N/A | VMware vSphere High Availability | Load balancer for stateless VMware VMs |
| Leaf switch port failure | Yes | Redundant NIC | N/A | N/A |
| Leaf switch failure | Yes | Redundant leaf switches | N/A | N/A |
| Rack failure | Yes | Placement groups | N/A | N/A |
| Network connectivity to on-premises | Yes | Redundant networking services | N/A | Redundant Dedicated Interconnect and Partner Interconnect circuits |
| Network connectivity | Yes | N/A | N/A | Redundant Dedicated Interconnect and Partner Interconnect circuits |
| Regional failure | Yes | N/A | N/A | Hosting regions |

### VMware Engine zone to Google Cloud zone mapping (exceptions when zone separation is enabled)

| VMware Engine zone | Google Cloud zone |
| --- | --- |
| australia-southeast1-a | australia-southeast1-b |
| australia-southeast1-b | australia-southeast1-c |
| europe-west2-a | europe-west2-c |
| europe-west2-b | europe-west2-a |
| europe-west3-a | europe-west3-b |
| europe-west3-b | europe-west3-a |
| us-east4-a | us-east4-b |
| us-east4-b | us-east4-a |

Other VMware Engine zones map to the same Google Cloud zones.

### Dedicated Interconnect locations per VMware Engine zone

| VMware Engine zone | Dedicated Interconnect locations |
| --- | --- |
| asia-northeast1-a | AT Tokyo CC2 (nrt-zone1-738, nrt-zone2-738) |
| asia-south1-a | Equinix MB1 - Mumbai (GPX Mumbai 1) (bom-zone1-2310, bom-zone2-2310) |
| asia-south2-a | Sify Greenfort - Noida (del-zone1-2411, del-zone2-2411) |
| australia-southeast1-a | NEXTDC S1 (syd-zone1-1660, syd-zone2-1660) |
| europe-west12-a | Telecom Italia Cebrosa Campus (trn-zone1-99032, trn-zone2-99032) |
| europe-west2-a | Equinix London Slough (LD5) (lhr-zone1-832, lhr-zone2-832); Equinix London Slough (LD6) (lhr-zone1-2262, lhr-zone2-2262) |
| europe-west3-a | Digital Realty Frankfurt FRA1-16 (fra-zone1-58, fra-zone2-58) |
| europe-west3-b | e-shelter Frankfurt (FRA1) (fra-zone1-277, fra-zone2-277) |
| europe-west6-a | greenDatacenter Lupfig (zrh-zone1-1086, zrh-zone2-1086) |
| europe-west8-a | Telecom Italia Sparkle Milano Data Center (mil-zone1-99013, mil-zone2-99013) |
| northamerica-northeast1-a | Cologix MTL10-H (yul-zone1-99002, yul-zone2-99002) |
| northamerica-northeast2-a | Equinix Toronto (TR2) (yyz-zone1-2206, yyz-zone2-2206) |
| southamerica-east1-a | Ascenty - Sao Paulo 2 (gru-zone1-7580, gru-zone2-7580) |
| southamerica-west1-a | GTD Panamericana (scl-zone2-99014, scl-zone2-99014) |
| us-east4-a | Equinix DC1-DC15, DC21 - Ashburn (iad-zone1-1, iad-zone2-1) |
| us-west2-a | Digital Realty LAX (600 West 7th) (lax-zone1-403, lax-zone2-403); CoreSite - LA1 - One Wilshire (lax-zone1-19, lax-zone2-19) |

### Stretched private cloud limits

| Item | Value |
| --- | --- |
| Minimum data nodes per stretched cluster | 6 (3+3) |
| Maximum data nodes per stretched cluster | 32 (16+16) |
| Regions with Stretched private clouds | Listed in `node-types.md` (Private cloud types column) |

## Notes

- Source: https://docs.cloud.google.com/vmware-engine/docs/concepts-high-availability-vmware (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/vmware-engine/docs/concepts-stretched-private-cloud (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/vmware/private-clouds/create (gcloud 593.0.0 help). The help writes the node type ID as `standard-72`; the node type tables in `node-types.md` use `ve1-standard-72`.
- Once a stretched private cloud is created it can't be converted back to a standard private cloud, and an existing private cloud can't be converted to a stretched private cloud.
- Source inconsistency: the stretched private cloud page says a stretched cluster has a maximum of 32 (16+16) data nodes, while `vmware-components.md` (source: VMware components page) says the maximum number of nodes per stretched cluster is 30.
- The source's Interconnect table for `southamerica-west1-a` lists `scl-zone2-99014` twice (no `scl-zone1-...` entry); copied as written.
- A stretched private cloud uses at least six billed nodes: try it in a disposable project first.
- Distance: Cloud Interconnect and Cloud VPN themselves are in `gcp-networking`.

## Related

- [overview.md](./overview.md)
- [node-types.md](./node-types.md)
- [maintenance-updates.md](./maintenance-updates.md)
