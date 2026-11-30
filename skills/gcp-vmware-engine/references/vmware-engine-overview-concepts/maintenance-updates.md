---
source: https://docs.cloud.google.com/vmware-engine/docs/concepts-maintenance-updates
---

# Private cloud maintenance and updates

Private clouds are designed with no single point of failure. VMware Engine monitors, backs up, maintains and updates ESXi, vCenter Platform Services Controller, vSAN and NSX, replaces failed nodes automatically, and coordinates updates and upgrades with you.

## Signature / Usage

### List upgrades for a private cloud

```bash
gcloud vmware private-clouds upgrades list --location=us-west2-a \
    --project=my-project --private-cloud=my-private-cloud
```

### Design and monitoring

- ESXi clusters use vSphere HA and are sized with at least one spare node; vSAN needs at least three nodes to protect against a single failure; vCenter, PSC and NSX Manager VMs use RAID-10 storage and vSphere HA; ESXi hosts have redundant fans and NICs; TOR and spine switches are HA pairs.
- VMware Engine monitors uptime and availability and provides availability SLAs for ESXi hosts, vCenter, PSC and NSX Manager VMs, and monitors hard disks, physical NIC ports, servers, fans, power, switches and switch ports.
- On a failing disk or node, VMware Engine automatically adds a new node to the affected cluster. Alerts are reviewed by engineers first, to avoid unnecessary replacement (an unnecessary replacement triggers a full vSAN resync, a storage I/O intensive operation); confirmed hardware failures start automated replacement and vSAN resync on the new node.

### Backup and restore (management components)

- Nightly incremental backups of vCenter, PSC and DVS rules; vCenter built-in APIs back up components at the application layer; automatic backup before an update or upgrade of the VMware management software.

### Maintenance types

- **Backend and internal maintenance:** reconfiguring physical assets or installing software patches; doesn't affect normal consumption. A performance impact is possible only if you expect to use the full redundant bandwidth during the interval.
- **Portal maintenance:** limited service downtime when the control plane or infrastructure is updated; as frequent as once per month, expected to decline. You are notified. The VMware management plane and applications, vCenter access and all networking and storage continue to function.
- **VMware infrastructure maintenance:** every one to two months, expected to decline; usually without interrupting consumption, including certificate updates. The VMware management plane and applications, vCenter access and all networking and storage continue to function.

### Updates and upgrades

- VMware Engine manages lifecycle of ESXi, vCenter, PSC and NSX. Patches are security patches or bug fixes; updates are minor version changes; upgrades are major version changes.
- Critical security patches are tested as soon as VMware releases them, and Google aims to start rollouts within one week of availability; completion depends on scheduling and avoiding downtime.
- For a new major VMware version, VMware Engine coordinates a maintenance window. It applies major version upgrades at least six months after the major version is released and notifies customers one month in advance. It works with key industry vendors to ensure they support the latest VMware version first (contact Cloud Customer Care for vendor support information).
- Certificate updates are Google's responsibility; if you get a certificate update error no action is required and the certificate is renewed before expiration. If LDAPS is configured in your private cloud, you are solely responsible for the specific certificate associated with that error.

### Preparation before an update or upgrade

- **Check storage capacity:** keep vSphere cluster storage utilization below 80% to maintain the SLA; above 80% upgrades can take longer or fail completely. If utilization is above 70%, add a node.
- **Change vSAN storage policies with FTT of 0** to FTT of 1 to maintain the SLA.
- **Remove VM CD mounts** that are not compatible with vMotion.
- **Complete VMware tools installations** before the upgrade.
- **Remove SCSI bus sharing** on VMs if you don't want them powered off.
- **Remove inaccessible VMs and datastores** from the vCenter inventory.
- **Disable DRS rules** that pin a VM to a host (they prevent a node from entering maintenance mode); re-enable them after the upgrade.
- **Update VMware add-ons and third-party solutions** (backup, monitoring, DR orchestration) to versions compatible with the post-upgrade versions.

### Upgrade duration

- vSAN resyncs and cluster rebalancing can extend beyond the maintenance window (expected background processes that don't disrupt workload availability).
- In rare cases host reboots reveal hardware faults; the system replaces the faulty hardware before proceeding, which can extend the upgrade.

### Configurations that can block Maintenance Mode

Maintenance Mode is used for upgrades, updates and node maintenance. These configurations can require additional steps: DRS MUST rules that pin VMs to a node, SCSI bus sharing, CD-ROM mounts that can't be moved with vMotion, serial port connections that prevent vMotion, and raw device mappings (RDM). If any exist, Cloud Customer Care notifies you at least 24 hours before remediation; steps such as powering off a VM, moving it with vMotion and powering it on, or removing CD-ROMs can briefly disrupt your workload.

## Notes

- Source: https://docs.cloud.google.com/vmware-engine/docs/concepts-maintenance-updates (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/vmware/private-clouds/upgrades/list (gcloud 593.0.0 help)
- Single-node private clouds are not upgraded with new software and VMware stack upgrades involve downtime for them (see `overview.md`).
- Distance: Cloud Logging and Monitoring themselves are in `gcp-observability`.

## Related

- [overview.md](./overview.md)
- [vmware-components.md](./vmware-components.md)
- [monitoring.md](./monitoring.md)
