---
source: https://docs.cloud.google.com/sap/docs/sap-hana-planning-guide
---

# SAP HANA deployment architectures and Terraform automation

Scale-up and scale-out architectures for SAP HANA on Google Cloud, the components of each, internet access options, and what the Terraform deployment automation from Google Cloud provides (password management, backup options, default disks, file sharing for scale-out).

## Signature / Usage

### Scale-up architecture

A single-host scale-up architecture can include:

- One Compute Engine instance for SAP HANA with network bandwidth of up to 32 Gbps, or up to 100 Gbps on selected machine types using high-bandwidth networking. It can also be deployed on a sole-tenant node.
- SSD-based Hyperdisk volumes (legacy machine types support Persistent Disk): one disk for each of `/hana/data`, `/hana/log`, `/hana/shared` and `/usr/sap` (`/hana/data` can span more than one disk), sized per the disk storage page; one Hyperdisk Balanced or Balanced Persistent Disk for the boot disk; optionally a disk for `/hanabackup`. Cloud Storage can back up the local backups in `/hanabackup`; this mount must be sized equal to or greater than the data mount.
- Compute Engine firewall rules restricting access to instances.
- Google Cloud's Agent for SAP. From version 2.0 it can collect SAP HANA monitoring metrics; from version 3.0 its Backint feature stores SAP HANA backups directly in a Cloud Storage bucket.
- An optional but recommended subnetwork with a custom topology and IP ranges in your region.
- Optional: SAP HANA Cockpit or SAP HANA Studio on a small Compute Engine instance.

### Scale-out architecture

One master host, a number of worker hosts and, optionally, one or more standby hosts, interconnected with up to 32 Gbps (up to 100 Gbps on selected machine types). Standby hosts support the SAP HANA host auto-failover solution. Components:

- One Compute Engine instance per SAP HANA host: 1 master host, up to 15 worker hosts and up to 3 optional standby hosts, all with the same machine type.
- SSD-based Persistent Disk or Hyperdisk volumes: each instance needs a disk mounted in the correct location (except standby hosts, whose `/hana/data` and `/hana/log` are not mounted until a takeover); optionally, if you are not deploying host auto-failover, a disk for the local `/hanabackup` of each instance. The master host also serves as NFS master for `/hana/shared` and `/hanabackup`, mounted on each worker and standby host.
- A separately deployed NFS solution (for example Filestore) for sharing `/hana/shared` and `/hanabackup` with worker and standby hosts.
- Firewall rules or other network access controls, Google Cloud's Agent for SAP (as above), an optional subnetwork and optional SAP HANA Cockpit / Studio.

High availability: see the SAP HANA high-availability planning guide pages in this category.

### Internet access without a public IP

If you provision SAP HANA without a public IP, it cannot connect directly through the public internet. Options: configure Google private access for Google Cloud APIs; use Cloud NAT or a compute instance configured as a NAT gateway; for administration use TCP forwarding with Identity-Aware Proxy; or use a bastion host instance.

### Automation for SAP HANA deployments

Terraform configuration files deploy Google Cloud infrastructure and, optionally, SAP HANA for these scenarios: scale up; scale up in a two-node HA cluster; scale out without standby nodes; scale out without standby nodes in an HA cluster; scale out with host auto-failover standby nodes.

- The Terraform configurations can deploy compute instances, block storage disks, SAP HANA and, for HA, the HA components. If a problem prevents the SAP HANA installation, the infrastructure is usually still deployed and configured; you can install SAP HANA manually or delete the infrastructure, fix the problem and rerun.
- To install SAP HANA you must provide valid values for `sap_hana_deployment_bucket`, `sap_hana_sid`, `sap_hana_sidadm_uid`, `sap_hana_sidadm_password` and `sap_hana_system_password`; otherwise the installation fails.
- Password management: (recommended) create Secret Manager secrets in the same project where you deploy SAP HANA and give their names in `sap_hana_sidadm_password_secret` and `sap_hana_system_password_secret`; alternatively give plain-text values in `sap_hana_sidadm_password` and `sap_hana_system_password`. Use secrets for both passwords or plain text for both.
- Backup management: disk-based backup with `include_backup_disk`, `backup_disk_type` and `sap_hana_backup_size` (not available for scale-out deployments with host auto-failover, which can use the Backint arguments); Backint-based backup with `configure_backint` and `backint_gcs_bucket` (available from Terraform configuration version `1.5.807307812`).
- Custom machine types are not supported by the Terraform configurations: deploy a small predefined machine type first and customize the instance afterwards ("Modify compute instance configurations for SAP systems", `https://docs.cloud.google.com/sap/docs/modifying_vm_configurations`).
- Scale-up guides: Terraform: SAP HANA scale-up deployment guide; scale-up HA cluster configuration guide. Scale-out guides: multi-host scale-out (without host auto-failover), scale-out without standby hosts in a Linux HA cluster, and scale-out with standby hosts (host auto-failover). The scale-out configuration can also deploy new Filestore instances to host the shared and backup volumes and map NFS mount points.

### File sharing for multi-host scale-out and scale-out HA

By default the multi-host scale-out Terraform configuration creates NFS exports for `/hana/shared` and `/hanabackup` on the instance that hosts the primary SAP HANA instance and shares them with the workers. To use another NFS solution:

- Multi-host scale-out with an existing NFS solution: set `sap_hana_shared_nfs` and `sap_hana_backup_nfs` to the NFS mount points. To deploy new Filestore instances, define a `google_filestore_instance` resource and give the file share names in `sap_hana_shared_nfs_resource` and `sap_hana_backup_nfs_resource` (sample configuration: `https://docs.cloud.google.com/sap/docs/sap-hana-scaleout-deployment-tf#sample_config`).
- Scale-out HA with an existing NFS solution: set `primary_sap_hana_shared_nfs` and `primary_sap_hana_backup_nfs` for the primary system and `secondary_sap_hana_shared_nfs` and `secondary_sap_hana_backup_nfs` for the secondary system (sample configuration: `https://docs.cloud.google.com/sap/docs/sap-hana-scaleout-ha-tf-deployment#sample_config`).

### Disks deployed by the Terraform configurations

With the single-disk layout option, the deployment script maps `/hana/data`, `/hana/log`, `/usr/sap` and `/hana/shared` each to its own logical volume (simplified resizing) in a single volume group on the SSD-based Persistent Disk or Hyperdisk volume; `/hanabackup` is mapped to a logical volume in a separate volume group on Balanced Persistent Disk or Hyperdisk Balanced. The example maps the volumes for an `n2-highmem-32` instance (256 GB memory); sizes can differ slightly:

```text
hana-ssd-example:~ # lvs
  LV     VG             Attr       LSize   Pool Origin Data%  Meta%  Move Log Cpy%Sync Convert
  data   vg_hana_data   -wi-ao--- 308.00g
  log    vg_hana_log    -wi-ao--- 128.00g
  shared vg_hana_shared -wi-ao--- 256.00g
  usrsap vg_hana_usrsap -wi-ao---  32.00g
  backup vg_hanabackup  -wi-ao--- 512.00g
```

## Options / Props

### Default disks deployed by Terraform

| Volume or directory | X4 instances | C3 bare metal instances | VM instances |
| --- | --- | --- | --- |
| Boot volume | Hyperdisk Balanced | Hyperdisk Balanced | Balanced Persistent Disk |
| `/hana/data` | Hyperdisk Extreme | Hyperdisk Balanced | SSD Persistent Disk |
| `/hana/log` | Hyperdisk Extreme | Hyperdisk Balanced | SSD Persistent Disk |
| `/hana/shared` | Hyperdisk Balanced | Hyperdisk Balanced | SSD Persistent Disk if you specify `disk_type = "pd-ssd"` in your Terraform configuration file; Balanced Persistent Disk in all other scenarios |
| `/hanabackup` | Hyperdisk Balanced | Hyperdisk Balanced | Balanced Persistent Disk |
| `/usr/sap` | Hyperdisk Balanced | Hyperdisk Balanced | SSD Persistent Disk if you specify `disk_type = "pd-ssd"` in your Terraform configuration file; Balanced Persistent Disk in all other scenarios |

### Terraform arguments

| Argument | Purpose |
| --- | --- |
| `sap_hana_deployment_bucket` | Required for SAP HANA installation |
| `sap_hana_sid` | Required for SAP HANA installation |
| `sap_hana_sidadm_uid` | Required for SAP HANA installation |
| `sap_hana_sidadm_password` / `sap_hana_system_password` | Plain-text passwords |
| `sap_hana_sidadm_password_secret` / `sap_hana_system_password_secret` | Secret Manager secret names (recommended) |
| `include_backup_disk`, `backup_disk_type`, `sap_hana_backup_size` | Disk-based backup |
| `configure_backint`, `backint_gcs_bucket` | Backint-based backup (Terraform configuration version `1.5.807307812` or later) |
| `sap_hana_shared_nfs`, `sap_hana_backup_nfs` | Existing NFS mount points (multi-host scale-out) |
| `sap_hana_shared_nfs_resource`, `sap_hana_backup_nfs_resource` | New Filestore file share names (multi-host scale-out) |
| `primary_sap_hana_shared_nfs`, `primary_sap_hana_backup_nfs`, `secondary_sap_hana_shared_nfs`, `secondary_sap_hana_backup_nfs` | Existing NFS mount points (scale-out HA) |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/sap-hana-planning-guide (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Plain-text passwords in the Terraform configuration (`sap_hana_sidadm_password`, `sap_hana_system_password`) are stored in the configuration files; the source recommends Secret Manager secrets instead. Never paste real passwords into shared files.
- Terraform on Google Cloud and Deployment Manager belong to the `gcp-iac` skill; Secret Manager belongs to `gcp-security`; Filestore belongs to `gcp-storage`; Cloud NAT, Identity-Aware Proxy and private access belong to `gcp-networking` / `gcp-security`.
- The source also shows architecture diagrams (scale-up, scale-out, scale-out with host auto-failover); they are omitted.

## Related

- [hana-planning-overview.md](./hana-planning-overview.md)
- [hana-disk-storage.md](./hana-disk-storage.md)
- [hana-ha-planning-cluster.md](./hana-ha-planning-cluster.md)
- [hana-host-auto-failover.md](./hana-host-auto-failover.md)
