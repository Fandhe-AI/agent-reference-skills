---
source: https://docs.cloud.google.com/compute/docs/instances/about-ha-controllers
---

# High availability controllers

Preview. A high availability controller protects a stateful or legacy workload that runs on a single VM. It pairs with a running VM, keeps a capacity guarantee in a secondary zone of the same region, and moves the VM there when a failover is triggered. For stateless or distributed workloads on several VMs, use a regional managed instance group (MIG).

## Signature / Usage

Create a controller that uses on-demand capacity:

```bash
gcloud preview compute ha-controllers create HA_CONTROLLER_NAME \
    --region=REGION \
    --instance-name=INSTANCE_NAME \
    --failover-initiation=FAILOVER_INITIATION \
    --zone-configuration=zone=PRIMARY_ZONE \
    --zone-configuration=zone=SECONDARY_ZONE \
    --network-auto-configuration=stack-type=STACK_TYPE
```

## Options / Props

| Flag | Detail |
|------|--------|
| `--failover-initiation` | `automatic` (zonal outage, VM in `REPAIRING` or host maintenance for over 10 minutes, or on request) or `manual-only` (only on request) |
| `--zone-configuration` | One per zone. Add `reservation-affinity=` (`any-reservation`, `specific-reservation`, `no-reservation`) or `node-group=` to use a reservation or a sole-tenant node group. The primary zone must match the VM's configuration |
| `--migrate-disks-to-regional` | Converts attached zonal disks to regional disks. This stops and restarts the VM |

### Failover

| Topic | Detail |
|-------|--------|
| Recovery point | Data written to the regional disks is kept (zero RPO). Data that is only in memory or in unflushed OS buffers is lost in an unplanned failover |
| Recovery time | Often within five minutes |
| Sequence | Force-attach the regional disks in the secondary zone, start the VM with the same name and machine configuration, redirect network traffic, then stop the VM and detach the disks in the original zone |
| Not detected | In-guest application crashes, OS kernel panics, regional outages |
| Full zone outage | Automatic failover might not start; trigger a manual failover |

### Requirements and limitations

| Item | Detail |
|------|--------|
| Disks | Regional Standard or Balanced Persistent Disk, or Hyperdisk Balanced High Availability. No regional SSD Persistent Disk, Local SSD, or CSEK-encrypted disks |
| Convertible zonal disks | Standard Persistent Disk (to regional Standard, or regional Balanced if smaller than 200 GB), Balanced Persistent Disk (to regional Balanced), Hyperdisk Balanced not in Confidential mode (to Hyperdisk Balanced High Availability) |
| Unsupported VMs | Bare metal; Spot, Flex-start and reservation-bound provisioning models; `f1-micro` and `g1-small`; machine series that don't support regional Persistent Disk or Hyperdisk Balanced High Availability; VMs with automatic restart disabled, a time limit, or deletion protection |
| Network | Clients must use the shared internal IP address of the forwarding rule, not the `nic0` address of the VM. External shared IP addresses aren't supported. Traffic redirection covers only `nic0` |
| DNS | The project must use zonal DNS |
| Scope | Two zones in one region, which match the replica zones of the disks |
| Changes | Only the description and the failover initiation method can be updated; otherwise delete and recreate the controller |
| Managed VM | While it runs, you can't update it. You can't suspend, reset, or delete it. Delete the controller first |
| Backup | Backup and DR Service backup plans that target the VM in the original zone fail during a failover; back up the regional disks instead |

## Notes

- Conversion leaves the original zonal disks detached but not deleted, so they keep incurring charges, and their snapshot schedules stay attached. Verify the controller and the VM first, then delete the disks.
- Conversion doesn't keep the provisioned IOPS and throughput of Hyperdisk Balanced (the new volume gets default values), and Resource Manager tags must be reapplied.
- Pricing: no management charge. You pay for one running VM, regional storage (twice the zonal cost), and the automatic capacity guarantee in the secondary zone at the rate of the running VM. That guarantee isn't charged during Preview, and has no additional charge if you use your own reservation or sole-tenant node group.
- Required role: Compute Instance Admin (v1) (`roles/compute.instanceAdmin.v1`), plus Compute Network User (`roles/compute.networkUser`) for a Shared VPC network in a host project. The Compute Engine service agent must keep its roles, or failovers fail.
- Snippet taken from https://docs.cloud.google.com/compute/docs/instances/create-ha-controller (retrieved 2026-12-24).
- Source: https://docs.cloud.google.com/compute/docs/instances/about-ha-controllers (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)

## Related

- [instance-creation-overview.md](./instance-creation-overview.md)
- [about-regional-persistent-disk.md](../compute-snapshots-images/about-regional-persistent-disk.md)
