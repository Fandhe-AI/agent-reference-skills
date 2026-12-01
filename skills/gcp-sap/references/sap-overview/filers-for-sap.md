---
source: https://docs.cloud.google.com/sap/docs/filers-for-sap
---

# File sharing solutions for SAP on Google Cloud

Lists the file sharing solutions Google Cloud supports for SAP systems, which solution fits each SAP use case, and which features each supports. Which one you choose depends on the use case, whether SAP systems span zones or regions, and workload performance requirements.

## Signature / Usage

- If you already use one of these solutions for other purposes and it meets all requirements of your SAP workloads, you can use it for your SAP systems too.
- Important: NetApp Cloud Volumes Services (CVS) for Google Cloud has reached its end of support. If you use NetApp CVS, the source strongly recommends transitioning to another file sharing solution such as Google Cloud NetApp Volumes at the earliest.
- Filestore: for multi-zonal high-availability deployments use the Regional service tier (Filestore Regional); for single-zone high-performance deployments use the Zonal service tier (Filestore Zonal).
- Google Cloud NetApp Volumes: four service levels (Flex, Standard, Premium, Extreme). For SAP HANA data and log directories you must use the Premium or Extreme service level; for SAP HANA shared files you can use Flex, Standard or Premium (the use-case table below says "Premium or Flex" for SAP HANA shared files; the source gives both and does not reconcile them, see Notes).
- NetApp Cloud Volumes ONTAP: you deploy and manage it yourself on a Compute Engine instance.

Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/filestore/instances/describe (gcloud 593.0.0 help; a read-only command that does not choose a tier):

```bash
gcloud filestore instances describe NAME --location=us-central1-c
```

## Options / Props

### File sharing solutions by SAP use case

| Use case | Purpose | Recommended solutions |
| --- | --- | --- |
| Interface directory | General storage location used by SAP and other software systems to pass files between servers | Filestore Regional or Zonal; NetApp Cloud Volumes ONTAP; Google Cloud NetApp Volumes (Flex, Standard, Premium or Extreme) |
| SAP transport directory | Shared application files in distributed or HA deployments, or transporting SAP files and updates between environments | Filestore Regional or Zonal; NetApp Cloud Volumes ONTAP; Google Cloud NetApp Volumes (Flex, Standard, Premium or Extreme) |
| Backup directory | Centralized storage location for backups | Filestore Regional or Zonal; NetApp Cloud Volumes ONTAP; Google Cloud NetApp Volumes (Standard, Premium or Extreme); Cloud Storage by using the Backint feature of Google Cloud's Agent for SAP |
| SAP HANA scaleout system directory | Used within a single zone by SAP HANA scaleout systems to share binaries and configuration files between nodes | Filestore Regional or Zonal; NetApp Cloud Volumes ONTAP; Google Cloud NetApp Volumes (Premium or Extreme) |
| SAP HANA shared files | Shared binaries and configuration files used by the SAP HANA nodes | Filestore Regional or Zonal; NetApp Cloud Volumes ONTAP; Google Cloud NetApp Volumes (Premium or Flex) |
| SAP HANA data and log persistence | Persistence of `/hana/data` and `/hana/log` | Google Cloud NetApp Volumes (Premium or Extreme); NetApp Cloud Volumes ONTAP HA pair |

### Features supported by each file sharing solution

| Feature | Filestore Zonal | Filestore Regional | NetApp Cloud Volumes ONTAP | Google Cloud NetApp Volumes |
| --- | --- | --- | --- | --- |
| Disaster recovery | Asynchronous instance replication or backup restore | Asynchronous instance replication or backup restore | Automated with Snapmirror | Cross-region or cross-zone volume replication |
| High availability | Zonal service, 99.9% SLA | Multi-zonal service, 99.99% SLA | Multi-zone HA solution; 99.99% SLA for only the Google Cloud infrastructure | Flex as a regional service with 99.99% SLA; Premium or Extreme as a zonal service with 99.95% SLA; Flex as a zonal service with 99.9% SLA |
| Snapshots/Backup | Yes | Yes | Yes | Yes |
| Managed service | Yes | Yes | No | Yes |
| Protocols | NFSv3, NFSv4.1 | NFSv3, NFSv4.1 | NFSv3, NFSv4.1, SMB, iSCSI | NFSv3, NFSv4.1, SMB, iSCSI |
| Regional replication | Yes | Yes | With Snapmirror | Yes |
| Regional availability | In supported regions | In supported regions | All regions | In supported regions |
| RPO for disaster recovery (note 1) | About 30 minutes, with instance replication | About 30 minutes, with instance replication | As low as 15 minutes | As low as 10 minutes for cross-region replication |
| Minimum storage | See the Filestore Zonal tier | See the Filestore Regional tier | 100 GB volume with 638 GB system disk | See the NetApp Volumes service levels |
| Throughput performance (note 2) | See the Filestore Zonal tier | See the Filestore Regional tier | Configuration dependent; see NetApp documentation | See NetApp Volumes volume performance sizing |
| Support provider | Google Cloud | Google Cloud | NetApp for NetApp software, and Google Cloud for the infrastructure | Google Cloud |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/filers-for-sap (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Lifecycle (verbatim): "NetApp Cloud Volumes Services (CVS) for Google Cloud has reached its end of support." (https://docs.cloud.google.com/sap/docs/filers-for-sap, retrieved 2026-11-30)
- Note 1: the RPO times are approximate and depend on system and network configuration, backup intervals and recovery procedures.
- Note 2: with Filestore Zonal and Regional tiers, throughput scales with allocated capacity; you can also configure custom performance.
- Source inconsistency: the source says NetApp Volumes SAP HANA shared files can use "Flex, Standard or Premium" in the prose and "Premium or Flex service level" in the use-case table; both are kept.
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/filestore/instances/describe (gcloud 593.0.0 help). The page recommends the Regional tier, but the gcloud 593.0.0 help for `filestore instances create` has no example with `--tier=REGIONAL` (its only Enterprise example is for a tier the help describes as "Enterprise instance. Use REGIONAL instead whenever possible."), so the `create` example is not used and a read-only `describe` example is shown instead.
- Filestore, NetApp Volumes and Cloud Storage themselves are covered by the gcp-storage skill.

## Related

- [resilience-for-sap.md](./resilience-for-sap.md)
- [checklist-sap-netweaver.md](./checklist-sap-netweaver.md)
- [overview-of-sap-on-google-cloud.md](./overview-of-sap-on-google-cloud.md)
