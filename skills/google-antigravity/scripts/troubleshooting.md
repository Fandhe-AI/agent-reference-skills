---
source: https://antigravity.google/docs/cli/troubleshooting
---

# CLI Troubleshooting

Commands to fix `agy: command not found`, keyring access failures, tmux clipboard forwarding, and self-updater locks.

## Signature / Usage

### Add the CLI to your shell PATH (macOS and Linux)

Append to `~/.bashrc` or `~/.zshrc`:

Adapted (not in the official docs): `$HOME` replaces the quoted `~`, which the shell does not expand inside double quotes.

```bash
export PATH="$HOME/.local/bin:$PATH"
```

Reload your profile:

```bash
source ~/.zshrc
```

### Add the CLI to your PATH (Windows PowerShell)

```powershell
$binDir = "$env:LOCALAPPDATA\agy\bin"
$userPath = [System.Environment]::GetEnvironmentVariable("Path", "User")
if (($userPath -split ";") -notcontains $binDir) {
    [System.Environment]::SetEnvironmentVariable("Path", (($userPath.TrimEnd(";"), $binDir | Where-Object { $_ }) -join ";"), "User")
}
```

Restart your terminal emulator afterwards.

### Unlock the keychain in a headless SSH session (macOS)

> **Warning**: These commands change the login keychain's auto-lock settings and unlock it. Re-lock it when the session is finished.

```bash
security set-keychain-settings -l -u -t 300 ~/Library/Keychains/login.keychain-db
security unlock-keychain ~/Library/Keychains/login.keychain-db
```

Optionally re-lock the keychain immediately:

```bash
security lock-keychain ~/Library/Keychains/login.keychain-db
```

### Start a D-Bus session for the keyring (Linux)

```bash
export $(dbus-launch)
```

### Map tmux clipboard forwarding

```text
set -s set-clipboard on
```

### Release a stuck self-updater lock

> **Warning**: Only remove the lock when no updater process is actually running; it prevents concurrent update collisions.

```bash
rm -f ~/.gemini/antigravity-cli/updater/update.lock
```

### Disable auto-updates

```bash
export AGY_CLI_DISABLE_AUTO_UPDATE=true
```

## Notes

- Adapted from the official docs: the source writes `export PATH="~/.local/bin:$PATH"`; bash and zsh do not expand `~` inside double quotes, so the example uses `$HOME/.local/bin`.
- The CLI installs to `~/.local/bin` (Unix) or `%LOCALAPPDATA%\agy\bin` (Windows); ensure your user owns and can write to that directory so the self-updater works.
- Keychain items are named `Antigravity CLI`; pasting screenshots over SSH is supported in iTerm2 and Ghostty with clipboard access enabled.
- Source: https://antigravity.google/docs/cli/troubleshooting (retrieved 2026-12-07)

## Related

- [CLI troubleshooting](../references/cli/troubleshooting.md)
- [Install and Update](./install-update.md)
- [Authentication](./authentication.md)
