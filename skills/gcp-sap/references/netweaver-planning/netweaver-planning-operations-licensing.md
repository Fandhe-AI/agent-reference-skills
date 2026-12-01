---
source: https://docs.cloud.google.com/sap/docs/netweaver-planning-guide
---

# SAP NetWeaver on Google Cloud planning guide: monitoring, scale-out, migration, licensing and support

Planning guidance for monitoring with Google Cloud's Agent for SAP, scale-out of SAP NetWeaver application servers, migrating an existing system, licensing (SAP, Microsoft, Linux) and support.

## Signature / Usage

### Monitoring with Google Cloud's Agent for SAP

As mandated by SAP, to get support from SAP and to enable SAP to meet its service-level agreements (SLAs), you must install Google Cloud's Agent for SAP on all Compute Engine instances and Bare Metal Solution servers that run any SAP system. Support prerequisites: [SAP Note 2456406 - SAP on Google Cloud Platform: Support Prerequisites](https://launchpad.support.sap.com/#/notes/2456406).

- Version 3.16 (latest at retrieval, 2026-11-30) of Google Cloud's Agent for SAP is the successor of Google Cloud's monitoring agent for SAP NetWeaver version 2, monitoring agent for SAP HANA version 2, and the Cloud Storage Backint agent for SAP HANA. In addition to metric collection it includes the optional feature Backint based backup and recovery for SAP HANA.
- You can opt in to these features to enable products and services such as Workload Manager for your SAP workloads.
- SAP Host Agent, with the `saposcol` program, is required on any host that runs an SAP system. It is installed automatically during installation of new SAP system instances with SAP kernel 7.20 or higher.
- Install the agent on the host alongside the SAP system (see Install the agent on a Compute Engine instance in the Agent for SAP guide).
- Google Cloud's Agent for SAP is packaged with the OS images for: RHEL, all "for SAP" images; SLES, SLES 15 SP4 for SAP and later versions.

To verify that the agent is running, connect to the instance over SSH and run the following; the output contains `active (running)` if the agent is functioning properly.

Snippet taken from https://docs.cloud.google.com/sap/docs/netweaver-ha-config-sles-tf

```bash
systemctl status google-cloud-sap-agent
```

### Scale-out of SAP NetWeaver application servers

SAP supports a scale-out architecture that uses multiple application servers for a higher workload.

- Windows Server: you can use Active Directory running on a VM as a domain controller, or connect Compute Engine VMs to your on-premises Active Directory domain controller using VPN.
- In a scale-out configuration, nodes must access a shared file system. For Windows Server, specify where the shared file system is mounted during installation through the SAP installer. For Linux, use NFS as the fileshare on the NetWeaver binaries/profiles disk of the central system (`/sapmnt/[SID]`, where `[SID]` is the system ID).
- File sharing solutions for SAP NetWeaver: see File sharing solutions for SAP on Google Cloud.

### Migrating an existing SAP NetWeaver system

Migrating a system of any significant scale requires careful planning and step-by-step migration to avoid losing consistency between components. Follow SAP standard migration practices (system copy and migration): when source and target systems use the same OS and database system, use homogeneous system copy; when they use a different OS or database system, use heterogeneous system copy.

### Licensing

- SAP: running SAP on Google Cloud requires you to bring your own license (BYOL). After you deploy SAP NetWeaver on Google Cloud, you must install your permanent SAP NetWeaver license before the temporary license expires.
- Microsoft Windows Server and SQL Server: pay-as-you-go (hourly VM cost includes licensing, used by Google Cloud public images that include Windows Server, with or without SQL Server) or BYOL (lower VM costs, but you must migrate an existing license or purchase your own). Windows Server and SQL Server are premium images; prices for premium images are in addition to charges for the machine type.
- Linux (SLES or RHEL): pay-as-you-go (used by Google Cloud public images that include SLES or RHEL) or BYOL. SLES and RHEL are premium images with prices in addition to the machine type charges.

### Support

For issues with Google Cloud infrastructure or services, contact Customer Care. If Customer Care determines that the problem resides in your SAP systems, you are referred to SAP Support. For SAP product-related issues, log the request with SAP support; SAP evaluates the ticket and, if it appears to be a Google Cloud infrastructure issue, transfers it to the component `BC-OP-LNX-GOOGLE` or `BC-OP-NT-GOOGLE`. You must meet the minimum support plan requirements before you can receive support for SAP systems and the Google Cloud infrastructure and services they use.

## Options / Props

### SAP Notes named in the guide

| SAP Note | Title as written in the source |
| --- | --- |
| [2456432](https://launchpad.support.sap.com/#/notes/2456432) | SAP Applications on Google Cloud: Supported Products and Google Cloud machine types |
| [2456406](https://launchpad.support.sap.com/#/notes/2456406) | SAP on Google Cloud Platform: Support Prerequisites (an SAP user account is required) |
| [2446441](https://me.sap.com/notes/2446441) | Linux on Google Cloud Platform (IaaS): Adaption of your SAP License |
| [2456953](https://me.sap.com/notes/2456953) | Windows on Google Cloud Platform (IaaS): Adaptation of your SAP License |
| [2139358](https://launchpad.support.sap.com/#/notes/2139358) | Effect of changes in licensing terms of SQL Server |

### Licensing models

| Software | Pay-as-you-go | BYOL |
| --- | --- | --- |
| Microsoft Windows Server and SQL Server | Hourly VM cost includes licensing; Google manages licensing logistics with Microsoft | Lower VM costs; migrate an existing license or purchase your own (pay up front, less flexibility) |
| SLES or RHEL | Hourly VM cost includes licensing; used by public images with SLES or RHEL | Lower VM costs; migrate an existing license or purchase your own (pay up front, less flexibility) |
| SAP | — | Running SAP on Google Cloud requires you to bring your own license (BYOL) |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/netweaver-planning-guide (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/sap/docs/netweaver-ha-config-sles-tf (retrieved 2026-11-30; the `systemctl` snippet above, CC BY 4.0, code samples Apache 2.0)
- The source page has no code block; the snippet is borrowed from the Terraform HA guide of the same product, which uses it to verify Google Cloud's Agent for SAP. The guide there says that if the agent is not running you should restart it (see the Agent for SAP operations guide).
- SAP Notes need an SAP user account and cannot be checked here; only the source's own sentences are given.
- Agent for SAP installation and operation are documented in the agent-for-sap categories of this skill.
- The guide's "What's next" points to the Linux and Windows deployment guides, the HA planning guide, the DR planning guide and the NetWeaver operations guide (official URLs: https://docs.cloud.google.com/sap/docs/netweaver-deployment-guide-linux, https://docs.cloud.google.com/sap/docs/netweaver-deployment-guide-windows, https://docs.cloud.google.com/sap/docs/netweaver-ha-planning-guide, https://docs.cloud.google.com/sap/docs/netweaver-dr-on-gcp, https://docs.cloud.google.com/sap/docs/netweaver-operations-guide).

## Related

- [netweaver-planning-overview.md](./netweaver-planning-overview.md)
- [netweaver-planning-databases-storage.md](./netweaver-planning-databases-storage.md)
- [netweaver-planning-network-security.md](./netweaver-planning-network-security.md)
- [netweaver-ha-planning-guide.md](./netweaver-ha-planning-guide.md)
- [netweaver-dr-planning.md](./netweaver-dr-planning.md)
