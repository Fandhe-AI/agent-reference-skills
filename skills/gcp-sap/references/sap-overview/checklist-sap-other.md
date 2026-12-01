---
source: https://docs.cloud.google.com/sap/docs/checklist-sap-other
---

# Checklists: general SAP on Google Cloud and SAP with other databases

Two checklists for improving design, migration, implementation and maintenance: the general checklist for SAP systems on Google Cloud (compute, networking, storage, migration, security, support) and the checklist for SAP landscapes on databases other than SAP HANA. Both contain general recommendations and do not cover every aspect of a landscape; keep track of choices that differ from the recommendations.

## Signature / Usage

### General checklist: compute, networking, storage

- Verify machine types and software are SAP-certified: [SAP Note 2456432 - SAP Applications on Google Cloud: Supported Products and Google Cloud machine types](https://launchpad.support.sap.com/#/notes/2456432).
- Avoid several applications on one VM; if you do, make sure they do not compete for resources and bandwidth (otherwise separate them) and use Cloud DNS to resolve static IP addresses instead of a local resolver.
- Estimate sizing for planned SAP workloads and allow for growth (SAP Benchmark | Sizing; Google Cloud "Sizing" in the SAP S/4HANA architecture guide); reserve excess capacity with reservations; review sustained use and committed use discounts.
- Networking: use the Premium network service tier; choose non-conflicting IP ranges that include on-premises ranges; decide the network design before deploying (you cannot add network interfaces or change the assigned network once a VM is deployed, so changes need redeployment). If you select Shared VPC, create it before deploying VMs. Shared VPC limits network administration to the host project; where service accounts in a service project must make route updates in an HA scenario, use custom roles and conditions.
- Connectivity: do not create an external IP address for systems that do not need external access; use firewall rules to limit protocols and ports; use Cloud NAT for outbound and IAP TCP forwarding for inbound administrative access; make sure third-party network appliances do not limit bandwidth or interrupt the VPC.
- Storage: when backups go to a persistent disk, offload the files to a secondary location (for example a snapshot taken after the backup completes) that is redundant for the risk you mitigate (logical corruption, zonal or regional outage); a second region is often a good choice.

Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/compute/firewall-rules/create (gcloud 593.0.0 help):

```bash
gcloud compute firewall-rules create tcp-rule --allow=tcp:80 \
    --source-ranges="10.0.0.0/22,10.0.0.0/14" \
    --description="Narrowing TCP traffic"
```

### General checklist: migration, security, support

- Upgrades: to change the backend database, review the SAP Database Migration Option (DMO) for Software Update Manager (SUM) guides (DMO of SUM 1.0 and 2.0); archive historical business data and delete temporary data before migration to reduce footprint and migration time.
- Lift-and-shift tools named: Database Migration Option (DMO), Near-Zero Downtime Tool (NZDT, [SAP Note 693168](https://launchpad.support.sap.com/#/notes/693168)), Zero Downtime Option (ZDO, [SAP Note 2163060](https://launchpad.support.sap.com/#/notes/2163060)). Migration strategies: "Migration to Google Cloud: Getting started".
- Security: follow least privilege while leaving enough access for team members; use anti-virus and anti-malware software with care on performance-sensitive servers such as database servers; apply file restrictions (for example access to database storage).
- Support: SAP support conditions are in [SAP Note 2456406 - SAP on Google Cloud Platform: Support Prerequisites](https://launchpad.support.sap.com/#/notes/2456406); notably Google Cloud's Agent for SAP must be installed on your Compute Engine VMs or Bare Metal Solution servers regardless of the SAP product.

### Checklist for SAP with other databases

- Landscape: do not deploy multiple databases on one VM in production; avoid running other applications on the database VM (shared resources reduce database performance, database operations are resource intensive, and SAP applications are very sensitive to paging and swapping). Custom or third-party software on a database VM only in non-production systems, with hostname aliases and a separate static IP address per installation mapped to an alias hostname.
- Regions and zones: deploy databases in multiple zones (especially VMs of the same HA cluster) and add DR sites in other regions; SAP-certified VMs might not be available in all locations.
- Deployment: Terraform configuration files from Google Cloud install and configure the packages for some databases (guides for SAP ASE, IBM Db2, SAP MaxDB, Microsoft SQL Server, Oracle Database).
- Machine type and OS: use SAP Note 2456432, or **Certified solutions and machine types** with "SAP NetWeaver" selected; see the NetWeaver OS support quick reference table; work with your Technical Account Manager or Customer Engineer on capacity and reservations. Confirm the OS has recent patches. SLES: [SAP note 1275776 - Linux: Preparing SLES for SAP environments](https://me.sap.com/notes/1275776) and SUSE "Tuning systems with saptune". RHEL: [3562909 - Red Hat Enterprise Linux 10.x: Installation and Configuration](https://me.sap.com/notes/3562909), [3108316 - Red Hat Enterprise Linux 9.x: Installation and Configuration](https://me.sap.com/notes/3108316), [2772999 - Red Hat Enterprise Linux 8.x: Installation and Configuration](https://me.sap.com/notes/2772999), [2002167 - Red Hat Enterprise Linux 7.x: Installation and Upgrade](https://me.sap.com/notes/2002167). Use Google Cloud OS images (they meet SAP, OS vendor and Google certification requirements) unless you need custom images.
- Storage: SSD-based Persistent Disk or Hyperdisk for data, logs and temporary table spaces; Standard Persistent Disk (`pd-standard`) where performance is not required (for example backups, and use `pd-balanced` or `pd-ssd` if it is too slow). See the planning guides for SAP MaxDB, SAP ASE, IBM Db2 and Oracle (block storage). Test and document disk performance baselines (startup time, backup, volume test, load test). Google Cloud NetApp Volumes must be certified by your database vendor.
- HA and DR: create a non-production HA system equivalent to production; test live migration simulation and cluster failover thresholds, DR failover and failback, and keep an operations playbook.
- Monitoring: establish monitoring and alerting (system down events, CPU, memory and disk utilization, database alerts for tables, buffers, log space, backups) with Cloud Monitoring.

## Notes

- Source: https://docs.cloud.google.com/sap/docs/checklist-sap-other (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/sap/docs/checklist-sap (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/compute/firewall-rules/create (gcloud 593.0.0 help): the help's example that restricts a rule to specific source ranges (the ranges are the help's example values), in line with the checklist's advice to use firewall rules to limit protocols and ports. The rule goes to the `default` network unless you add `--network`; replace the ranges with the ones your landscape needs.
- SAP Notes need an S-user login; this page records only the note numbers and titles the source gives.
- Firewall rules, Shared VPC, Cloud NAT and IAP are covered by the gcp-networking and gcp-security skills; reservations and discounts by gcp-compute.

## Related

- [checklist-sap-hana.md](./checklist-sap-hana.md)
- [checklist-sap-netweaver.md](./checklist-sap-netweaver.md)
- [checklist-sap-high-availability.md](./checklist-sap-high-availability.md)
