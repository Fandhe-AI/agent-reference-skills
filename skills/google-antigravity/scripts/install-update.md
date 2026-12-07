---
source: https://antigravity.google/docs/getting-started?tab=cli#download-and-install
---

# Install and Update

Commands to install, verify, and update the Antigravity CLI (`agy`) and to unpack the Linux Antigravity App archive.

## Signature / Usage

### Install the CLI on macOS, Linux, or Googlebook

The official installer is `curl -fsSL https://antigravity.google/cli/install.sh | bash`.

Adapted (not in the official docs): the official piped one-liner is split into download, inspect, and run steps so the script can be reviewed before execution.

```bash
curl -fsSL -o install.sh https://antigravity.google/cli/install.sh
less install.sh
bash install.sh
```

Default binary location: `~/.local/bin/agy`

### Install the CLI on Windows (PowerShell)

The official installer is `irm https://antigravity.google/cli/install.ps1 | iex`.

Adapted (not in the official docs): the official piped one-liner is split into download, inspect, and run steps so the script can be reviewed before execution.

```powershell
irm https://antigravity.google/cli/install.ps1 -OutFile install.ps1
Get-Content install.ps1
.\install.ps1
```

Default binary location: `C:\Users\<username>\AppData\Local\agy\bin`

### Install the CLI on Windows (CMD)

The official installer is `curl -fsSL https://antigravity.google/cli/install.cmd -o install.cmd && install.cmd && del install.cmd`.

Adapted (not in the official docs): the official one-liner downloads, runs, and deletes the script in a single command; it is split so the script can be inspected before it runs.

```cmd
curl -fsSL https://antigravity.google/cli/install.cmd -o install.cmd
type install.cmd
install.cmd
del install.cmd
```

Default binary location: `C:\Users\<username>\AppData\Local\agy\bin`

### Verify the CLI installation

```bash
agy --version
```

### Update the CLI

```bash
agy update
```

### Configure environment paths and shell settings

```bash
agy install
```

### Disable CLI auto-update

The CLI contains a background self-updater. Set the variable in your shell profile (`~/.bashrc` or `~/.zshrc`):

```bash
export AGY_CLI_DISABLE_AUTO_UPDATE=true
```

### Unpack the Linux App archive

Extract the archive downloaded from antigravity.google/download:

```bash
tar -xzf Antigravity.tar.gz
```

Then launch the app:

```bash
./Antigravity
```

## Options / Props

Installation flags (append when executing the CLI installation scripts):

| Name | Type | Description |
| --- | --- | --- |
| `--skip-aliases` | flag | Bypasses shell profile alias purging (prevents the script from purging or updating legacy `agy` or `antigravity` shell aliases). |
| `--skip-path` | flag | Bypasses shell profile `PATH` appending (prevents the script from modifying your shell profile's dynamic environment variables). |

## Notes

- The piped one-liners were replaced by a download, inspect, run sequence. The `-OutFile` PowerShell variant and the split CMD variant are not in the official docs and were not executed.
- How the installation flags are passed to the script is not stated in the source; they are listed as documented.
- The App installers for macOS (`Antigravity.dmg`) and Windows (`.exe`) are graphical downloads with no shell command in the source. Googlebook installs the App through Google Play.
- No uninstall command for the CLI or the App appears in the source docs, so none is listed. Plugins can be removed with `agy plugin uninstall` (see `cli-plugins.md`).
- Source: https://antigravity.google/docs/getting-started (retrieved 2026-12-07); installation flags from https://antigravity.google/docs/install (retrieved 2026-12-07); `agy update` and `agy install` from https://antigravity.google/docs/cli/reference (retrieved 2026-12-07); `AGY_CLI_DISABLE_AUTO_UPDATE` from https://antigravity.google/docs/cli/troubleshooting (retrieved 2026-12-07)

## Related

- [Install Antigravity CLI (agy)](../references/get-started/install-cli.md)
- [Install the App](../references/get-started/install-app.md)
- [CLI troubleshooting](./troubleshooting.md)
