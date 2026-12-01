---
source: https://docs.cloud.google.com/sap/docs/checklist-sap-netweaver
---

# Checklist for SAP NetWeaver on Google Cloud

Checklist for improving the design, migration, implementation and maintenance of SAP NetWeaver landscapes on Google Cloud: landscape and sizing, regions and zones, deployment, machine type and OS, database, shared storage, backup, HA, DR, monitoring, validation, interfaces and load balancing. It contains general recommendations; keep track of choices that differ from it.

## Signature / Usage

### Landscape and regions

- Run SAP central services, each application server and each database server in its own Compute Engine VM to scale and add redundancy.
- Sizing: use current workload statistics and utilization as the baseline when migrating; wrongly sized VMs that combine multiple SIDs with other business solutions become resource constrained. SAP Quick Sizer is intended for new systems; migration is an opportunity to add capacity to constrained systems or reduce resources.
- Several SAP application instances (or application servers of one SID) on one VM: install them with different hostnames so you can relocate them later. SAP profiles contain the instance hostname (file name, `SAPLOCALHOST`, `SAPGLOBALHOST`), so configure alias IPs and alias hostnames from the start, and use Cloud DNS as a central resolver for the project.
- Consider SAP application auto-scaling: application server workloads often vary predictably each day.
- Regions and zones: NetWeaver-certified VMs might not be available everywhere; place NetWeaver instances in the same region and deploy HA components (such as SAP central services) in different zones of the region.

### Deployment, machine types, OS, database, storage

- Deploy infrastructure with the Terraform configurations from Google Cloud. For custom procedures (manual installation, third-party tool) the source lists the manual VM deployment guides for NetWeaver on Linux and on Windows, the HA cluster configuration guides for SAP HANA on RHEL and SLES, and the IBM Db2 for SAP deployment guide.
- Machine type: **Certified solutions and machine types** with "SAP NetWeaver" selected. If NetWeaver runs on the same host as SAP HANA (two-tier), SAP HANA machine requirements apply (select "SAP HANA"). OS: see OS support for SAP NetWeaver; OS image licensing can be bring-your-own from the OS vendor, and a missing release can be imported as a custom image. Supported machine types, OS and applications: [SAP Note 2456432 - SAP Applications on Google Cloud: Supported Products and Google Cloud machine types](https://launchpad.support.sap.com/#/notes/2456432), which also covers supported database types, vendors and SAPS.
- Shared storage: see "Storage options for HA SAP systems on Google Cloud" in the NetWeaver HA planning guide; the Compute Engine HA shared storage solutions for NetWeaver include Filestore Enterprise, Google Cloud NetApp Volumes and NetApp Cloud Volumes ONTAP.

Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/filestore/instances/describe (gcloud 593.0.0 help; a read-only command that does not choose a tier):

```bash
gcloud filestore instances describe NAME --location=us-central1-c
```

### Backup, HA, DR, monitoring, validation, interfaces

- Backup: see the SAP guides "AS Java Backup and Restore" and "Backing Up and Restoring your SAP System on UNIX". Store backup archives in a separate secure location (Cloud Storage, a custom or third-party location such as on-premises, Filestore or Google Cloud NetApp Volumes); keep multiple copies in multiple locations on different media types; define frequency and retention from RPO and RTO.
- HA: see the high availability checklist. DR: see the NetWeaver DR planning guide.
- Monitoring: Google Cloud's Agent for SAP (planning guide and [SAP Note 2469354 - Key Monitoring Metrics for SAP on IaaS Infrastructure](https://launchpad.support.sap.com/#/notes/2469354)), SAP-native tools such as Solution Manager or Focused Run, and Cloud Monitoring for custom metrics and alerts. Validation: Workload Manager evaluates NetWeaver workloads.
- Integration interfaces (for example IDoc interfaces, process integration with external partners, SAP Landscape Transformation Replication with on-premises reporting systems): set up routing and firewall rules in the VPC (VPC routes, firewall rules, Shared VPC).
- Load balancing: NetWeaver's distributed architecture needs load balancing for end-user requests; combine native SAP software load balancing with Google-native L4 or L7 load balancers, or third-party load balancers from Google Cloud Marketplace; see the SAP blog posts on HA and on app server autoscaling.

## Notes

- Source: https://docs.cloud.google.com/sap/docs/checklist-sap-netweaver (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/filestore/instances/describe (gcloud 593.0.0 help). The gcloud 593.0.0 help for `filestore instances create` describes the `enterprise` tier as "Enterprise instance. Use REGIONAL instead whenever possible." and has no `--tier=REGIONAL` example, so its Enterprise `create` example is not used; the read-only `describe` example is shown instead. The SAP reference architecture guide (sap-reference-architectures category, sap-erp-architectures-design.md) writes "Filestore Regional (formerly Enterprise)", and filers-for-sap.md recommends Filestore Regional for multi-zonal HA.
- The manual and HA guides the source links include Deployment Manager based guides that are not collected here: https://docs.cloud.google.com/sap/docs/sap-hana-ha-config-rhel and https://docs.cloud.google.com/sap/docs/sap-hana-ha-config-sles. Deployment Manager is covered by the gcp-iac skill; Terraform-based guides: https://docs.cloud.google.com/sap/docs/netweaver-deployment-linux-tf, https://docs.cloud.google.com/sap/docs/netweaver-ha-config-sles-tf and https://docs.cloud.google.com/sap/docs/netweaver-ha-config-rhel-tf.
- Filestore, NetApp Volumes, load balancing and Compute Engine are covered by the gcp-storage, gcp-load-balancing and gcp-compute skills.

## Related

- [checklist-sap-high-availability.md](./checklist-sap-high-availability.md)
- [checklist-sap-other.md](./checklist-sap-other.md)
- [filers-for-sap.md](./filers-for-sap.md)
