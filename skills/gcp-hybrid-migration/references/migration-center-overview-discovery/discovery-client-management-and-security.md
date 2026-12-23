---
source: https://docs.cloud.google.com/migration-center/docs/manage-discovery-client
---

# Discovery client: management, data collection and security

Maintenance tasks for an installed discovery client (upgrade, client list, analytics, proxy) and how it collects data, what it collects, its performance impact and its security model.

## Signature / Usage

### Upgrade

Download the latest MSI (`https://storage.googleapis.com/mc-release/mcdc/current/windows/mcdc.msi`) and run it as a local administrator on the machine. All data is preserved, including users in the `MCDCUsers` group.

### Review connected clients

In the Console, open **Data import** > **Clients** to list connected clients; click a name for details.

### Analytics and proxy

- Analytics sent to Google: in **Settings**, toggle **Configure Analytics sent to Google**. Events may include request duration and success rate, high-level statistics of background jobs (such as vCenter discovery and IP range scan) and rates of predefined errors, plus the application version.
- Proxy: the client and its Windows services use the default Windows proxy settings. If the `Local System` user does not have the proxy, go to **Settings**, set **Proxy credentials** to Enabled, enter host and port (and credentials if needed), and click **Save proxy credentials**.

### Guest collection script

All guest-level collection runs a collection script on the target machine, which is then fetched as an archive (zip or tar). To run the Linux collection script yourself, the `mcdc` CLI guest discovery guide runs it without root access, after you download and read it (see [mcdc-guest-discovery.md](./mcdc-guest-discovery.md)):

```bash
./mcdc-linux-collect.sh
```

Run it with `sudo` only when you need the data that requires root (the privilege table is on that page).

## Options / Props

### Clients table (Data import > Clients)

| Column | Description |
|---|---|
| Name | The discovery client name. |
| Status | The status of the discovery client. For example, `Offline`. |
| Created | The timestamp when the discovery client was first registered with Migration Center. |
| Last sync time | The last recorded time that the discovery client successfully synchronized data with Migration Center. |
| Version | The version of the discovery client. |
| Errors | A short description of errors preventing the discovery client from connecting; click **View details**. |

### Service, scripts and logs

| Item | Value |
|---|---|
| Windows service | `GoogleMCDC` |
| Process | `mcdc_service.exe` |
| Linux full collection | `https://storage.googleapis.com/mc-release/mcdc/current/mcdc-linux-collect.sh` |
| Linux performance collection | `https://storage.googleapis.com/mc-release/mcdc/current/mcdc-linux-collect-performnace.sh` |
| Windows full collection | `https://storage.googleapis.com/mc-release/mcdc/current/mcdc-windows-collect.ps1` |
| Windows performance collection | `https://storage.googleapis.com/mc-release/mcdc/current/mcdc-windows-collect-performance.ps1` |
| Local logs | `C:\ProgramData\Google\mcdc\logs` (rotated and compressed) |
| Cloud logs | Registered clients also send logs to Google Cloud for support |

The Linux performance script name is spelled `performnace` in the source, while the Windows one is `performance`; which name the bucket serves is not confirmed here, so check the URL before you copy it.

### Collection mechanisms

| Mechanism | Process |
|---|---|
| SSH (Linux) | SSH session with trust-on-first-use host key verification; temporary directory `~/.mcdc-temp/`; copy and run the script; fetch the result archive using SCP; clean up. |
| WMI (Windows) | Remote WMI calls by default. With script-based collection: volatile registry key `HKLM:\SOFTWARE\Google\Collector\data`, temporary directory `C:\temp`, run script, write result to the registry key, copy to the collector machine. |
| VMware Guest Tools (Linux and Windows) | Temporary directory through guest tools; copy and run the script; fetch the archive through guest tools; clean up. |

### Periodic collection

| Type | Frequency | Content |
|---|---|---|
| Full collection | Once a day per server | Hardware, environment, installed software, running processes and more. |
| Performance collection | Every 10 minutes per server | CPU, memory, network and disk utilization. |

### Data collected

| Category | Content |
|---|---|
| System information | Operating system version and release; hardware (CPU, memory, BIOS); network configuration (interfaces, IP addresses, routing tables); storage (drives, partitions, mount points). |
| Installed software and services | Packages and running services, such as web servers (Apache, Tomcat, JBoss) and evidence of SQL Server (Windows script). |
| Application configurations | Configuration files for web servers (IIS, Apache, Tomcat, JBoss, Wordpress). |
| VMware and cloud environment detection | Requests to metadata servers to detect AWS, Google Cloud or vCenter; if in the cloud, metadata such as instance ID and instance type. |
| Performance metrics | CPU, memory, I/O operations, networking. |
| Network connections | Open connections, to show dependencies on network resources. |

## Notes

- Source: https://docs.cloud.google.com/migration-center/docs/manage-discovery-client (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/migration-center/docs/discovery-client-data-and-security (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/migration-center/docs/run-guest-discovery (the non-root run; the source's sentence before it showed the root run `sudo ./mcdc-linux-collect.sh`)
- Performance impact: on Windows the script runs at the lowest priority available through the Threading API; on Linux with a `nice` value of 5. A typical collection takes 5-20 seconds of high single-core CPU usage on an unloaded machine, longer if other workloads are present. The discovery client can prevent collection from specific servers during specific hours, for example peak hours of critical workloads.
- Authentication: SSH, WMI, VMware tools and vCenter connections use their built-in security. SSH allows username-password and key-based authentication (supported key types: https://docs.cloud.google.com/migration-center/docs/target-assets-requirements?version=v6#linux_machines). In SSH, the discovery client verifies target host keys using trust on first use, records each host key in `known_hosts` on first connection, and rejects later connections if that key changes (see [troubleshoot-discovery-client.md](../migration-center-planning-estimates/troubleshoot-discovery-client.md)). Communication with Google Cloud uses a service account with the `roles/migrationcenter.discoveryClient` role binding, created automatically or provided at registration; its private key is encrypted on the machine; all communication is authenticated with it and encrypted using SSL/TLS.
- Encryption: in transit over SSH/WMI and HTTPS; at rest, PII, SPII and secrets are encrypted with the `AES128_GCM` algorithm, with keys stored using the Windows DPAPI.
- Because the client connects to and runs scripts on many VMs, it may trigger EDR or xDR alerts; consider creating exemptions for the specific alerts and devices.
- The source also shows the Console steps for the clients list and the analytics toggle. The performance script link is spelled `mcdc-linux-collect-performnace.sh` in the twin and is kept as written.
- The discovery client is the installed Windows application; the `mcdc` CLI is a separate tool. A discovery run uses real credentials on your hosts, so try the setup on a small test group first.

## Related

- [discovery-client-overview-and-setup.md](./discovery-client-overview-and-setup.md)
- [mcdc-guest-discovery.md](./mcdc-guest-discovery.md)
