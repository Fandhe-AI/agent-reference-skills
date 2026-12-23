---
source: https://docs.cloud.google.com/vmware-engine/docs/vmware-solution/overview
---

# VMware solution on Google Cloud overview

VMware solution on Google Cloud provides dedicated bare-metal ESXi nodes in your Google Cloud project. You deploy, configure, and manage VMware Cloud Foundation (VCF) on bare-metal instances that connect directly to your Virtual Private Cloud (VPC) network. It uses a Bring Your Own License (BYOL) model: you provide VCF licenses and keep control over software versions, configurations, and lifecycle updates. This page also covers the comparison with the Google Cloud-managed service, the shared responsibility model, and bare-metal host maintenance.

## Signature / Usage

### Get the VMware solution toolkit

The toolkit referenced throughout the VMware solution guides is cloned from its repository.

```bash
git clone https://github.com/GoogleCloudPlatform/self-managed-vmware-solution-toolkit
cd self-managed-vmware-solution-toolkit/scripts/cloud_dns
```

### Host maintenance workflow

1. Identify the bare-metal instance with an upcoming maintenance window and note its hostname or primary management IP address.
2. In the vSphere Client (or VCF Operations), place the matching ESXi host in maintenance mode (**Ensure accessibility** by default, or **Full data migration**) and wait until all VMs have migrated off.
3. In the Google Cloud console, go to **VMware Engine** > **Self-managed** > **Baremetal nodes** and select **Run maintenance** for that node. The **Maintenance status** changes to **In progress**, then to **Up-to-date** after approximately 150 to 180 minutes.
4. Verify the host reconnected to vCenter Server and that the physical network adapters (`vmnic0` through `vmnic4`) and vSAN local disks are healthy, exit maintenance mode, and check that vSphere DRS and vSAN health checks pass before maintaining another node in the same cluster.

The source also shows the Console click-paths in more detail.

## Options / Props

### Google Cloud-managed service vs VMware solution

| Feature | Google Cloud-managed service | VMware solution on Google Cloud |
|---|---|---|
| VMware stack management | Google Cloud | Customer |
| VMware software updates | Google Cloud | Customer |
| VMware licensing | BYOL: portable VCF licenses that you register in the Google Cloud console (existing license-included on-demand usage ends on June 30, 2027; existing CUDs with bundled licenses run to the end of their term) | BYOL: portable VCF licenses that you provide |
| Infrastructure | Google Cloud | Google Cloud |
| Administrative control | Managed by Google Cloud (elevated access available) | Root and administrator access |
| Primary management tool | Google Cloud console and VMware Engine API | VMware SDDC Manager and vCenter Server |

### Shared responsibility

| Area | Google Cloud responsibilities | Customer responsibilities |
|---|---|---|
| Physical infrastructure and hardware | Manages physical data centers, server racks, power, cooling, local NVMe SSD hardware, and physical network fabric. | Selects zones, configures placement policies, and distributes nodes across availability domains. |
| Bare-metal instances and host lifecycle | Provides qualified ESXi node images, monitors physical host health, sends maintenance notifications, and performs physical host maintenance and hardware remediation. | Places ESXi hosts into maintenance mode in VCF before initiating Google Cloud host maintenance, and replaces nodes when required. |
| VMware Cloud Foundation (VCF) software | Qualifies new Broadcom ESXi software versions on bare-metal hardware and publishes release notes upon completion. | Procures portable VCF licenses (Bring Your Own License), deploys the VCF stack (vCenter Server, SDDC Manager, vSAN, and NSX), and plans and applies VCF patches, updates, and upgrades. |
| Access control and credentials | Provides Identity and Access Management (IAM) to control access to Google Cloud project resources. Does not access or store your VCF credentials or guest environment configurations. | Manages IAM roles for Google Cloud resources and configures authentication, role-based access control (RBAC), passwords, and certificates within VCF. |
| Networking and security | Operates the underlying VPC software-defined network, Layer 2 ARP broadcast and MAC learning data plane, and regional internal passthrough Network Load Balancers. | Configures VPC subnets, firewall rules, DNS zones, NSX overlay networks, distributed firewall policies, and encryption. |

### Host events and maintenance rules

| Item | Behavior |
|---|---|
| Planned maintenance events | Scheduled maintenance windows announced in advance; hardware or firmware maintenance requires rebooting the bare-metal node. |
| Emergent maintenance | Urgent hardware or fleet-wide software maintenance that requires a node reboot; 7 to 90 days of advance notice depending on severity; populates the `maintenanceReasons` field in the instance metadata. |
| Host errors | Rare unexpected failures (`compute.instances.hostError`); vSphere high availability (HA) restarts affected VMs on healthy ESXi hosts. |
| Maintenance duration | Each bare-metal maintenance event takes approximately 120 to 150 minutes; run maintenance on only one node per vSphere cluster at a time (nodes in separate clusters or workload domains can be maintained in parallel). |
| Unresponsive node | If a node stays in the `In progress` state for more than 240 minutes, decommission it from vCenter Server and SDDC Manager and provision a replacement. |
| Deadline | If the window expires before you start maintenance, Compute Engine starts the event automatically and reboots the host without placing it in vSphere maintenance mode. |

### Maintenance status values (Baremetal nodes page)

| Status | Meaning |
|---|---|
| Update available - will run on (`DATE_AND_TIME`) | A planned or emergent maintenance event is scheduled and ready for you to initiate. |
| In progress | Host maintenance is running on the node. |
| Up-to-date | No maintenance events are pending for the node. |

## Notes

- Customer responsibilities: procuring VCF licenses, deploying the VMware SDDC stack (vSphere, vSAN, and NSX), applying software updates and patches, and managing workloads. Google Cloud responsibilities: physical facilities, bare-metal server hardware, and cloud networking infrastructure up to the hypervisor.
- Upgrade your VCF environment only to ESXi versions that Google Cloud has qualified; qualification is announced in the VMware solution release notes.
- Before maintenance, make sure the cluster has enough spare compute and storage to evacuate all VMs and satisfy the vSAN failure tolerance; otherwise add a bare-metal node first.
- Source inconsistency: the maintenance page says "Each bare-metal maintenance event takes approximately 120 to 150 minutes to complete." and, in its steps, that the **Maintenance status** "changes to **Up-to-date** after approximately 150 to 180 minutes." Both figures are kept.
- The Google Cloud-managed service (Google Cloud VMware Engine) manages vSphere, vSAN, NSX, and HCX; its guides are in the other categories of this skill. It also uses BYOL for VCF software: see [vcf-license-management.md](../vmware-engine-private-clouds/vcf-license-management.md).
- Snippet taken from https://docs.cloud.google.com/vmware-engine/docs/vmware-solution/deploy; it clones the automation toolkit that the overview lists among the core components, and the `cd` lands in the toolkit's Cloud DNS scripts directory used by that guide.
- Source: https://docs.cloud.google.com/vmware-engine/docs/vmware-solution/overview (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/vmware-engine/docs/vmware-solution/compare-models (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/vmware-engine/docs/vmware-solution/shared-responsibility (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/vmware-engine/docs/vmware-solution/maintenance (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Distance: `gcp-compute` holds Compute Engine host maintenance in general; `gcp-hybrid-migration` holds migration to VMware Engine.

## Related

- [architecture.md](./architecture.md)
- [deploy.md](./deploy.md)
- [capacity-management.md](./capacity-management.md)
