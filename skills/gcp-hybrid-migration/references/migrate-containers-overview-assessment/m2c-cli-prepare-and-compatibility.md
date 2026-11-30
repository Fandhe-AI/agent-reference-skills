---
source: https://docs.cloud.google.com/migrate/containers/docs/m2c-cli/prepare-for-migration
---

# Set up for migration and compatible components

Before you start, check that the application component is compatible for modernization and prepare the Linux or Windows source machine and the local machine: install `rsync` and Docker, download or upgrade the Migrate to Containers CLI (`m2c`), check connectivity and optionally set up offline migration. The compatibility tables list the operating systems, workloads and Kubernetes node operating systems tested with the CLI.

## Signature / Usage

### Linux source machine

Skip this if you only migrate Windows IIS applications. Install `rsync` and ensure it is available in the `PATH` setting.

```bash
sudo apt install rsync
```

```bash
sudo dnf install rsync
```

### Linux local machine

Install Docker and ensure it is available in the `PATH`. If the user running the CLI is a non-root user, allow the non-root user to run containers (Docker post-install steps).

Adapted (not in the official docs): added `-f` to the outer `curl -O` so an HTTP error does not save an error page as the executable.

```bash
curl -fO "https://m2c-cli-release.storage.googleapis.com/$(curl -s https://m2c-cli-release.storage.googleapis.com/latest)/linux/amd64/m2c"
chmod +x ./m2c
```

This downloads the latest version of the Migrate to Containers CLI and plugins.

### Optional: offline migration (Linux)

Adapted (not in the official docs): added `-f` to `curl -O` so an HTTP error does not save an error page as the bundle. Also, shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
curl -fO "https://storage.googleapis.com/modernize-plugins-prod/$(curl -s https://storage.googleapis.com/modernize-plugins-prod/latest)/m2c-offline-bundle-linux.tar"
```

Copy the CLI and the bundle to the offline environment if required, then unpack the bundle:

```bash
./m2c plugins unpack -i m2c-offline-bundle-linux.tar
```

To add support for offline data migration, specify a container registry available in your local network (`HOSTNAME` is the registry hostname):

```bash
./m2c plugins unpack -i m2c-offline-bundle-linux.tar --registry HOSTNAME
```

### Windows local machine

You must be able to run as administrator on the local machine and install Docker. In cmd, find the latest version, then download it (`VERSION` is the latest version):

```text
curl -s https://m2c-cli-release.storage.googleapis.com/latest
```

Adapted (not in the official docs): added `-f` to `curl -O` so an HTTP error does not save an error page as the executable.

```text
curl -fO "https://m2c-cli-release.storage.googleapis.com/VERSION/windows/amd64/m2c.exe"
```

In PowerShell:

Adapted (not in the official docs): added `-f` to `curl.exe -O` so an HTTP error does not save an error page as the executable.

```text
curl.exe -fO https://m2c-cli-release.storage.googleapis.com/$(curl.exe -s https://m2c-cli-release.storage.googleapis.com/latest)/windows/amd64/m2c.exe
```

## Options / Props

### Supported workloads

| Workload | Type (if applicable) | Supported versions |
|---|---|---|
| Linux VM container |   | VMs running 64-bit Linux-based operating systems (see the table below) |
| Linux-based workloads | Tomcat | Apache Tomcat version 8.5 - 10.0 |
| Linux-based workloads | Apache | Apache HTTP Server version 2.4 |
| Linux-based workloads | JBoss | - WildFly (formerly known as JBoss Application Server) version 8.1.0 - 26.1.1 - JBoss Enterprise Application Platform version 7.0 - 7.4 |
| Linux-based workloads | WebSphere | - WebSphere Application Server traditional version 8.55 and 9.05 - All versions of WebSphere Application Server Liberty |
| Linux-based workloads | WordPress sites | WordPress version 4.0 or later running on Apache HTTP Server version 2.4 |
| Windows IIS application |   | Microsoft Internet Information Services version 7 or later |

### Source VM operating systems: Linux VM container (64-bit)

| OS | Compute Engine | VMware |
|---|---|---|
| CentOS | - 6.0 - 7.0 - 7.0 UEFI - 8.0 | - 6.7 - 6.9 - 7.6 |
| Debian | - 7.0 - 8.0 - 9.0 - 10.0 | - 9.4 - 9.6 |
| RHEL | - 6.0 - 7.0 - 7.0 UEFI - 7.4 SAP - 7.6 SAP - 8.0 | - 6.5 - 7.5 - 7.6 - 8.3 |
| SUSE | - 12 - 12 SP3 SAP - 12 SP4 SAP - 15 - 15 SAP - 15 SP1 SAP | - 12 SP2 - 12 SP3 - 12 SP4 - 15 |
| Ubuntu | - 12 LTS - 14 LTS - 16 LTS - 16 LTS minimal - 18 LTS - 18 LTS minimal - 18 LTS UEFI - 19.04 - 19.04 minimal | - 12.04.5 LTS - 14.04 LTS - 16.04 LTS - 18.04.10 LTS |

### Other operating system support

| Area | Support |
|---|---|
| Source: Linux-based workloads | All Linux-based operating systems |
| Source: Windows IIS application (Compute Engine) | Microsoft Windows Server 2008R2 or later; ASP.NET and .NET Framework version 3.5 or later |
| Local machine: Linux | All 64-bit Linux operating systems |
| Local machine: Windows | 64-bit Windows Server 2019 LTSC |
| Workload cluster nodes: Linux VM container | All versions of Ubuntu-based nodes |
| Workload cluster nodes: Linux-based workloads | All versions of Linux-based nodes |
| Workload cluster nodes: Windows IIS application | All versions of Windows-based nodes |

## Notes

- Adapted from the official docs: unquoted shell variable expansions in the commands are double-quoted (`"${VAR}"`).
- Check connectivity: you must be able to access the source machine from the local machine using direct SSH or the `gcloud compute ssh` command. The SSH user must be a sudoer or root; otherwise the CLI might not be able to examine files and directories relevant to the modernization.
- Do not use the Snap version of Docker (the `analyze` command fails with it); install Docker without Snap. See the troubleshooting page of this category.
- Offline mode: to upgrade the offline plugins bundle, upgrade the CLI to the latest version and repeat the download and unpack steps. To turn the offline mode off later, use the `config set` command to set the `offline` option to `false`.
- Java: for workloads that use a Java-based plugin, the CLI supports only Java SE version 8 or later; for an earlier Java version, create a custom Docker image to execute the migration.
- Local storage: the local machine needs several GB of free storage to hold a copy of the source file system (depends on the file system size and filters). Avoid running the CLI in Cloud Shell, whose provisioned disk has only 5 GB.
- Windows: dynamic disks are deprecated by Microsoft and have severe limitations with snapshots; use caution, especially with snapshots for backup. If you build the container image locally, the container runs only on nodes with the same operating system as the build machine; with Cloud Build the image runs on any Windows-based node.
- Adapted from the official docs: `curl -O "https://m2c-cli-release.storage.googleapis.com/$(curl -s .../latest)/linux/amd64/m2c"`, `curl -O https://storage.googleapis.com/modernize-plugins-prod/$(curl -s .../latest)/m2c-offline-bundle-linux.tar`, `curl -O "https://m2c-cli-release.storage.googleapis.com/VERSION/windows/amd64/m2c.exe"` and `curl.exe -O https://m2c-cli-release.storage.googleapis.com/$(curl.exe -s .../latest)/windows/amd64/m2c.exe` were changed to the `-fO` forms. The cmd and PowerShell commands are tagged `text`.
- The "formerly known as JBoss Application Server" wording in the WildFly row is the source's own.
- Source: https://docs.cloud.google.com/migrate/containers/docs/m2c-cli/prepare-for-migration (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/migrate/containers/docs/m2c-cli/compatible-components (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [m2c-cli-copy-file-system.md](./m2c-cli-copy-file-system.md)
- [planning-best-practices.md](./planning-best-practices.md)
- [troubleshooting.md](./troubleshooting.md)
