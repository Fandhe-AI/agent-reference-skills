---
source: https://docs.cloud.google.com/sap/docs/checklist-sap-hana
---

# Checklist for SAP HANA on Google Cloud

Checklist for improving the design, migration, implementation and maintenance of SAP HANA landscapes on Google Cloud: landscape, regions and zones, deployment, machine type and OS, storage, Fast Restart, backup, HA, DR, monitoring and validation. It contains general recommendations and does not cover every aspect; keep track of choices that differ from it.

## Signature / Usage

### Landscape, regions and zones

- Do not run multiple SAP HANA systems on one host in production; use one VM per SAP HANA database ([SAP Note 1681092 - Multiple SAP HANA systems (SIDs) on the same underlying server(s)](https://launchpad.support.sap.com/#/notes/1681092)). Create tenant databases (MDC) suited to your environment and licensing ([SAP Note 2096000 - SAP HANA tenant databases - Additional Information](https://launchpad.support.sap.com/#/notes/2096000)).
- Do not run custom or third-party software on the SAP HANA VM if it affects database performance; SAP HANA is resource intensive.
- Multiple non-production SAP HANA databases on one VM: hostname aliases per SID and a separate static IP address mapped to an alias hostname per installation.
- Protect against zonal failures with multiple zones (especially VMs of one HA cluster) and against regional failures with DR sites in other regions. Deploy all nodes of a scale-out system in the same zone to meet latency requirements. SAP HANA-certified VMs might not be available in all locations.

### Deployment, machine types and OS

- Deploy with the Terraform configurations from Google Cloud and read the SAP HANA planning guide.
- Select a machine type in **Certified solutions and machine types** with "SAP HANA" selected; confirm regional availability and work with your Technical Account Manager or Customer Engineer on capacity and reservations.
- Choose an SAP-supported OS, make sure it is certified on Google Cloud (SAP HANA hardware directory, **Operating System**), and make sure it has recent patches. Use Google Cloud OS images unless custom images are required.
- SLES guidance: [1275776 - Linux: Preparing SLES for SAP environments](https://me.sap.com/notes/1275776); [3577842 - SAP HANA DB: Recommended OS settings for SLES 16 / SLES for SAP Applications 16](https://me.sap.com/notes/3577842); [2684254 - SAP HANA DB: Recommended OS settings for SLES 15 / SLES for SAP Applications 15](https://me.sap.com/notes/2684254); [2205917 - SAP HANA DB: Recommended OS settings for SLES 12 / SLES for SAP Applications 12](https://me.sap.com/notes/2205917); SUSE "Tuning systems with saptune".
- RHEL guidance: [2009879 - SAP HANA Guidelines for Red Hat Enterprise Linux (RHEL) Operating System](https://launchpad.support.sap.com/#/notes/2009879); [3562919 - SAP HANA DB: Recommended OS Settings for RHEL 10](https://me.sap.com/notes/3562919); [3108302 - SAP HANA DB: Recommended OS Settings for RHEL 9](https://me.sap.com/notes/3108302); [2777782 - SAP HANA DB: Recommended OS Settings for RHEL 8](https://me.sap.com/notes/2777782); [2292690 - SAP HANA DB: Recommended OS settings for RHEL 7](https://me.sap.com/notes/2292690); [3562909 - Red Hat Enterprise Linux 10.x: Installation and Configuration](https://me.sap.com/notes/3562909); [3108316 - Red Hat Enterprise Linux 9.x: Installation and Configuration](https://me.sap.com/notes/3108316); [2772999 - Red Hat Enterprise Linux 8.x: Installation and Configuration](https://me.sap.com/notes/2772999); [2002167 - Red Hat Enterprise Linux 7.x: Installation and Upgrade](https://me.sap.com/notes/2002167).
- Custom environment variables for an SAP HANA system on Linux: [SAP Note 3011163 - How to set Environment Variables for SAP HANA System](https://launchpad.support.sap.com/#/notes/3011163).

Snippet taken from https://docs.cloud.google.com/sap/docs/tf-for-sap (Terraform configuration files for SAP HANA, module `source` versioning):

```text
#...
module "sap_hana" {
  source = "https://storage.googleapis.com/cloudsapdeploy/terraform/latest/terraform/sap_hana/sap_hana_module.zip"
  #...
  # source = "https://storage.googleapis.com/cloudsapdeploy/terraform/1.5.784645858/terraform/sap_hana/sap_hana_module.zip"
  #...
  # arguments...
  #...}
```

### Storage

- Use SSD-based Persistent Disk or Hyperdisk. Certified Hyperdisk types: Hyperdisk Extreme (`hyperdisk-extreme`; you provision IOPS, which determines throughput; use it for `/hana/data` and `/hana/log` when you need the highest performance; update SAP HANA system properties as in the planning guide's "Hyperdisk performance") and Hyperdisk Balanced (`hyperdisk-balanced`; you provision IOPS and throughput). On Compute Engine bare metal instances such as X4, use Hyperdisk Balanced for the boot volume, `/usr/sap`, `/hana/shared` (if on its own disk) and `/hanabackup` (if backups are on a disk).
- Persistent Disk types (legacy machine types): Balanced (`pd-balanced`), Performance or SSD (`pd-ssd`), Extreme (`pd-extreme`). Balanced Persistent Disk is recommended for the boot volume, `/usr/sap`, `/hana/shared` and `/hanabackup` (a Standard HDD Persistent Disk `pd-standard` lowers backup cost but backs up slower). Balanced and SSD Persistent Disk support PD Async Replication for cross-region active-passive DR. `pd-extreme` is certified according to this checklist, but Hyperdisk Extreme provides greater performance and is recommended instead (the certification table pages of this category list no `pd-extreme` disk type; see Notes). Google Cloud recommends the latest machine types and Hyperdisk for performant SAP HANA.
- Make volumes large enough for SAP HANA performance requirements (planning guide: minimum sizes for SSD-based Persistent Disk and Hyperdisk volumes); test and document baselines (startup time, backup, volume test, load test).
- Use a small swap disk of 2 GB for SAP HANA ([SAP Note 1999997 - FAQ: SAP HANA Memory](https://launchpad.support.sap.com/#/notes/1999997)).
- For Google Cloud NetApp Volumes follow the volume requirements for SAP HANA.

### Fast Restart, backup, HA, DR, monitoring, validation

- For SAP HANA 2.0 SP04 and later the SAP HANA Fast Restart option is recommended, especially on memory-optimized machine types such as M1, M2 or M3. If you deploy with the provided Terraform configuration files, create and mount the TMPFS filesystem after the host VM and base SAP HANA system are deployed. Enablement steps are in the HA configuration guides ("Enable SAP HANA Fast Restart"). The SAP S/4HANA architecture guide says differently: Fast Restart is automatically enabled when you deploy with the Terraform module `sap_hana` or `sap_hana_ha`, version `202309280828` or later (it also shows `enable_fast_restart = true` in the Terraform sample, see tf-for-sap.md), and manual enablement is in "Enable the SAP HANA Fast Restart option" (https://docs.cloud.google.com/sap/docs/manage-hana-fast-restart-config#enable-hana-fast-restart). The sources do not reconcile the two statements: check the module version you deploy, and whether the TMPFS filesystem already exists, before creating it manually.
- Backint feature of Google Cloud's Agent for SAP: use version 3.16 (latest); tune performance and run data backups in parallel (multistreaming); choose a bucket location close to SAP HANA and meeting redundancy needs (typically multi-region); with Private Google Access, do not route traffic through a private VM such as a NAT gateway or proxy because it can decrease throughput.
- Backups to a disk: any disk type that meets performance needs (Balanced if Standard is too slow); SAP HANA needs extra VM bandwidth for backup I/O, so SAP HANA Backint or third-party tools with streaming or disk snapshots are recommended. Test backup and recovery regularly.
- HA: see the high availability checklist. DR: test failover and failback extensively, keep an operations playbook, and use incremental and differential backups to limit the transferred data (SAP Delta Backup Types).
- Monitoring: Cloud Monitoring and the SAP HANA monitoring metrics collection feature of version 2.0 or later of Google Cloud's Agent for SAP. Validation: Workload Manager evaluates SAP HANA workloads against best practices.

## Notes

- Source: https://docs.cloud.google.com/sap/docs/checklist-sap-hana (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/sap/docs/tf-for-sap (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0). Tagged `text` because the closing brace is inside a comment.
- Lifecycle: the source mentions "version 2.0 or later" of Google Cloud's Agent for SAP; the release notes state "[September 02, 2025] Support for version 2 of Google Cloud's Agent for SAP ended on July 31, 2025." and "[September 13, 2024] Version 1 of Google Cloud's Agent for SAP has reached the end of support." (https://docs.cloud.google.com/sap/docs/release-notes, retrieved 2026-11-30). The checklist also says "Use version 3.16 (latest)".
- The Fast Restart enablement steps and the SAP HANA HA configuration guides the source links (`sap-hana-ha-config-rhel`, `sap-hana-ha-config-sles`) are Deployment Manager guides and are not collected here: https://docs.cloud.google.com/sap/docs/sap-hana-ha-config-rhel and https://docs.cloud.google.com/sap/docs/sap-hana-ha-config-sles. Deployment Manager is covered by the gcp-iac skill; the Terraform-based guide is https://docs.cloud.google.com/sap/docs/sap-hana-deployment-guide-tf.
- Source inconsistency: this checklist says that with the provided Terraform configuration files you "need to create and mount the TMPFS filesystem after the host VM and the base SAP HANA system are successfully deployed"; the SAP S/4HANA architecture guide (https://docs.cloud.google.com/sap/docs/architectures/sap-s4hana-on-gcp) says Fast Restart "is automatically enabled" with module `sap_hana` or `sap_hana_ha` version `202309280828` or later. Neither source states the relation between the two; both are kept.
- Source inconsistency: the checklist says `pd-extreme` "is certified for use with SAP HANA", but the certification data in sap-certifications-hana.md and the other certification pages of this category list no `pd-extreme` entry; the certification pages are the current list of certified machine type and disk combinations.
- Terraform-deployed Fast Restart and storage changes affect production SAP HANA systems; verify them on a non-production system first.
- SAP Notes need an S-user login; this page records only the numbers and titles the source gives.
- Machine types, Hyperdisk and Persistent Disk are covered by the gcp-compute skill; Backint, monitoring and Workload Manager details by the Agent for SAP categories of this skill and by gcp-devops.

## Related

- [checklist-sap-high-availability.md](./checklist-sap-high-availability.md)
- [sap-certifications.md](./sap-certifications.md)
- [tf-for-sap.md](./tf-for-sap.md)
