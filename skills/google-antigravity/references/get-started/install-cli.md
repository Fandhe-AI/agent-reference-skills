---
source: https://antigravity.google/docs/getting-started?tab=cli#download-and-install
---

# Install Antigravity CLI (agy)

Install the `agy` binary with the automated installer for your operating system, verify it, and complete the interactive terminal configuration.

## Signature / Usage

The official installers are `curl -fsSL https://antigravity.google/cli/install.sh | bash` (macOS / Linux / ChromeOS / Googlebook), `irm https://antigravity.google/cli/install.ps1 | iex` (Windows PowerShell), and `curl -fsSL https://antigravity.google/cli/install.cmd -o install.cmd && install.cmd && del install.cmd` (Windows CMD).

**macOS / Linux / ChromeOS / Googlebook**

Adapted (not in the official docs): the official piped one-liner is split into download, inspect, and run steps so the script can be reviewed before execution.

```bash
curl -fsSL -o install.sh https://antigravity.google/cli/install.sh
less install.sh
bash install.sh
```

Default binary location: `~/.local/bin/agy`

**Windows (PowerShell)**

Adapted (not in the official docs): the official piped one-liner is split into download, inspect, and run steps so the script can be reviewed before execution.

```powershell
irm https://antigravity.google/cli/install.ps1 -OutFile install.ps1
Get-Content install.ps1
powershell -ExecutionPolicy Bypass -File .\install.ps1
```

Default binary location: `C:\Users\<username>\AppData\Local\agy\bin`

**Windows (CMD)**

Adapted (not in the official docs): the official one-liner downloads, runs, and deletes the script in a single command; it is split so the script can be inspected before it runs.

```cmd
curl -fsSL https://antigravity.google/cli/install.cmd -o install.cmd
type install.cmd
install.cmd
del install.cmd
```

Default binary location: `C:\Users\<username>\AppData\Local\agy\bin`

Verify the installation in a terminal window:

```bash
agy --version
```

### Initial launch configuration

- **Color scheme**: Select your visual preference (Dark, Solarized Dark, Solarized Light, or terminal default).
- **Rendering mode**: Choose **Alt-Screen** mode (full-screen buffer) or **Inline** mode (sequential output in terminal history).
- **Workspace trust**: Confirm that you trust the repository directory before the agent begins file indexing.

## Options / Props

Installation flags (append when executing the CLI installation scripts):

| Name | Type | Description |
| --- | --- | --- |
| `--skip-aliases` | flag | Bypasses shell profile alias purging (prevents the script from purging or updating legacy `agy` or `antigravity` shell aliases). |
| `--skip-path` | flag | Bypasses shell profile `PATH` appending (prevents the script from modifying your shell profile's dynamic environment variables). |

## Notes

- Adapted from the official docs: the piped one-liners were replaced by a download, inspect, run sequence. The PowerShell download and run commands come from the install page's flag example; the split sequences themselves are not in the official docs and were not executed.
- On Windows, download the script first and append the flag to the run step: `powershell -ExecutionPolicy Bypass -File .\install.ps1 --skip-path` or `install.cmd --skip-path`. The install page gives no macOS / Linux example.
- For authentication options or enterprise configurations, consult the Authenticate guide and the Enterprise guide.
- Source: https://antigravity.google/docs/getting-started (retrieved 2026-12-23); installation flags from https://antigravity.google/docs/install

## Related

- [Authenticate the CLI](./authenticate-cli.md)
- [Start a project (CLI)](./start-a-project.md)
- [Install IDE extensions](./install-ide-extensions.md)
