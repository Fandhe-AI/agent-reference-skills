---
source: https://docs.cloud.google.com/migration-center/docs/discovery-client-cli-overview
---

# Discovery client CLI (mcdc): overview, requirements and download

The Migration Center discovery client CLI (`mcdc` CLI) is an offline tool, with no installation, for Linux and Windows hosts. It runs inventory discovery, guest discovery and IP range scan on physical servers, VM instances and databases, creates offline assessment reports, and does not upload collected data to Google Cloud until you choose to export it to Migration Center.

## Signature / Usage

### Download the CLI

Download the executable for the OS of a machine (physical or VM) that has access to all target assets.

Adapted (not in the official docs): added `-f` to both `curl` calls so an HTTP error is not saved as the executable.

```bash
curl -fO "https://mc-release.storage.googleapis.com/mcdc/$(curl -fs https://mc-release.storage.googleapis.com/mcdc/latest)/mcdc"
chmod +x mcdc
```

Windows with PowerShell and `Invoke-WebRequest`:

```powershell
$ProgressPreference = 'SilentlyContinue'; $version = Invoke-RestMethod -Uri 'https://mc-release.storage.googleapis.com/mcdc/latest'; Invoke-WebRequest -Uri  "https://storage.googleapis.com/mc-release/mcdc/$($version.Trim())/windows/mcdc.exe" -OutFile mcdc.exe
```

### View help

```bash
./mcdc --help
```

Help for a specific command, for example `import`:

```bash
./mcdc discover import --help
```

## Options / Props

### Collection methods

| Method | Description |
|---|---|
| Inventory discovery | Scans and lists VMware VM instances, Amazon EC2 instances, Amazon RDS and Azure Virtual Machine instances (Preview). |
| Guest discovery | Scans VM instances and physical servers: machine configuration, hardware, network, open files, services and processes; also Microsoft SQL Server, PostgreSQL and MySQL databases running on-premises and on AWS. |
| IP range scan | Detects all assets in a network, verifies credentials and scans the detected assets with guest discovery; for several machines in an IP range or an unfamiliar infrastructure. |

### Limitations

| Limit | Value |
|---|---|
| Export of collected data to Migration Center | Up to 10,000 machines |

### Requirements to run the `mcdc` CLI

| Area | Requirement |
|---|---|
| Hardware | 2 CPU cores, 4 GB RAM, 30 GB free space |
| Linux | `glibc` version 2.25 or later: Ubuntu 18 or later, CentOS 8 or later, RHEL 8 or later, Debian 11 or later, openSUSE Leap 15 or later |
| Windows | Windows 10 or later, Windows Server 2016 or later |
| VMware inventory discovery | Connect to vCenter and ESX hosts (open firewall ports); vCenter 5.5 or later with TLS 1.2 or later; the user passed to the CLI has read privileges on the VMs and on the host ESX (every ESX that hosts a discovered VM; typically all roles except `No Access`); the running user has read, write, execute privileges on the CLI machine |
| VMware remote guest scripts | Same as above, plus Guest operation modifications, Guest operation program execution and Guest operation queries on the VM; VM credentials with administrator privileges for a Windows VM; port 443 open from the `mcdc` CLI Linux station to all ESXI hosts |
| SSH collection | SSH access from the CLI host to the target Linux machines; remote SSH collection on Windows machines is not supported |
| IP range scan | Network firewalls allow ICMP requests; unprivileged users can ping from the host, or run `sudo setcap cap_net_raw+ep ./mcdc` before the scan to give the binary the `cap_net_raw` capability |

### Requirements to run the guest collection scripts

| Script | Requirement |
|---|---|
| `mcdc-linux-collect.sh` | CentOS 7, Red Hat Enterprise Linux (RHEL) 8, Ubuntu 14.04, Debian 9 or openSUSE 15, or later; on older versions the script might fail or collect incomplete data |
| `mcdc-windows-collect.ps1` | PowerShell 2.0 or later (not PowerShell Core), and either a GUI shell (not server core) or .NET framework 4.5 or later; all Windows versions greater than or equal to Windows 8 and Windows Server 2012 qualify, as do most Windows 7 and Windows Server 2008 R2 machines |

## Notes

- Corrected from the official docs: "Alternatively, before running an IP range scan, run `sudo setcap cap_net_raw-ep ./mcdc`." — https://docs.cloud.google.com/migration-center/docs/review-collector-cli-requirements. The step is meant to let `mcdc` ping without root, but in the capability text form of cap_from_text(3) the operator `+` adds the listed flags, `-` removes them and `=` sets them (https://man7.org/linux/man-pages/man3/cap_from_text.3.html), so `cap_net_raw-ep` clears the capability; the table writes `cap_net_raw+ep`.
- Source: https://docs.cloud.google.com/migration-center/docs/discovery-client-cli-overview (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/migration-center/docs/review-collector-cli-requirements (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/migration-center/docs/download-collector-cli (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: the source writes `curl -O "https://mc-release.storage.googleapis.com/mcdc/$(curl -s https://mc-release.storage.googleapis.com/mcdc/latest)/mcdc"`.
- The twin shows each command for Linux (`./mcdc`) and Windows (`mcdc.exe`), and also a Command Prompt `curl` download, a direct link (`https://mc-release.storage.googleapis.com/mcdc/current/windows/mcdc.exe`) and the guest collection script downloads (`mcdc-linux-collect.sh`, `mcdc-windows-collect.ps1`); these are omitted here, and the script downloads are in [mcdc-guest-discovery.md](./mcdc-guest-discovery.md). For guest discovery on VMs hosted on AWS and Azure, or on-premises machines without SSH access, download the guest collection script and run it locally.
- Windows: the local database is encrypted by using the Windows Data Protection API; resetting the Windows user password can cause the loss of all locally collected data.
- For sensitive data you can run an offline assessment instead of uploading data to Google Cloud.
- Guest discovery gives better results with a user with administrator rights.
- Downloads from a bucket URL: check the file before running it, and try the tool on a test machine first.

## Related

- [mcdc-cli-management.md](./mcdc-cli-management.md)
- [mcdc-guest-discovery.md](./mcdc-guest-discovery.md)
- [mcdc-ip-range-scan.md](./mcdc-ip-range-scan.md)
