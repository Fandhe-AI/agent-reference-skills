---
source: https://docs.cloud.google.com/migrate/containers/docs/windows-assessment-tool
---

# Windows discovery tool

A self-service tool (`collect_info.exe`) that you run on a Windows VM workload to determine the workload's fit for migration to a container. Migrate to Containers requires Windows VMs to run Microsoft IIS 7 or higher, so the tool collects IIS and general system information. It outputs a zip file whose name shows the result.

## Signature / Usage

### Download and run the tool

Log in to your VM, create a directory for the tool and download the tool (a single `.exe` file) to the VM from `https://storage.googleapis.com/anthos-migrate-release/v1.9.0/windows/amd64/collect_info.exe`.

```text
> mkdir m4a 
> cd m4a
```

Run the tool as an administrator (right click and select **Run as Administrator** in the File Manager, or open a PowerShell command window as an administrator):

```text
> collect_info.exe
```

Optionally specify the output directory with `-o`:

```text
> collect_info.exe -o /home/mydir
```

Show help:

```text
> collect_info.exe -h
```

## Options / Props

### Output zip file name

| File name | Meaning |
|---|---|
| `info-hostname-timestamp.zip` | The VM is a potential fit to be migrated |
| `info-hostname-timestamp-NOFIT.zip` | The VM is not fit to be migrated; typically a NOFIT results from a missing or incorrect version of IIS |

The timestamp is in the format `YYYYMMDDhhmmss`.

### Output zip contents

The zip file contains a log file `log.log`, a file `collect_info_version.txt` with the tool version, and the directories `computer_info`, `iis`, `gac` and `odbc`.

### computer_info directory

| File | Description |
|---|---|
| `hosts.txt` | Copy of machine `hosts` file |
| `installed_programs.json` | Information of installed programs |
| `ipconfig_out.txt` | Output of `ipconfig /all`. |
| `msinfo32_out.txt` | Report from `msinfo32` utility. |
| `netstat_out.txt` | Information of all connections and listening ports with executables involved in creating each connection or listening port. |
| `routing_tables.txt` | The machine's routing tables. |
| `schedtasks.csv` | Information of scheduled tasks |
| `systeminfo_out.csv` | Output of `systeminfo` utility in CSV format. |
| `win32_product_installed_programs.json` | Information of installed programs provided by `Win32_Product` WMI class. |
| `windows_features.json` | Information on Windows features. |

### iis directory (empty if IIS is not installed on the VM)

| File | Description |
|---|---|
| `Framework[64]_v<version>_config` | Copy of all .NET global config directories, for each framework and version. Includes global.configs and machine.configs, for example `Framework_v2.0.50727_config`, `Framework64_v4.0.30319_config`. The source for this information is `%windir%\Microsoft.NET\Framework[64]\version\config`. |
| `iis_config` | A copy of the IIS config directory including configs and schemes. |
| `sites_files` | A directory contains exported files from IIS sites, meaning copies of all `web.config` files in sites. |
| `sites.json` | Information on all sites configured in IIS, including recursive directory listing for each site with ACL information of files. |
| `version.txt` | The IIS version. |

### gac directory

| File | Description |
|---|---|
| `clr2.txt` | A list of assemblies in CLR2.0 GAC. |
| `clr4.txt` | A list of assemblies in CLR4.0 GAC. |

### odbc directory

| File | Description |
|---|---|
| `system_dsn_32.reg` | Exported registries with all information of system DSNs and drivers for 32-bit. |
| `system_dsn_64.reg` | Exported registries with all information of system DSNs and drivers for 64-bit. |
| `user_dsn.reg` | Exported registries with all information of user DSNs and drivers for 32- and 64-bit. |

## Notes

- Warning in the source: "This release of Migrate to Containers includes a new tool, called the *fit assessment* tool, that replaces the existing Windows discovery tool." (see https://docs.cloud.google.com/migrate/containers/docs/fit-assessment).
- Prerequisites: a 64-bit version of Windows and administrator rights on the Windows VM.
- Secrets: copies of config files and directories (IIS, global .NET and sites, including `applicationHost.config` and `web.config`) might contain secrets. The tool replaces every password in connection strings (.NET 3.5+ format) with `***`. ODBC DSNs might contain secrets too; the tool filters passwords from the exported `.reg` files. You can remove and filter any additional sensitive information manually from the zip file before sharing it.
- The download URL names release `v1.9.0` in its path, as the source writes it.
- The source twin shows the download as a bare URL and the commands as unlabeled blocks with `>` prompts; they are tagged `text` here.
- Corrected from the official docs: the source writes the timestamp format as `YYYMMDDhhmmss` (three `Y`); the text writes a four-digit year. The tool's actual output was not checked.
- Source: https://docs.cloud.google.com/migrate/containers/docs/windows-assessment-tool (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [planning-best-practices.md](./planning-best-practices.md)
- [mcdc-vmware-assessment.md](./mcdc-vmware-assessment.md)
