---
source: https://docs.cloud.google.com/migration-center/docs/target-assets-requirements
---

# Target Server Requirements for the Discovery Client

The physical machines and VMs that the discovery client collects data from are called target servers in Migration Center. This page lists the configuration that target servers must have, depending on the OS type and the collection method (Windows WMI, Linux SSH, VMware vCenter).

## Signature / Usage

### Linux machines

The discovery client connects over SSH with credentials you provide. The `mcdc` CLI, a separate tool, collects over SSH with this command from the guest discovery guide:

```bash
./mcdc discover ssh IP_HOSTNAME
```

### Windows machines

You provide the discovery client with authentication credentials for the operating system; it scans over WMI.

### VMware vCenter

You provide the credentials required to access vCenter and the vCenter URL; optionally the vCenter Inventory Path limits the collection scope. The data you collect depends on the statistics settings in vCenter: after the statistics level is changed in vCenter, it might take several hours for performance data to become available.

## Options / Props

### Windows requirements

| Requirement |
| --- |
| WMI (Windows Management Instrumentation) Service is running. |
| Windows Firewall allows Remote WMI from the discovery client (TCP port 135 and dynamic ports 49152-65535 for Windows Server 2008 and later; see [discovery-client-overview-and-setup.md](../migration-center-overview-discovery/discovery-client-overview-and-setup.md)). The source also allows Windows Firewall to be disabled instead, which removes the protection for all ports. |
| The discovery client must be able to connect to each asset. |
| An account with administrator rights to the operating system. |

### Linux requirements

| Requirement |
| --- |
| SSH enabled with support for RSA and DSA in PEM format, and ECDSA 256/384/521, ED25519 in OpenSSL or PEM formats. |
| The discovery client must be able to connect to each asset. |
| An account with user-level access (no sudo or root privileges required; root access collects more data, see the privilege table in [mcdc-guest-discovery.md](../migration-center-overview-discovery/mcdc-guest-discovery.md)). |

### vCenter statistics levels

| Level | Exposes |
| --- | --- |
| Level 1 | Only CPU and memory performance (default). |
| Level 2 | The network performance. |
| Level 3 | Input/output operations per second (IOPS). |
| Level 4 | All the available metrics. |

Levels 1 and 2 let you collect partial data about your infrastructure; level 3 lets you collect everything needed to generate a complete total cost of ownership (TCO) report.

### VMs running on vCenter

| Requirement |
| --- |
| You can add up to 100 vCenter sources (URL + inventory path). |
| The machine running the discovery client must be able to connect to your vCenter and ESX hosts, including opening all necessary ports in firewall rules and network connectivity between the discovery client host machine and target vCenter server and ESX hosts. |
| The vSphere vCenter server must be version 5.5 or later. |
| The vSphere vCenter server must support TLS version 1.2 or later. |
| The username you pass to the discovery client must have read privileges on one or more VMs; the discovery client only discovers VMs accessible to that user. The read privilege is typically assigned to all roles except `No Access`. |
| The username must have read privileges on the host ESX; with multiple ESX servers, read privileges are required for every ESX that hosts a discovered VM. |
| The user running the discovery client must have read, write, execute privileges on the machine running the discovery client. |

## Notes

- Adapted from the official docs: the source writes "Windows Firewall is disabled. Alternatively, a firewall exception to allow for Remote WMI."; the table leads with the exception, with the ports from the source's firewall table on the installation requirements page (https://docs.cloud.google.com/migration-center/docs/installation-requirements). Windows targets also need an account with administrator rights to the operating system; Linux targets need only user-level access, but some data is collected only with root.
- HP-UX, AIX, Solaris, FreeBSD and other UNIX-like systems are not supported.
- Snippet taken from https://docs.cloud.google.com/migration-center/docs/run-guest-discovery (the `mcdc discover ssh` command of the `mcdc` CLI).
- Source inconsistency: the guest discovery page also shows the Windows form `mcdc.exe discover ssh IP_HOSTNAME` (default mode), while it says "If you're using the `mcdc` CLI on a Windows machine, only **embedded** mode is supported." (see [mcdc-guest-discovery.md](../migration-center-overview-discovery/mcdc-guest-discovery.md)).
- Deprecated: "Migration Center discovery client v5 reached end of sale on July 30, 2024, and was shut down on June 30, 2025." (https://docs.cloud.google.com/migration-center/docs/deprecations.md.txt, retrieved 2026-11-30). The requirements here are for the current discovery client (the source: "The physical machines and VMs that the discovery client collects data from"); the `mcdc` CLI has its own credential notes on the guest discovery page.
- For the credentials, see the Migration Center documentation on creating and managing credentials; installation requirements are on a separate page.
- Source: https://docs.cloud.google.com/migration-center/docs/target-assets-requirements (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [troubleshoot-discovery-client.md](./troubleshoot-discovery-client.md)
- [file-import-errors.md](./file-import-errors.md)
