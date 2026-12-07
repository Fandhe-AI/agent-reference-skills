---
source: https://docs.grok.com/build/agents-window/enterprise/endpoint-security
---

# Endpoint security configuration

Endpoint security software that intercepts file operations or injects into processes can slow Grok Build startup past its timeouts, causing features like Agent to fail. Configure exclusions so Grok Build works alongside your security stack.

## Signature / Usage

Identify active security software (Windows, in an Administrator PowerShell window):

```powershell
# Registered AV products
Get-CimInstance -Namespace root/SecurityCenter2 -ClassName AntiVirusProduct |
  Select-Object displayName, pathToSignedProductExe

# Kernel-level filesystem filter drivers
fltmc

# Check for EDR process injection via environment variables
[System.Environment]::GetEnvironmentVariables() |
  Where-Object { $_.Keys -match "BPP|COR_PROFILER|COMPLUS|__COMPAT" }

# Windows Defender status
Get-MpComputerStatus |
  Select-Object IsTamperProtected, RealTimeProtectionEnabled, AMRunningMode
```

## Options / Props

### Windows processes

Each process has a user install path and a system install path.

| Process | Install type | Path |
| --- | --- | --- |
| `Cursor.exe` | User | `%LOCALAPPDATA%\Programs\cursor\Cursor.exe` |
| `Cursor.exe` | System | `%ProgramFiles%\cursor\Cursor.exe` |
| `rg.exe` | User | `%LOCALAPPDATA%\Programs\cursor\resources\app\node_modules\@vscode\ripgrep\bin\rg.exe` |
| `rg.exe` | System | `%ProgramFiles%\cursor\resources\app\node_modules\@vscode\ripgrep\bin\rg.exe` |
| `inno_updater.exe` | User | `%LOCALAPPDATA%\Programs\cursor\resources\app\node_modules\cursor-inno-updater\inno_updater.exe` |
| `inno_updater.exe` | System | `%ProgramFiles%\cursor\resources\app\node_modules\cursor-inno-updater\inno_updater.exe` |

### Windows paths

| Path | Description |
| --- | --- |
| `%LOCALAPPDATA%\Programs\cursor\` | Application binaries and bundled modules (user install) |
| `%ProgramFiles%\cursor\` | Application binaries and bundled modules (system install) |
| `%APPDATA%\Cursor\` | User data, settings, and workspace storage |

### macOS

Processes: `Cursor` and its helpers, whose names start with `Cursor Helper`. The process names are the same whichever folder the app is installed in, and the bundle ID is `com.todesktop.230313mzl4w4u92` in both, so a rule keyed on the process name or bundle ID covers every install.

A new install lands in `Grok Build.app`. An install that updated from an earlier Cursor version keeps its original `Cursor.app` folder. Add both paths.

| Path | Description |
| --- | --- |
| `/Applications/Grok Build.app/` | Application bundle, new installs |
| `/Applications/Cursor.app/` | Application bundle, installs updated from Cursor |

## Notes

- Both process exclusions and path exclusions may be needed. Some products use kernel-level minifilter drivers that scan all file I/O regardless of process.
- Why: the extension host reads JavaScript files from its install directory at startup; per-file scanning latency can exceed the startup timeout. Mainly affects startup. Grok Build's own files are code-signed binaries and bundled JavaScript, so excluding them is low-risk.
- Reading `fltmc` output: standard Windows drivers to ignore include `WdFilter`, `storqosflt`, `wcifs`, `CldFlt`, `bfs`, `FileCrypt`, `luafv`, `Wof`, `FileInfo`, `npsvctrig`, `bindflt`, and `UnionFS`; others are likely third-party security software. If the environment variable check returns any results, an EDR product is injecting code into every new process and an exclusion may be necessary.
- Verify: restart Grok Build and confirm Agent works without timing out; previously empty Extension Host logs (Cmd/Ctrl+Shift+P, "Output", "Extension Host") should show normal startup output.
- Troubleshooting: run the identification commands, add process and path exclusions in the products' consoles, restart and test Agent; if unresolved, export logs and contact Grok Build support.
- Grok Build administration is a separate product from Claude Code administration (anthropic-claude-code-admin) and from OpenCode Console (opencode-console).
- Source: https://docs.grok.com/build/agents-window/enterprise/endpoint-security (retrieved 2026-12-07)

## Related

- [Network configuration](./network-configuration.md)
- [Security and privacy hardening](./security-hardening.md)
