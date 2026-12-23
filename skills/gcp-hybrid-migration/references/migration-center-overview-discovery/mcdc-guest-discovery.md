---
source: https://docs.cloud.google.com/migration-center/docs/run-guest-discovery
---

# Run guest discovery with the mcdc CLI

Guest discovery scans VM instances and physical servers and collects data about running applications, machine configuration, hardware, network, open files, services and processes. A guest collection script writes the data to a tar file (Linux) or zip file (Windows); the `mcdc` CLI host uploads the script, runs it, and downloads the results, or you run the script locally and import the file.

## Signature / Usage

### Remote with VMware tools (single VM)

Sign in to the Linux VM that hosts the `mcdc` CLI, change to the download directory, make sure the VM is powered on, and run the following. Replace `VSPHERE_URL` (vCenter server host name or IP address), `VCENTER_USER` (vCenter server user), `VM_USER` (VM user) and `VM_ID` (name of the VM or MOREF). If the vSphere cluster has multiple data centers, use the `--dc` flag to specify the data center name. Enter the passwords when prompted.

```bash
./mcdc discover vsphere guest --url https://VSPHERE_URL -u VCENTER_USER --vm-user VM_USER VM_ID
```

### Remote with VMware tools (all VMs in parallel)

All VMs must have the same username and password; select an OS with `--os-family` if credentials differ. Replace `TIMEOUT_IN_SECONDS` with the timeout in seconds. Optionally limit to Windows or Linux VMs with `--os-family`, change parallelism with `--max-parallelism`, or scope to specific VMs with `--path`.

```bash
./mcdc discover vsphere guest all --url https://VSPHERE_URL -u VCENTER_USER --vm-user VM_USER --timeout TIMEOUT_IN_SECONDS
```

### Remote over SSH (Linux targets)

Replace `IP_HOSTNAME` with the IP hostname of the machine.

```bash
./mcdc discover ssh IP_HOSTNAME
```

To discover and collect databases, set `DB_ENGINE` to `sqlserver`, `mysql` or `postgresql`:

```bash
./mcdc discover ssh IP_HOSTNAME --db-engine=DB_ENGINE
```

Specify the machine user with default mode; enter the password or private key passphrase when prompted:

```bash
./mcdc discover ssh -u USER IP_HOSTNAME
```

Specify the SSH private key file with `-i` in default mode:

```bash
./mcdc discover ssh -i ~/.ssh/my_private_key -u USER IP_HOSTNAME
```

Embedded mode (`--ssh-client embedded`, the only mode on Windows) is the source's way "To specify the password on the command line"; its examples are not reproduced because the secret stays in the shell history and process list (see Notes). The source pairs `--passphrase PASSWORD` with password login and `--password PASSWORD` with a key file (`-i`); which flag carries the password and which the key passphrase is not confirmed (the IP range scan credentials use `password` for a password and `passphrase` for a key file, [mcdc-ip-range-scan.md](./mcdc-ip-range-scan.md)). Whether embedded mode prompts when neither flag is given is not confirmed.

Pass SSH flags with `-a` or `--ssh-args`, for example a socks proxy:

Replace `PROXY_PORT` with the SOCKS proxy port.

Adapted (not in the official docs): the placeholder `proxy port` (with a space, which `nc` reads as a separate argument) is written `PROXY_PORT`.

```bash
./mcdc discover ssh -u USER -a '-o' -a 'ProxyCommand=nc -X 5 -x 127.0.0.1:PROXY_PORT %h %p' IP_HOSTNAME
```

### Verify SSH host keys

By default (`--ssh-client native` on Linux), `mcdc` uses the `ssh` binary and the local SSH configuration of the CLI host, such as `~/.ssh/config` and `~/.ssh/known_hosts`. Embedded mode (`--ssh-client embedded`) verifies server host keys using trust on first use and stores them in `~/.ssh/known_hosts` on Linux, `%USERPROFILE%\.ssh\known_hosts` on Windows, or `known_hosts` in the `mcdc` configuration directory if a home directory is not available. It records each host key on first connection and rejects later connections if that key changes (see [troubleshoot-discovery-client-cli.md](../migration-center-import-assets/troubleshoot-discovery-client-cli.md)).

The `--ssh-known-hosts` and `--insecure-ignore-host-key` flags apply only to embedded mode (the default on Windows; requires `--ssh-client embedded` on Linux). To verify server host keys strictly against a specific `known_hosts` file in embedded mode, use `--ssh-known-hosts`:

```bash
./mcdc discover ssh --ssh-client embedded --ssh-known-hosts KNOWN_HOSTS_PATH -u USER IP_HOSTNAME
```

Replace `KNOWN_HOSTS_PATH` with the path to an existing OpenSSH `known_hosts` file. In this mode, the `mcdc` CLI rejects connections to hosts that aren't already in that file or whose host keys don't match.

On Linux in default (`--ssh-client native`) mode, pass `UserKnownHostsFile` and `StrictHostKeyChecking=yes` with `-a` instead:

```bash
./mcdc discover ssh -u USER \
  -a '-o' -a 'UserKnownHostsFile=KNOWN_HOSTS_PATH' \
  -a '-o' -a 'StrictHostKeyChecking=yes' \
  IP_HOSTNAME
```

The source also documents how to skip host key verification (the `--insecure-ignore-host-key` flag in embedded mode, and SSH options passed with `-a` in default mode). Its warning: "Disabling host key verification exposes SSH connections and credentials to on-path attacks. Use these options only in trusted networks or ephemeral environments where host keys change frequently."

### Remote over WMI (Windows targets, Windows `mcdc` CLI only)

```text
mcdc.exe discover wmi IP_HOSTNAME
```

Script-based collection with the `--script` flag:

```text
mcdc.exe discover wmi --script IP_HOSTNAME
```

### Local script on a machine, then import

Sign in to the machine and download the guest collection script, then make it executable:

Adapted (not in the official docs): added `-f` to both `curl` calls so an HTTP error is not saved as the script.

```bash
curl -fO "https://mc-release.storage.googleapis.com/mcdc/$(curl -fs https://mc-release.storage.googleapis.com/mcdc/latest)/mcdc-linux-collect.sh"
chmod +x mcdc-linux-collect.sh
```

On Windows, download it from PowerShell:

```powershell
$version = Invoke-WebRequest -UseBasicParsing https://mc-release.storage.googleapis.com/mcdc/latest
$WebClient = New-Object System.Net.WebClient
$WebClient.DownloadFile("https://mc-release.storage.googleapis.com/mcdc/"+$version+"/mcdc-windows-collect.ps1", (Get-Location).Path + "\mcdc-windows-collect.ps1")
```

Read the downloaded script before you run it. In the directory where you downloaded it, run the Linux script without root access:

```bash
./mcdc-linux-collect.sh
```

Run it with root access (`sudo`) only when you need the data that requires root (see the privilege table under Options / Props):

```bash
sudo ./mcdc-linux-collect.sh
```

The script writes `mcdc-collect-MACHINE_NAME-TIMESTAMP.tar` (timestamp `YYYY-MM-DD-hh-mm`) to the current directory; pass `--output` to change the path. On Windows run the script from PowerShell with **Run as Administrator**; it writes `mcdc-collect-MACHINE_NAME-TIMESTAMP.zip`:

```text
powershell -ExecutionPolicy ByPass -File .\mcdc-windows-collect.ps1
```

Copy the file to the `mcdc` CLI host and import it (replace `PATH_TO_TAR`):

```bash
./mcdc discover import PATH_TO_TAR
```

## Options / Props

### Linux data collected by privilege level

| Category | Data | Non-root access | Root access |
|---|---|---|---|
| Hardware | Product serial number | Skipped: requires root access. | Collected: from `/sys/class/dmi/id/product_serial`. |
| Networking | Process-to-port mapping | Partial: PID/program names for other users' processes are not collected. | Full. |
| Middleware | JBoss / Tomcat internals | Limited: only environment, descriptors and limits for the current user's processes. | Full: reads `environ`, `fd`, `limits` from `/proc/[PID]`. |
| Storage | Block devices and mounts | Full. | Full. |
| Configuration | Restricted system files | Partial: does not collect files such as `/etc/exports` and some Apache configurations that might be unreadable depending on permissions. | Full. |
| Security | SELinux status | Restricted. | Full: output of `sestatus`. |
| Inventory | Installed packages | Full (`dpkg`, `rpm`). | Full. |

### Commands

| Scenario | Command |
|---|---|
| VMware (Linux and Windows VMs) | `discover vsphere` |
| Linux over SSH | `discover ssh` |
| Windows over WMI | `discover wmi` |
| Locally collected file | `discover import` |

## Notes

- Source: https://docs.cloud.google.com/migration-center/docs/run-guest-discovery (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/migration-center/docs/release-notes?hl=en (HTML version; the `.md.txt` twin doesn't contain the 6.3.16 entry; retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- The twin shows each command for Linux (`./mcdc`) and Windows (`mcdc.exe`); most Windows forms, the `-v` variant for default SSH mode, and the tar file layout block are omitted.
- Snippet taken from https://docs.cloud.google.com/migration-center/docs/download-collector-cli (guest collection script downloads). Adapted from the official docs: the source writes `curl -O "https://mc-release.storage.googleapis.com/mcdc/$(curl -s https://mc-release.storage.googleapis.com/mcdc/latest)/mcdc-linux-collect.sh"`.
- Adapted from the official docs: the source writes the SOCKS proxy example as `-x 127.0.0.1:proxy port %h %p`; the example uses `PROXY_PORT`.
- `VSPHERE_URL` is not defined in the source's list of placeholders; the text adds it.
- Adapted from the official docs: the source's embedded-mode examples `./mcdc discover ssh --ssh-client embedded -u USER --passphrase PASSWORD IP_HOSTNAME` and `./mcdc discover ssh --ssh-client embedded -i ~/.ssh/id_rsa -u USER --password PASSWORD IP_HOSTNAME` are not reproduced as commands, for the same reason as `sshpass`; the source shows the root run (`sudo ./mcdc-linux-collect.sh`) first, and the text puts the non-root run first.
- Two credential sets for VMware remote collection: the vCenter user needs Guest operation modifications, Guest operation program execution and Guest operation queries on the VM; the VM user needs administrator privileges on Windows, and root or non-root on Linux.
- Root access collects more data than non-root; WMI user credentials do not require administrator access but administrator access lets the CLI collect all data. Remote WMI calls are not supported on Windows Server 2008 and earlier: use `--script`. Windows machines are not supported for SSH collection, and Windows workstations support only embedded SSH mode.
- The guest collection script might collect potentially sensitive data such as command-line arguments, network information, or environment variables and arguments in running processes. Sensitive data such as PII is never sent to Google or other third party; it remains on the machine where it is collected during the `mcdc` CLI run.
- Adapted from the official docs: the source says "Enter the password when prompted, or use `sshpass` to pass the password" and shows `sshpass -p password mcdc discover ssh IP_ADDRESS`; that command is not reproduced because it puts the password on the command line, and the prompt route is shown instead.
- Passing a password on the command line (`--passphrase PASSWORD`, `--password PASSWORD` in embedded mode, which the source describes as the way "To specify the password on the command line") exposes it in the shell history and process list; prefer default mode with the prompt.
- Source inconsistency: the embedded-mode examples use `--passphrase PASSWORD` with password login and `--password PASSWORD` with a key file; no verification source settles which flag the CLI accepts for which secret.
- Supported SSH modes on Linux: default (`native`) uses the `ssh` binary and local configuration files such as `~/.ssh/config`; embedded uses the built-in library, does not read `~/.ssh/config`, and needs `-i` for a private key.
- Trust-on-first-use verification in the embedded SSH client arrived with discovery client 6.3.16 (release notes, 2026-12-05).
- Adapted from the official docs: the commands that skip host key verification (`--insecure-ignore-host-key`, and `-a` options that set `StrictHostKeyChecking=no` with `UserKnownHostsFile=/dev/null`) are not reproduced; the text states that they exist and quotes the source warning.
- The `discover` commands connect to real hosts with real credentials; try them on a few test machines first.

## Related

- [mcdc-ip-range-scan.md](./mcdc-ip-range-scan.md)
- [mcdc-cli-overview-requirements-download.md](./mcdc-cli-overview-requirements-download.md)
- [discovery-client-management-and-security.md](./discovery-client-management-and-security.md)
