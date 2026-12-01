---
source: https://docs.cloud.google.com/sap/docs/sap-lama-connector-planning
---

# Connector for LaMa planning: operations enabled, architecture and requirements

Planning guide for the Google Cloud Connector for SAP Landscape Management (Connector for LaMa), which enables a Cloud Manager function for Google Cloud in SAP Landscape Management, Enterprise Edition. Covers the operations the connector enables, architecture, software requirements, the requirements for the managed landscape and authentication.

Google Cloud provides the Connector for LaMa free of charge; you must obtain all licenses required for SAP Landscape Management from SAP. The guide does not include instructions for installing, configuring or operating SAP Landscape Management (see the SAP Help Portal). For SAP's configuration and support information for the connector, see [SAP Note 3078321](https://launchpad.support.sap.com/#/notes/3078321).

## Signature / Usage

### Operations the connector enables

- SAP system and instance operations: prepare, unprepare; relocation; SAP system start and stop including virtual hosts.
- System provisioning: SAP System Clone and System Copy, and SAP System Refresh and Database Refresh, all by the storage-based copy procedure based on snapshots of Compute Engine persistent disks.
- Creating SAP HANA system replication tiers by the storage-based copy procedure.

### Architecture

SAP Landscape Management is installed on a server and connects to the managed landscape over the network. Systems and hosts on Google Cloud are managed directly and through Google Cloud APIs; storage is managed through APIs only. A managed virtual host needs these SAP Host Agent components: `sapacosprep`, database library, custom exit and platform library; the SAP Adaptive Extensions component HANA operations; and the Connector for LaMa storage library and platform library. Managed applications can be SAP NetWeaver ABAP or Java applications, SAP HANA, and custom applications.

### Recommendations for managed resources

- Deploy SAP systems managed by SAP Landscape Management according to SAP adaptive design or enablement principles; run them on SAP-certified Compute Engine machine types; run SAP HANA databases on dedicated VMs.
- Network: install each SAP and database instance by using a logical hostname with a dedicated virtual IP address (VIP); virtual hostnames must resolve to VIPs for forward and reverse lookup; DNS requires A (address) records and CNAME records are not supported; VIPs are based on Google Cloud alias IP ranges and can be bonded to a network interface on any VM instance within a region; VIPs must be activated in the OS on the primary network interface; Google Cloud provides the operation definitions `AcActivateIP` and `AcDeactivateIP` to handle IPs in the OS.
- Storage and mount points: configure mount points that contain data of an SAP system or database instance only for that system or instance (do not share them with another system on the same VM), and configure them to support the Prepare, Unprepare and Relocation scenarios.

### Authentication and access control

Google Cloud service accounts identify programs like the Connector for LaMa and control which resources they can access. The resources SAP Landscape Management can operate on are determined by the permissions of the roles assigned to the service account.

- The `Compute Admin` predefined IAM role and the Compute Engine default service account for VMs each contain all permissions the connector requires, plus additional ones it does not need. For the strictest access control, create a separate, dedicated service account and grant only the minimum permissions needed.
- If the connector is installed on a Compute Engine VM, by default it uses the service account of the VM, with the same project-level permissions as all other programs that use it. If SAP Landscape Management is not running on a Compute Engine VM, you must create a service account for the connector in the project that contains the managed SAP systems.
- For a dedicated service account you also create a service account key; you copy and paste the key file contents into SAP Landscape Management when you configure the Cloud Manager for Google Cloud. Rotate keys regularly to protect against unauthorized access.

The connector's operation definitions and scripts are installed on each managed VM with the install script (shown in the deployment page):

Snippet taken from https://docs.cloud.google.com/sap/docs/sap-lama-connector-deployment

Run it on the managed VM, from the directory into which you extracted `gcp-connectorversion.tar` (the Connector for LaMa download package, see the deployment page):

```bash
sudo bash install.sh
```

## Options / Props

### SAP software requirements

| Software | Requirements |
| --- | --- |
| SAP Landscape Management | Enterprise Edition, 3.0 Support Package (SP) 15 or later |
| SAP NetWeaver Application Server for Java | 7.50 SP 15 or later |
| SAP Host Agent | 7.21 PL51 or later; support for duplicate IP addresses requires 7.21 PL54 or later (SAP Note 2219592 - Upgrade Strategy of SAP Host Agent; SAP Note 2659101 - SAP HostAgent versions with SAP Landscape Management) |
| SAP Adaptive Extension | S1.0 EXT PL61 or later; support for duplicate IP addresses requires S1.0 EXT PL65 or later (SAP Adaptive Extensions documentation; SAP note 1759181 - Installation of SAPACEXT.SAR; SAP note 1808793 - SAP Adaptive Extension Improvements and Fixes) |

### Connector for LaMa software requirements

| Software | Requirements |
| --- | --- |
| Connector for LaMa | Version 2.3.0 or later |
| Operation definitions and scripts | Linux: Connector for LaMa version 2.3.0 or later. Windows: version 2.3.0 or later. The download package includes the operation definitions `AcActivateIP` and `AcDeactivateIP` with scripts, which are SAP Host Agent components that let SAP Landscape Management activate and deactivate Virtual IP addresses in alias IP ranges in the local OS. Install on each VM managed by SAP Landscape Management |
| OS storage libraries for sapacosprep | Linux: version 2.3.0 or later. Windows: version 2.3.0 or later. The storage library is an extension of the SAP Host Agent that lets SAP Landscape Management trigger OS-level storage operations in VM instances on Google Cloud; deploy it on each managed Compute Engine VM |

### Managed Google Cloud resources

| Resource | Description |
| --- | --- |
| VM instances | Compute Engine VM instances supported by SAP (see SAP Note 2456432 - SAP Applications on Google Cloud: Supported Products and Google Cloud machine types; for SAP HANA see the Certified and supported SAP HANA hardware directory) |
| Operating systems | (RHEL 7.7 for SAP is shown as Deprecated / Discontinued in the OS support table, see Notes) Linux: RHEL for SAP 7.7, 7.9, 8.1, 8.2, 8.4, 8.6; SLES for SAP 12 SP5, SLES for SAP 15 SP1 and SP2. Windows Server: 2019 Datacenter edition, 2016 Datacenter edition |
| Storage | Compute Engine zonal Persistent Disks (Standard and SSD): directly mounted PD without OS-level LVM and no partitioning; directly mounted PD without OS-level LVM and with partitioning; managed by OS-level LVM (only one Logical Volume per Volume Group). The storage layout should follow SAP Adaptive Design principles. NFS storage: SAP Landscape Management can manage only local NFS servers hosted on the same VM as a Central Services instance (SAP Note 2628497 - Mount SAN volumes via NFS in SAP Landscape Management) and client mount operations for NFS storage from services such as those in File sharing solutions for SAP on Google Cloud |

### Managed SAP resources

| Resource | Requirements |
| --- | --- |
| SAP NetWeaver based systems (ABAP or Java) | RHEL for SAP 7.7, 7.9, 8.1, 8.2, 8.4; SLES for SAP 12 SP5, SLES for SAP 15 SP1 and SP2; Windows Server Datacenter Edition 2019, 2016 |
| Database servers | SAP ASE: RHEL for SAP 7.7, 7.9, 8.1, 8.2, 8.4; SLES for SAP 12 SP5, SLES for SAP 15 SP1 and SP2; Windows Server Datacenter Edition 2019, 2016. SAP HANA: RHEL for SAP 7.7, 7.9, 8.1, 8.2, 8.4; SLES for SAP 12 SP5, SLES for SAP 15 SP1 and SP2; running on dedicated database VMs |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/sap-lama-connector-planning (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/sap/docs/sap-lama-connector-deployment (retrieved 2026-11-30; the `install.sh` snippet, CC BY 4.0, code samples Apache 2.0)
- The source page has no code block; the snippet is borrowed from the deployment guide of the same product. The install script copies the OS storage library and operation files into the directory of the active SAP Host Agent and runs as root (`sudo`) on each managed VM; try it on a non-production VM first.
- Source inconsistency: the managed Google Cloud resources table lists RHEL for SAP 7.7, 7.9, 8.1, 8.2, 8.4, 8.6 for operating systems, while the managed SAP resources table lists RHEL for SAP 7.7, 7.9, 8.1, 8.2, 8.4 (no 8.6).
- Source inconsistency: the OS lists in the three resource tables above include RHEL for SAP 7.7 as the source writes them, while the OS support table for SAP NetWeaver (https://docs.cloud.google.com/sap/docs/netweaver-os-support, collected as netweaver-os-support in the netweaver-planning category) shows RHEL 7.7 for SAP as Deprecated / Discontinued. Check that table before choosing an OS for a new managed system.
- SAP Notes need an SAP user account and cannot be checked here; only the source's own sentences are given.
- The source says the Connector for LaMa download requires contacting Cloud Customer Care (see the deployment page).
- Compute Engine, persistent disks and service accounts are covered by the gcp-compute and gcp-foundation skills.

## Related

- [sap-lama-connector-planning-operations.md](./sap-lama-connector-planning-operations.md)
- [sap-lama-connector-deployment.md](./sap-lama-connector-deployment.md)
- [netweaver-operations-guide.md](./netweaver-operations-guide.md)
