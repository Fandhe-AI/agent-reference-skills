---
source: https://docs.cloud.google.com/sap/docs/netweaver-on-bms-planning
---

# SAP NetWeaver on Bare Metal Solution: planning

Planning guide for running SAP NetWeaver on Bare Metal Solution servers, which are certified by SAP for SAP NetWeaver; with Bare Metal Solution you can run SAP NetWeaver with Oracle databases. Bare Metal Solution is a managed solution with purpose-built bare-metal servers and related infrastructure in regional extensions co-located with and connected to Google Cloud through a managed, high-performance, low-latency connection. This guide covers only aspects unique or relevant to SAP NetWeaver and SAP applications. The Bare Metal Solution product documentation is covered by the `gcp-compute` skill (https://docs.cloud.google.com/bare-metal/docs).

## Signature / Usage

For new SAP NetWeaver deployments, instead of Bare Metal Solution servers, the source recommends Compute Engine C3 or C4 machine types (https://docs.cloud.google.com/compute/docs/general-purpose-machines). For running NetWeaver on Compute Engine, including the hybrid architecture below, see the SAP NetWeaver planning guide (https://docs.cloud.google.com/sap/docs/netweaver-planning-guide). SAP's support statement is in [SAP Note 3000343 - SAP Applications on Google Cloud: Supported Products on Google Cloud Bare Metal Solutions](https://launchpad.support.sap.com/#/notes/3000343).

### Your responsibilities

After Google Cloud configures and provides the servers, you are responsible for licensing, installation, and maintenance of any software such as SAP NetWeaver, the SAP applications, and the database software (https://cloud.google.com/bare-metal/docs/bms-planning#your_responsibilities_in_a_environment).

### Regional availability, certified servers and operating systems, databases

Bare Metal Solution servers certified for SAP applications are available only in Bare Metal Solution region extensions, which are not available for every Google Cloud region (https://docs.cloud.google.com/bare-metal/docs/bms-planning#regional_availability). SAP lists the certified servers in SAP Note 3000343 (tables below). If you need an OS that is not in the OS table, contact Google Cloud Sales (https://cloud.google.com/contact). To run SAP applications with extra-large SAP HANA instances (up to 24 TB) or with Oracle database servers, use Compute Engine bare metal machine types such as X4 (https://cloud.google.com/bare-metal and https://docs.cloud.google.com/sap/docs/sap-hana-planning-guide#bare-metal-machines-for-hana).

### Storage

When you order Bare Metal Solution servers you also order the block and file storage you need (https://docs.cloud.google.com/bare-metal/docs/bms-planning#storage, https://docs.cloud.google.com/bare-metal/docs/bms-nfs#understand-nfs-for-bare-metal-solution). After you receive the server, configure the required `/usr/sap` and `/sapmnt` volumes; on Linux also format and mount the swap disk. When calculating the storage amount, include storage for backups and snapshots.

### Backups and snapshots

Use Cloud Storage for persistent storage of SAP NetWeaver backups. Backup solutions in the Bare Metal Solution environment: Backup and DR Service for all Bare Metal Solution systems, application, and database servers, and third-party backup solutions that SAP supports.

Snapshots are local copies only; multi-regional replication is not supported. By default Bare Metal Solution takes daily snapshots of the boot disk and operating system LUN at no cost, retained for seven days. You can order snapshots of other volumes (and the storage to hold them) only when you order the servers.

### Networking

The networking setup is basically the same as for other Bare Metal Solution workloads (https://docs.cloud.google.com/bare-metal/docs/bms-planning#bms-networking). Enabling Cloud Interconnect, internet access, and access to Google Cloud APIs are covered in the Bare Metal Solution documentation. You set up your own DNS server and access to an NTP server (you can use the Google Cloud NTP server or one of your choosing). Access to the Google Cloud NTP server is configured like on Compute Engine (https://docs.cloud.google.com/compute/docs/instances/managing-instances#configure-ntp), but you first set up private access to the Google Cloud APIs.

### IAM service accounts

Before an application on a Bare Metal Solution server can access Google Cloud products or services, create an IAM service account in the project for authentication and access management, create a key for it, and grant roles. For an HA configuration of SAP NetWeaver on Linux, create a service account for the `fence_gce` agent. You store the service account key on your Bare Metal Solution server and specify its path when you configure the agent (IAM overview: https://docs.cloud.google.com/iam/docs/overview).

### Monitoring: Google Cloud's Agent for SAP

As mandated by SAP, to get SAP support and let SAP meet its SLAs, you must install Google Cloud's Agent for SAP on all Compute Engine instances and Bare Metal Solution servers that run any SAP system ([SAP Note 2456406 - SAP on Google Cloud Platform: Support Prerequisites](https://launchpad.support.sap.com/#/notes/2456406)). **Version 3.16 (latest)** of the agent succeeds Google Cloud's monitoring agent for SAP NetWeaver version 2, monitoring agent for SAP HANA version 2, and the Cloud Storage Backint agent for SAP HANA, and includes the optional feature *Backint based backup and recovery for SAP HANA*. You can opt in to features that enable products such as Workload Manager (https://docs.cloud.google.com/workload-manager/docs/overview; Workload Manager belongs to the `gcp-devops` skill). Install it on the host alongside the SAP system (https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/install-config-on-bms). To check that the agent runs on the server (command from the deployment guide):

```bash
systemctl status google-cloud-sap-agent
```

## Options / Props

### Supported architectures with database servers on Bare Metal Solution

| Architecture | Description |
| --- | --- |
| Hybrid | The database server runs in the Bare Metal Solution environment, the SAP application servers run on Google Cloud. Recommended for its flexibility and lower cost |
| All-metal | All application servers run in the same Bare Metal Solution environment as the database server. Consider it if the workload needs lower latency between the database and applications than the Partner Interconnect connection can provide, or if the database server requires the application servers to run on the same platform. Typical layout: primary site with application servers and database server in one regional extension, and a second regional extension as disaster recovery site; replication between them passes through the Google Cloud network |

### Certified machine types (SAP NetWeaver)

| Bare Metal Solution server | CPU cores | vCPUs | Sockets | Memory | CPU platform |
| --- | --- | --- | --- | --- | --- |
| **General-purpose server** | | | | | |
| `o2-standard-16-metal` | 8 | 16 | 2 | 192 GB | Intel Cascade Lake |
| `o2-standard-32-metal` | 16 | 32 | 2 | 384 GB | Intel Cascade Lake |
| `o2-standard-48-metal` | 24 | 48 | 2 | 768 GB | Intel Cascade Lake |
| `o2-standard-112-metal` | 56 | 112 | 2 | 1.5 TB | Intel Cascade Lake |
| **High-memory general-purpose server** | | | | | |
| `o2-highmem-224-metal` | 112 | 224 | 4 | 3 TB | Intel Cascade Lake |

### Certified operating systems

| Operating system | Version certified by SAP | Availability for SAP NetWeaver on Bare Metal Solution |
| --- | --- | --- |
| **RHEL for SAP** | 7.6 | No |
| **RHEL for SAP** | 7.7 | No |
| **RHEL for SAP** | 7.9 | No |
| **RHEL for SAP** | 8.0 | No |
| **RHEL for SAP** | 8.1 | Yes. The image code is `RHEL81SAP`. |
| **RHEL for SAP** | 8.2 | No, but you can upgrade to it from 8.1. |
| **RHEL for SAP** | 8.4 | No, but you can upgrade to it from 8.1. |
| **RHEL for SAP** | 8.6 | No, but you can upgrade to it from 8.1. |
| **RHEL for SAP** | 9.0 | No. Contact Google Cloud Sales. |
| **SLES for SAP** | 12 SP4 | No |
| **SLES for SAP** | 12 SP5 | Yes. The image code is `SLES12SP5SAP`. |
| **SLES for SAP** | 15 | No |
| **SLES for SAP** | 15 SP1 | No |
| **SLES for SAP** | 15 SP2 | Yes. The image code is `SLES12SP5SAP`. |
| **SLES for SAP** | 15 SP3 | No, but you can upgrade to it from 15 SP2. |
| **SLES for SAP** | 15 SP4 | No, but you can upgrade to it from 15 SP2. |

### Agent for SAP requirements on Bare Metal Solution

| Item | Requirement |
| --- | --- |
| Databases | The agent is required when you run SAP NetWeaver connected to SAP Adaptive Server Enterprise (ASE), SAP MaxDB, or IBM Db2. Oracle databases are not supported with Google Cloud's Agent for SAP on Bare Metal Solution servers |
| SAP Host Agent | The SAP Host Agent with the `saposcol` program is required on any host that runs an SAP system; it is installed automatically with new SAP system instances on SAP kernel 7.20 or higher (the source writes `saposcol program`) |
| Operating system | Supported on Bare Metal Solution servers running Linux; installing the agent is not supported on servers running Windows |
| Pre-packaged images | The agent is packaged with all RHEL "for SAP" images and with SLES 15 SP4 for SAP and later versions |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/netweaver-on-bms-planning (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/sap/docs/netweaver-on-bms-deployment (the `systemctl status google-cloud-sap-agent` command); the planning page has no code block of its own.
- Maintenance: Google Cloud coordinates the scheduling of planned maintenance on your Bare Metal Solution servers with you and does not proceed without your approval; for urgent, unplanned maintenance it notifies you as soon as reasonably possible.
- Ordering: Bare Metal Solution servers are special order items that must be ordered before you need them; you cannot order or provision them for SAP NetWeaver through the Google Cloud console but must contact Google Cloud Sales (https://cloud.google.com/contact). Determine the SAP workload requirements before ordering (the sales representative can help; networking information for the order: https://docs.cloud.google.com/bare-metal/docs/bms-planning#bms-reqrd-ntwk-info). When the servers are ready you receive the IP address and credentials to log on; confirm the server, operating system, and storage match the order before preparing the SAP NetWeaver installation.
- Support: for issues with Google Cloud infrastructure or services contact Customer Care (https://console.cloud.google.com/support); if Customer Care finds the problem in your SAP systems you are referred to SAP Support. For SAP product issues log the request with SAP support (https://support.sap.com/support-programs-services/about/getting-started.html); SAP transfers infrastructure issues to the component `BC-OP-LNX-GOOGLE` or `BC-OP-NT-GOOGLE`. Support plan requirements: https://docs.cloud.google.com/sap/docs/getting-support and [SAP Note 2456406 - SAP on Google Cloud Platform: Support Prerequisites](https://launchpad.support.sap.com/#/notes/2456406) (an SAP user account is required).
- The source shows an architecture diagram of the all-metal layout.
- The C3 / C4 recommendation appears twice in the source (page top and before the machine type table).
- Source inconsistency: the source says "with Bare Metal Solution you can run SAP NetWeaver with Oracle databases" but also "To run SAP applications with extra-large SAP HANA instances (up to 24 TB) or with Oracle database servers, use Compute Engine bare metal machine types such as X4"; it also says Oracle databases are not supported with Google Cloud's Agent for SAP on Bare Metal Solution servers. Confirm the Oracle placement with Google Cloud Sales.
- Source inconsistency: the source lists SLES 15 SP2 with the image code `SLES12SP5SAP`, the same code as SLES 12 SP5; the code is copied as written.
- Compute Engine machine types and Bare Metal Solution product documentation belong to the `gcp-compute` skill; Backup and DR belongs to `gcp-storage`; IAM service accounts belong to `gcp-foundation`.

## Related

- [netweaver-on-bms-planning-ha-dr.md](./netweaver-on-bms-planning-ha-dr.md)
- [netweaver-on-bms-deployment.md](./netweaver-on-bms-deployment.md)
- [netweaver-on-bms-deployment-ha.md](./netweaver-on-bms-deployment-ha.md)
