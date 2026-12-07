---
source: https://antigravity.google/docs/cli/troubleshooting
---

# CLI troubleshooting

Diagnose installation PATH issues, self-updater locks, keyring access, and SSH clipboard forwarding.

## Signature / Usage

PATH (macOS / Linux): add the binary directory to `~/.bashrc` or `~/.zshrc`, then reload.

Adapted (not in the official docs): `$HOME` replaces the quoted `~`, which the shell does not expand inside double quotes.

```bash
export PATH="$HOME/.local/bin:$PATH"
```

```bash
source ~/.zshrc
```

PATH (Windows PowerShell):

```powershell
$binDir = "$env:LOCALAPPDATA\agy\bin"
$userPath = [System.Environment]::GetEnvironmentVariable("Path", "User")
if (($userPath -split ";") -notcontains $binDir) {
    [System.Environment]::SetEnvironmentVariable("Path", (($userPath.TrimEnd(";"), $binDir | Where-Object { $_ }) -join ";"), "User")
}
```

Keyring (macOS headless SSH):

```bash
security set-keychain-settings -l -u -t 300 ~/Library/Keychains/login.keychain-db
security unlock-keychain ~/Library/Keychains/login.keychain-db
```

```bash
security lock-keychain ~/Library/Keychains/login.keychain-db
```

Keyring (Linux D-Bus session):

```bash
export $(dbus-launch)
```

tmux clipboard:

```text
set -s set-clipboard on
```

Updater lock:

```bash
rm -f ~/.gemini/antigravity-cli/updater/update.lock
```

```bash
export AGY_CLI_DISABLE_AUTO_UPDATE=true
```

## Options / Props

| Error Symptom | Potential Cause | Target Resolution |
| --- | --- | --- |
| **`agy: command not found`** | Binary directory missing from shell environments. | Configure your shell PATH |
| **`keyring: secure lock out`** | Missing system service permissions or active lockouts. | Authorize keyring permissions |
| **`SSH Clipboard paste failures`** | Protocol streams blocked or missing forward configurations. | Enable emulator clipboard forwarding |
| **`Advisory lock / update failures`** | Locked self-updater thread or read-only directory paths. | Resolve self-updater locks and failures |

## Notes

- Adapted from the official docs: the source writes `export PATH="~/.local/bin:$PATH"`; bash and zsh do not expand `~` inside double quotes, so the example uses `$HOME/.local/bin`.
- PATH: the installer downloads the binary to `~/.local/bin` (or `C:\Users\<username>\AppData\Local\agy\bin`). On Windows restart the terminal after changing the registry PATH. The source's `export PATH="~/.local/bin:$PATH"` keeps `~` inside double quotes, which most shells do not expand; use `$HOME/.local/bin` if `agy` is still not found (shell behavior, not stated in the source).
- Keyring: the CLI uses Apple Keychain, Linux secret-service through D-Bus, or Windows Credential Manager. Symptom: `Error: failed to retrieve token: secret keyring is locked`. On macOS open **Keychain Access**, find the `Antigravity CLI` item, **Get Info** > **Access Control**, and verify `agy` is allowed. On Linux ensure GNOME Keyring or KWallet is unlocked and a D-Bus session and keyring daemon are running.
- SSH clipboard: symptom `Error: local pasteboard is empty or unreachable over SSH connection`. Use iTerm2 or Ghostty; in iTerm2 Preferences (Cmd + ,) > **General** > **Selection** select **Applications in terminal may access clipboard** (OSC 52). Under `tmux`, set `set-clipboard on`.
- Updater: a native, statically linked self-updater uses a 15-minute TTL debounce marker (`last_check.timestamp`) and an advisory lock (`update.lock`) in `~/.gemini/antigravity-cli/updater/`. Symptom: `Warning: another background updater process is already active (update.lock)`. Also verify write permissions in `~/.local/bin/` (Unix) or `%LOCALAPPDATA%\agy\bin` (Windows).
- Available on: Antigravity CLI.
- Source: https://antigravity.google/docs/cli/troubleshooting (retrieved 2026-12-07)

## Related

- [reference-flags-subcommands.md](./reference-flags-subcommands.md)
- [settings-and-tips.md](./settings-and-tips.md)
