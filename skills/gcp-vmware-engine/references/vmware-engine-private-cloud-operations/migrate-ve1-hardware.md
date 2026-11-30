---
source: https://docs.cloud.google.com/vmware-engine/docs/howto-migrate-ve1-hardware
---

# Migrate workloads from retiring ve1 hardware

Migrate VMware Engine workloads from retiring `ve1` hardware to supported `ve1` or `ve2` hardware, either by adding new hardware clusters to an existing private cloud (Option 1, a mixed-node private cloud) or by deploying a new private cloud on new hardware (Option 2). Google Cloud is retiring first-generation `ve1` hardware on a rolling basis as the physical infrastructure reaches the end of its useful life, in batches by placement group across service regions. Targeted End-of-Life (EoL) notifications begin rolling out in Q1 2026, and the first batches of `ve1` hardware reach end-of-life by Q1 2027. Complete the migration before your clusters reach their EoL dates to keep service continuity and SLA coverage.

## Signature / Usage

### Migrate the management VMs (Option 1, when the retiring cluster is the primary cluster)

```bash
gcloud vmware private-clouds migrate-management-vms \
    my-private-cloud --cluster=my-cluster --location=us-west1-a \
    --project=my-project
```

### Migrate workload VMs (Option 1)

In the vSphere Client, right-click the VM, select **Migrate**, select **Change both compute resource and storage**, and choose the new cluster and destination datastores (vMotion plus Storage vMotion).

## Options / Props

### Quota request description (both options)

| Property to write in the description |
|---|
| `"ve1 hardware end of life"` |
| `"Retiring PC Name(s): [YOUR_PC_NAME(S)]"` |
| `"Retiring Cluster Name(s): [YOUR_CLUSTER_NAME(S)]"` |
| `"New PC Name: [YOUR_NEW_PC_NAME]"` (Option 2 only) |

### Migration options

| Feature | Option 1: Mixed-node (hybrid) private cloud | Option 2: New private cloud deployment |
|---|---|---|
| Description | Add target hardware family clusters directly to the existing private cloud | Deploy a completely new private cloud on target hardware |
| Management IP range | Requires sufficient free CIDR space in the existing private cloud for the added cluster (minimum of three nodes); insufficient space blocks Option 1 | Flexible; uses a new management IP address range |
| Networking and DNS impact | Minimal; preserves current networks, subnets and management interfaces | High; new network topologies, DNS and access coordinates |
| Migration workflow | Standard live vMotion and Storage vMotion | Broad-scale migrations using VMware HCX |
| Creation method | Requested through a Cloud Customer Care ticket (you can't add clusters to hybrid private clouds yourself) | Fully self-service (Console, REST API, Google Cloud CLI or Terraform) |

### Requirements and blockers

| Item | Detail |
|---|---|
| Migration window | Google supports your migration for a maximum of 60 days after Cloud Customer Care or you provision the target cluster; decommission the retired hardware within this period. Beyond 60 days you must bring your own Broadcom license (BYOL) for consumption exceeding standard entitlements. For Option 1 the limit applies to each cluster migration |
| IP capacity check (Option 1) | `Existing node count + 3 ≤ maximum nodes supported by CIDR size` (see the vSphere and vSAN subnets CIDR range size table) |
| Live migration databases | Some database platforms can't tolerate live vMotion; rebuild them on the target cluster |
| VMware HCX | HCX Fleet appliances don't support vMotion; redeploy HCX service meshes on the target cluster |
| `ve2` node sizing | If the future capacity offer specifies `ve2` nodes, size the node types (`mega`, `large`, `standard`, or `small`) and counts with your account team |
| Legacy network | If your deployment uses a legacy VMware Engine network (created before November 2022), create the new private cloud in the same project to keep using it (Option 2) |
| Placement groups | For mixed-node setups Cloud Customer Care sets up the cluster in the target placement group; for new private clouds submit the planned private cloud name to your account team first |

### EoL notice: future capacity offer

| Target offer | Content |
|---|---|
| `ve1` | Same number of nodes as the current `ve1` cluster, with a sufficiently longer useful life |
| `ve2` | `ve2-mega-128` node type with equivalent or higher compute, memory and storage |
| SLA and FTT | For any cluster with three or more nodes, the future offer is a minimum of three nodes, giving a default FTT value of 1 |

### Committed use discounts (CUDs)

| Current use | Timelines | Future offer | CUD impact |
|---|---|---|---|
| `ve1` | All `ve1` CUDs expire before EoL | `ve1` or `ve2` | Existing CUDs won't be impacted |
| `ve1` | Some `ve1` CUDs expire after EoL | `ve1` | The migration won't affect existing CUDs; the target `ve1` placement group has sufficient useful life |
| `ve1` | Some non-convertible `ve1` CUDs expire after EoL | `ve2` | Terminate existing `ve1` CUDs and purchase new `ve2` CUDs, with your account team |
| `ve1` | Some convertible `ve1` CUDs expire after EoL | `ve2` | Convert `ve1` CUDs to appropriate `ve2` portable-license CUDs, with your account team |

Only one-year `ve1` CUDs with portable-license pricing options are available; to apply a new one-year commitment you must migrate to a new `ve1` placement group in the same region. Three-year CUDs are supported only on `ve2` node families. Check your eligibility with your account team.

## Notes

- Source: https://docs.cloud.google.com/vmware-engine/docs/howto-migrate-ve1-hardware (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/vmware/private-clouds/migrate-management-vms (gcloud 593.0.0 help). After the migration the workload cluster becomes the management cluster for the private cloud.
- Deprecated: "Google Cloud is retiring first-generation `ve1` hardware on a rolling basis as the physical infrastructure reaches the end of its useful life." (https://docs.cloud.google.com/vmware-engine/docs/howto-migrate-ve1-hardware, retrieved 2026-11-30). Only `ve1` hardware is retiring; `ve2` is supported.
- Steps: review the target capacity offer; manage CUDs; select a path; execute the migration; decommission the old hardware (delete the retiring `ve1` clusters and release quota with a quota request carrying the description above).
- Option 1 quota and cluster steps: submit a quota request for the new hardware family and node counts, then a support ticket with project number, private cloud name, new cluster name, machine family and node type, HCI node count and storage-only node count. Don't perform other cluster activities (such as adding nodes) during management VM migration; the private cloud status changes to updating. Unmount any NFS datastores connected to the old `ve1` clusters.
- Option 2: set up HCX in the new private cloud, link the HCX setups and configure service meshes that include all clusters to migrate, plan batches in maintenance windows; if you use Google-licensed Aria suites, request support to install Aria Suite Lifecycle Manager (LCM) on the new private cloud; Aria application VMs migrate like workload VMs, with their Content Library items.
- Destructive and billed: deleting retiring clusters or the old private cloud is irreversible once permanent deletion completes; running two sets of hardware in parallel is billed. Try the flow in a disposable project first.
- The source also shows the Console steps and the structure of the EoL email (region and zone, current usage, EoL date, future capacity offer).
- Distance: Broadcom licensing is outside Google; HCX-based migration tooling is in `vmware-engine-overview-concepts` (`migration-options.md`).

## Related

- [delete-private-cloud.md](./delete-private-cloud.md)
- [update-center.md](./update-center.md)
