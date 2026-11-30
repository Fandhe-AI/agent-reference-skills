---
source: https://docs.cloud.google.com/vmware-engine/docs/overview
---

# Google Cloud VMware Engine overview and private clouds

Google Cloud VMware Engine is a fully managed service that runs the VMware platform (vSphere, vCenter, vSAN, NSX, HCX and corresponding tools) directly on Google Cloud bare metal infrastructure. Google manages the infrastructure and the networking and management services. A private cloud is an isolated VMware stack (ESXi hosts, vCenter Server, vSAN, NSX, HCX) built from dedicated bare metal nodes, which are the basic unit of consumption.

## Signature / Usage

### Create a private cloud

Command shape for a standard private cloud (a stretched private cloud is covered in `high-availability.md`):

```bash
gcloud vmware private-clouds create my-private-cloud \
  --location=us-west2-a --project=my-project \
  --cluster=my-management-cluster \
  --node-type-config=type=standard-72,count=3 \
  --management-range=192.168.0.0/24 \
  --vmware-engine-network=my-network
```

### Features

- Google operates the underlying infrastructure: VMware platform deployments and upgrades, management plane backups, health and capacity monitoring, alerting, troubleshooting and remediation. Failed hardware is automatically replaced.
- Edge-type networking services (VPN, public IP, internet gateways) run on Google Cloud and use Google Cloud security features, including DDoS protection. Infrastructure is fully dedicated and physically isolated from other customers.
- High-speed, low-latency connectivity to the rest of Google Cloud and to on-premises, plus the underlay networking VMware requires (L2/L3 services, firewall rule management).
- On-demand self-service provisioning, with capacity added or removed on demand or reserved; pay-as-you-grow; vSAN deduplication and compression.

### Use cases

- Retire or migrate data centers.
- Expand capacity on demand (development environments, seasonal bursts).
- Disaster recovery and virtual desktops in Google Cloud.
- High-performance applications and databases (Oracle, Microsoft SQL Server, middleware, high-performance NoSQL).
- Unify DevOps across VMware and Google Cloud (identities, access control, logging, monitoring).

### Private cloud environment

- You manage private clouds through the Google Cloud console. Each private cloud has its own vCenter Server in its own management domain, and all nodes of a private cloud reside in the same region.
- Clusters of ESXi hosts use vSphere High Availability (HA) and are sized to have at least one spare node. vSAN provides redundant primary storage and needs at least three nodes to protect against a single failure.
- On-premises connections: Cloud VPN, Cloud Interconnect, point-to-site VPN.

### Single-node private clouds

For pilot testing and proofs of concept, a private cloud can contain a single node and cluster in any region where VMware Engine is available. All VMware Engine features are available, with limits due to cluster size. Common uses: proof of concept, disaster recovery testing, application upgrade testing. Single-node private clouds are allowed without a time limit but are not eligible for SLA coverage. Expanding to at least 3 nodes upgrades one to a standard private cloud without disturbing VMs or vCenter access; vSAN data replication starts after the nodes are added.

For a single-node private cloud the default vSAN storage policy uses FTT=0. On expansion the default policy changes to FTT=1 for 3-4 node private clouds and FTT=2 for private clouds with at least 5 nodes. Single-node private clouds are not upgraded with new software: delete and recreate them to get the latest software and security updates.

### Custom core counts

Some licensing agreements charge by CPU cores on the physical node or cluster. Whenever you create a new cluster you can reduce the number of available cores for each node (initial cluster and any other cluster). Nodes added later, including replacements of failed nodes, use the same core count. Confirm in your contract how cores are counted (physically present or made available by BIOS). Reducing cores doesn't affect node pricing.

## Options / Props

### Node types (key types; all types and regions in `node-types.md`)

| Node type | vCPUs/Node | Memory/Node (GiB) | Storage/Node (TB, raw, excluding cache) |
| --- | --- | --- | --- |
| ve1-standard-72 | 72 | 768 | 19.2 |
| ve1-standard-so | - | - | 19.2 |
| ve2-standard-128 (select regions) | 128 | 2048 | 25.5 |

### Node limits (private clouds that meet SLA requirements)

| Resource | Limit |
| --- | --- |
| Minimum number of nodes to create a private cloud (first cluster) | 3 |
| Minimum number of nodes to create a cluster | 3 |
| Maximum number of nodes per cluster | 32 |
| Maximum number of nodes per private cloud | 128 |
| Maximum number of clusters per private cloud | 32 |

### Private cloud and cluster limitations

| Topic | Limitation |
| --- | --- |
| Mixed node types | A private cloud can combine `ve1` and `ve2` nodes. |
| Cluster node type | All nodes in a cluster must be of the same node type (only `ve1-standard-72` or only `ve2-standard-128`, not both). |
| Storage-only nodes | Within a cluster, storage-only nodes can be mixed with compute nodes of the same node family (for example `ve2-standard-128` with `ve2-standard-so`). |
| New cluster of a different node family | Contact Cloud Customer Care. |

### Single-node private cloud limitations

| Limitation |
| --- |
| Features or operations that require more than 1 node don't work (for example vSphere DRS or HA). |
| Default vSAN storage policy uses FTT=0, so node failure results in data loss. |
| You can't add a single-node cluster to an existing private cloud. |
| An existing private cloud can't be converted to a single-node private cloud. |
| Node adjustments by autoscale policies aren't supported. |
| VMware stack upgrades involve downtime. |
| VMware Engine doesn't encrypt data on vSAN on a single-node private cloud by default. |
| A private cloud must contain at least 3 nodes and complete vSAN data replication to be eligible for SLA coverage. |
| You can't adjust the number of cores per node. |

### Custom core count limitations

| Limitation |
| --- |
| All nodes added to the cluster after initial creation also use the custom core count. |
| The number of cores per node can't be changed after cluster creation; delete the cluster and create a new one. |
| The number of cores per node must be a multiple of 4 with a minimum of 8 (for example 8, 12, or 16). |
| Custom core counts aren't available for single-node private clouds. |

### Oracle workloads (third-party solution support)

Google Cloud VMware Engine runs VMware vSphere, vCenter, vSAN and NSX on Google-provided hardware. Oracle supports Oracle products on VMware virtualized environments, and Google Cloud support extends that to VMware Engine customers. You remain fully responsible for Oracle licensing and technical support compliance. The source has no commands: Oracle support, certification and licensing are confirmed through My Oracle Support, the Oracle compatibility matrix, the VMware Compatibility Guide and the VMware Oracle Support Policy, not through VMware Engine.

| Topic | What the source says |
|---|---|
| Oracle support | My Oracle Support note 249212.1: Oracle customers with an active support contract and supported versions of Oracle products receive Oracle assistance when running them on VMware virtualized environments. |
| Compatibility matrix | The Oracle support portal compatibility matrix lists Oracle products certified by operating system support; Oracle also certifies its own operating systems for the VMware ESXi hypervisor used in VMware Engine. |
| Guest OS | vSphere is fully compatible with Oracle Linux, SUSE Linux, Red Hat Linux, Windows Server and other operating systems certified for Oracle products (VMware Compatibility Guide for Guest OS). |
| VMware | VMware supports Oracle database technical issues on vSphere (VMware Oracle Support Policy). |
| Google | Google is committed to working with VMware and Oracle to support Oracle workloads running in VMware Engine. |

## Notes

- Source: https://docs.cloud.google.com/vmware-engine/docs/overview (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/vmware-engine/docs/concepts-private-cloud (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/vmware-engine/docs/concepts-third-party-solutions (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0), for "Oracle workloads (third-party solution support)". The source links to "get VMware Engine support": https://docs.cloud.google.com/vmware-engine/docs/getting-support
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/vmware/private-clouds/create (gcloud 593.0.0 help). The gcloud help writes the node type ID as `standard-72`; the node type tables above use `ve1-standard-72`.
- Source inconsistency: this page's source says the maximum number of clusters per private cloud is 32, while `vmware-components.md` (source: VMware components page) says 21 for standard private clouds.
- Source inconsistency: the private cloud concepts page says "VMware Engine permits single-node private clouds without a time limit."; the single node private cloud page (https://docs.cloud.google.com/vmware-engine/docs/private-clouds/howto-create-single-node-private-cloud) says "To create a single node private cloud, which expires after 60 days", and the Discovery document (`vmwareengine` v1, `PrivateCloud.type` = `TIME_LIMITED`) describes a "Time limited private cloud" that "Will be deleted after defined period of time". See `create-single-node-private-cloud.md` in the vmware-engine-private-clouds category.
- Creating a private cloud provisions billed bare metal nodes: try the command in a disposable project and delete the private cloud afterwards.
- Ownership of the pieces VMware Engine does not run for you is in `security.md` (shared responsibility). For Oracle workloads, licensing and Oracle technical support compliance are the customer's responsibility.
- Distance: Oracle Database@Google Cloud and Bare Metal Solution are in `gcp-compute`.

## Related

- [node-types.md](./node-types.md)
- [vmware-components.md](./vmware-components.md)
- [high-availability.md](./high-availability.md)
- [vlans-subnets.md](./vlans-subnets.md)
