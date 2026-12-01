---
source: https://docs.cloud.google.com/sap/docs/netweaver-deployment-linux-manual
---

# SAP NetWeaver manual VM deployment: create the VM and connect

Creates the Compute Engine VM for SAP NetWeaver in the Console (operating system image, name, region and zone, machine type, boot disk, service account and access scopes, availability policy, additional disks, network interface) and then connects to it: SSH for Linux, RDP or remote PowerShell for Windows. Later, after the VM is deployed, Google Cloud's Agent for SAP must also be installed on the VM.

## Signature / Usage

### Create the VM (Console)

1. On the Compute Engine **Images** page, choose a public image. Linux: an image family beginning with `rhel-` (such as `rhel-7-sap-apps`) or `sles-` (such as `sles-12-sp3-sap`). Windows: a public image with a Windows Server version supported by SAP; with SQL Server you can migrate an existing license or use a Compute Engine Windows Server image with SQL Server preinstalled (Windows on Compute Engine). Supported Windows Server and SQL Server versions: SAP Note 2456432 - SAP Applications on Google Cloud: Supported Products and Google Cloud machine types (https://launchpad.support.sap.com/#/notes/2456432).
2. Click **Create instance** and enter a VM name of at most 13 characters (the maximum supported by SAP; SAP note [611361 - Hostnames of SAP ABAP platform servers](https://me.sap.com/notes/611361)).
3. Select the region and zone by the location of your internal resources and users and the CPU platform you want. Supported zones: SAP NetWeaver on Google Cloud Planning Guide and, for Linux, SAP note [2446441 - Linux on Google Cloud Platform (IaaS): Adaption of your SAP License](https://me.sap.com/notes/2446441); for Windows, SAP note [2456953 - Windows on Google Cloud Platform (IaaS): Adaptation of your SAP License](https://me.sap.com/notes/2456953).
4. Under **Machine type**, select a predefined `n1-standard` or `n1-highmem` machine type, or customize a VM. Before customizing, review custom machine types in the Planning Guide and SAP Note 2456432 (https://launchpad.support.sap.com/#/notes/2456432).
5. Boot disk (optional): at least 16 GB for Linux, at least 50 GB for Windows.
6. Under **Service account**, select an account that appropriately limits access to Google Cloud resources; the default service account is usually too permissive for most enterprise users (IAM for SAP programs).
7. Under **Access Scopes**: with the Compute Engine default service account select **Set access for each API**; with a custom service account that limits access select **Allow full access to all APIs**. Compute Engine recommends allowing full access to all Cloud APIs and controlling access only through the IAM permissions of the instance service account. If you selected **Set access for each API**, the recommended scopes are in the table below.
8. If you use a NAT gateway, add the network tag you specified for the gateway route in **Networking > Network tags**.
9. In **Management > Availability policy** keep the defaults: **Preemptibility** Off (recommended), **Automatic restart** On (recommended), **On host maintenance** Migrate VM instance (recommended).
10. Optionally, in **Disks > Boot disk > Deletion rule**, clear **Delete boot disk when instance is deleted**.
11. In **Disks > Additional disks > Add new disk**, add persistent disks: for NetWeaver, disks for the SAP NetWeaver binaries and the swap disk (Linux) or pagefile disk (Windows); for a database server, also disks for data and logs. Use a **Blank disk** source and size each disk. Swap / pagefile minimum recommended size is 24 GB (larger instances may need more); see SAP note [1597355 - Swap-space recommendation for Linux](https://launchpad.support.sap.com/#/notes/1597355) or SAP note [1518419: Page file and virtual memory required by the SAP system](https://me.sap.com/notes/1518419). Windows: to sustain the maximum throughput rates in the Planning Guide, have at least 834 GB of space for the database data.
12. In **Networking > Network interfaces**, edit the interface, select the network you created (and, on Linux, the subnetwork) and click **Done**, then **Create**.

At the bottom of the page you can click **REST** or **command line** to see the equivalent REST and `gcloud` commands for the VM you are creating.

### Connect: Linux

With a firewall rule that allows port `22`, connect through the Console **SSH** button or from a terminal. The Google Cloud CLI generates and applies new project-wide SSH keys when needed. Replace the brackets and their contents with your values (`exit` disconnects):

```bash
gcloud compute --project "[VM-GC-PROJECT]" ssh --zone "[VM-ZONE]" "[VM-NAME]"
```

A new VM can take some time to boot before SSH works; retry after a few minutes. You can also generate a new key pair and apply it to your project to use third-party tools such as PuTTY (Create SSH keys).

### Connect: Windows

First generate a password: on the VM instances page click the VM name, then **Set Windows Password** on the instance details page.

RDP (firewall rule for port `3389` required): get the VM's external IP address (Console VM instances page, or `gcloud compute instances list`), provide it to your RDP client, and enter your sign-in information leaving the **Domain** field blank.

PowerShell (firewall rule for port `5986` required): on your local workstation, optionally keep your credentials in a variable, then start a remote session over SSL. The VM's certificate must be trusted by your workstation and its name must match the host name you use in `-ComputerName` (use a DNS name or the name in the certificate, not a mismatching IP address); the session verifies the certificate and its name.

```powershell
$credentials = Get-Credential
```

Adapted (not in the official docs): the source's command also passes `-SessionOption (New-PSSessionOption -SkipCACheck -SkipCNCheck)`, which disables verification of the server certificate and its name and allows a man-in-the-middle; both options are removed. Replace `[IP_ADDRESS]` with the host name that matches the VM's certificate.

```powershell
Enter-PSSession -ComputerName [IP_ADDRESS] -UseSSL -Credential $credentials
```

## Options / Props

| API | Access |
| --- | --- |
| Cloud Source Repositories | Read Write |
| Compute Engine | Read Write |
| Service Control | Enabled |
| Service Management | Read Only |
| Cloud Logging API | Full |
| Cloud Monitoring API | Full |
| Cloud Trace | Write Only |
| Storage | Full |

| Item | Linux | Windows |
| --- | --- | --- |
| Boot disk | At least 16 GB | At least 50 GB |
| Machine type | Predefined `n1-standard` or `n1-highmem`, or custom | Same |
| Extra disks for NetWeaver | SAP binaries disk and swap disk | SAP binaries disk and pagefile disk |
| Connection | SSH, port `22` | RDP, port `3389`; PowerShell, port `5986` |
| Platform SAP note | 2446441 | 2456953 |

## Notes

- Adapted from the official docs: the source starts the session with `-SessionOption (New-PSSessionOption -SkipCACheck -SkipCNCheck)`, which skips the certificate authority and common-name checks of the server certificate, so the identity of the host is not verified. The command here omits both options; the client must trust the VM's certificate (for example by importing its CA into the trusted root store, or by using a certificate from a CA the client already trusts) and the certificate name must match the host name used with `-ComputerName`. If you cannot meet this, keep the connection on a private network path and treat the unverified session as a known risk.
- The `Cloud Source Repositories` row of the scope table is the source's; Cloud Source Repositories is closed to new customers since June 17, 2024 (see the `gcp-devops` skill), so the scope has no effect for new projects.
- The image names `rhel-7-sap-apps` and `sles-12-sp3-sap` are the source's old examples. Current examples are `rhel-9-2-sap-ha` and `sles-15-sp5-sap` on the Terraform deployment page (`netweaver-deployment-linux-tf.md`).
- Allowing "full access to all APIs" and relying on IAM only is the source's recommendation; the default service account's permissions are broader than most enterprises want.
- The source also shows the Console click-paths in detail; they are condensed above.
- Compute Engine images, machine types and service accounts are covered by the `gcp-compute` and `gcp-foundation` skills.
- Source: https://docs.cloud.google.com/sap/docs/netweaver-deployment-linux-manual (Linux, retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/sap/docs/netweaver-deployment-windows-manual (Windows, retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [netweaver-deployment-manual-network.md](./netweaver-deployment-manual-network.md)
- [netweaver-deployment-manual-disks-os.md](./netweaver-deployment-manual-disks-os.md)
