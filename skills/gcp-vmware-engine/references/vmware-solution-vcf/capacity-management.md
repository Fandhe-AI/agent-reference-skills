---
source: https://docs.cloud.google.com/vmware-engine/docs/vmware-solution/capacity-management
---

# Bare-metal nodes, clusters, placement policies, and node capacity

In VMware solution, nodes are dedicated bare-metal Compute Engine instances running ESXi, clusters are logical groupings of nodes managed by vCenter Server and orchestrated through VCF, and spread placement policies with availability domains map to vSAN fault domains. This page also covers adding nodes to and decommissioning nodes from a cluster.

## Signature / Usage

### Egress rule for VPC Service Controls

If the target project is in a service perimeter, add this egress rule before adding nodes so Compute Engine can use the Google-provided ESXi images in the `smve-prod-public-images` project (`projects/999037279871`).

```yaml
- egressFrom:
    identityType: ANY_IDENTITY
  egressTo:
    operations:
    - serviceName: compute.googleapis.com
      methodSelectors:
      - method: "*"
    resources:
    - projects/999037279871
```

### Add nodes to an existing cluster

1. In the console, go to **VMware Engine** > **Self-managed** > **Baremetal nodes** and click **Add Nodes**.
2. Specify the resource name prefix and domain name suffix, the region and zone matching the cluster, the placement policy associated with the target cluster, the machine type, and the number of nodes.
3. Review node name, hostname, and availability domain; choose Ephemeral (Automatic), Ephemeral (Custom), or Reserved internal IPv4; keep **Enable delete protection** selected.
4. Select the VPC network, the primary subnet and the network endpoint group of the existing cluster, and the subnets and NEGs for the vSAN, vMotion, and NSX Tunnel Endpoint dynamic NICs; click **Deploy**.
5. After provisioning: create forward and reverse (PTR) DNS records (re-run `vcf_cloud_dns_sync.py` with `--sync-all` if you use it), run the prepare nodes toolkit to reset the ESXi `root` password and initialize ESXi and NICs, then commission the hosts in SDDC Manager and add them to the cluster or workload domain.

### Decommission and delete nodes

1. Decommission the ESXi host in VMware SDDC Manager and vCenter Server.
2. In Compute Engine **VM instances**, find the node, open it, click **Edit**, clear **Enable deletion protection**, and **Save**.
3. Select the decommissioned instances and click **Delete**.

## Options / Props

### Supported machine type

| Machine type | vCPUs (physical cores) | Memory (GiB) | Local NVMe SSD storage (TiB) | Network bandwidth |
|---|---|---|---|---|
| `z3-highmem-192-highlssd-metal` | 192 (96) | 1,536 | 70.31 | 200 Gbps |

### Regional quota per bare-metal node

Add the resources of all existing clusters in the region to these incremental values before comparing against project quota.

| Quota metric | Resources required per bare-metal node | Resources required for a 3-node cluster |
|---|---|---|
| `compute.googleapis.com/cpus_per_vm_family` for `Z3` | 192 vCPUs | 3 × 192 = 576 vCPUs |
| `compute.googleapis.com/local_ssd_total_storage_per_vm_family` for `Z3` | 72 TB | 3 × 72 TB = 216 TB |
| `compute.googleapis.com/hyperdisk_balanced_total_storage` | 128 GB | 3 × 128 GB = 384 GB |
| `compute.googleapis.com/resource_policies` | 0 when adding nodes to an existing cluster | 1 spread placement policy per cluster |
| `compute.googleapis.com/regional_backend_services_protocol_forwarding_fast_ha` | 0 when adding nodes or clusters without new appliances | 1 per new VCF management appliance VIP or NSX Edge endpoint |

### Node and cluster requirements

| Item | Requirement |
|---|---|
| Minimum nodes | A high availability (HA) VCF deployment or cluster requires at least four bare-metal nodes. |
| Machine type | Use a homogeneous machine type (`z3-highmem-192-highlssd-metal`) in a cluster. |
| NEG membership | All nodes of a vSphere cluster in one zone must belong to the same network endpoint group. |
| Internal IP | Each node needs an IPv4 address on `nic0` (`vmk0`) and on the dynamic NICs for `vSAN`, `vMotion`, and `NSX-TEP`: Ephemeral (Automatic), Ephemeral (Custom), or Reserved. |
| Labels and tags | Default label `gcve-node:true` and network tag `mm-gcve-node` must not be modified or deleted; extra labels and tags are allowed. |
| Deletion protection | Enabled by default on every node. |

### Placement policies and availability domains

| Item | Rule |
|---|---|
| Availability domains per spread policy | Between 1 and 8; configure 5 to 8 to allow growth and RAID-5 or RAID-6 erasure coding. |
| One policy per cluster | Create a dedicated spread placement policy for each vSphere cluster in a zone; nodes of one policy must belong to only one vSphere or VCF cluster. |
| Assignment | Assign the availability domain when the node is created and spread nodes evenly. |
| vSAN fault domain name | Use the node's availability domain number (`1` through `8`). |

## Notes

- Warning: data on local SSDs is transient. If you stop and restart or delete a node, Google Cloud erases all data on its local SSDs; maintain vSAN redundancy across availability domains and evacuate data in vCenter Server first. Changing a node's availability domain after creation requires stopping and restarting the instance, which erases local NVMe data.
- Decommission hosts in VCF before you delete an instance: deleting a node from Google Cloud without decommissioning it causes orphaned host records and potential cluster instability, and deleting a node permanently deletes the instance and its local SSD data. Try the add and delete steps in a disposable project first.
- Sharing nodes of one placement policy across clusters risks misaligned fault domain mappings and compromises vSAN data redundancy.
- Scale in by decommissioning hosts in SDDC Manager and vCenter Server before deleting the Compute Engine nodes. Scaling is a two-step flow: cloud resource provisioning (console, Terraform, or Compute Engine API), then VMware orchestration (toolkit and SDDC Manager).
- Compared with the Google Cloud-managed service, cluster nodes connect directly to the VPC for Layer 2 and Layer 3 traffic without private services access (PSA) peering, and use your own VCF licenses (BYOL).
- The VPC Service Controls egress rule above allows any identity to call all `compute.googleapis.com` methods toward project `999037279871` (`method: "*"`, `identityType: ANY_IDENTITY`). If the project isn't in a perimeter, no action is required; if the organization enforces `constraints/compute.trustedImageProjects`, allow `projects/smve-prod-public-images`.
- Prerequisites also include `Compute Admin` (`roles/compute.admin`) and, with Cloud DNS, `DNS Administrator` (`roles/dns.admin`), quota in the target region and zone, and Layer 2 allowlisting (see node-networking.md). The source also shows the Console steps in full.
- Source: https://docs.cloud.google.com/vmware-engine/docs/vmware-solution/capacity-management (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/vmware-engine/docs/vmware-solution/concepts-nodes (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/vmware-engine/docs/vmware-solution/concepts-clusters (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/vmware-engine/docs/vmware-solution/concepts-placement-policies (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Distance: `gcp-compute` holds Compute Engine placement policies and instances; `gcp-security` holds VPC Service Controls.

## Related

- [deploy.md](./deploy.md)
- [architecture.md](./architecture.md)
- [overview.md](./overview.md)
