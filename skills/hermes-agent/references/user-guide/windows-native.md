# Windows (Native) Guide

Hermes runs natively on Windows 10 and 11 without WSL, Cygwin, or Docker. Covers install, feature matrix, UTF-8 console, Git Bash, the gateway as a Scheduled Task, editor handling, PATH, uninstall, and pitfalls.

## Signature / Usage

```powershell
# download, review, then run
Invoke-WebRequest https://hermesagent.com/install.ps1 -OutFile install.ps1
Get-Content install.ps1 | more
.\install.ps1
```

No admin rights required; installs to `%LOCALAPPDATA%\hermes\` and adds `hermes` to the User PATH (open a new terminal afterwards). Installer options are passed to the saved script:

Adapted (not in the official docs): the official page passes options through `& ([scriptblock]::Create((irm https://hermesagent.com/install.ps1))) -NonInteractive -Channel main`; here the options go to the saved, reviewed script.

```powershell
.\install.ps1 -NonInteractive -Channel main
```

## Options / Props

| Parameter | Purpose |
|---|---|
| `-Channel stable\|main` | `stable` (default): the latest published release. `main`: every commit, saved like `hermes update --set-channel main`. `$env:HERMES_INSTALL_CHANNEL` sets it for a plain `irm \| iex` |
| `-Branch NAME` | Select the source branch; default `main`. Another branch is installed at its tip |
| `-Commit SHA` | Select a commit after the branch checkout |
| `-HermesHome PATH` | Select the data directory |
| `-InstallDir PATH` | Select the source checkout directory |
| `-NonInteractive` | Skip setup and gateway stages that need input (`-SkipSetup` is a deprecated alias) |
| `-IncludeDesktop` | Build the desktop app and create shortcuts |
| `-ShowResolvedPaths` | Print resolved paths as JSON without installing |
| `-Verbose` | Stream every child command's output |
| `-Manifest` / `-ProtocolVersion` | Inspect the stage protocol used by the bootstrap GUI |
| `-Stage NAME -Json` | Run one stage and emit its result frame |

Windows-specific environment variables: `HERMES_DISABLE_WINDOWS_UTF8=1` (disable the UTF-8 stdio shim), `EDITOR` / `VISUAL` (default `notepad` if both unset), `HERMES_GATEWAY_INSTALL_START_NOW=1|0` and `HERMES_GATEWAY_INSTALL_START_ON_LOGIN=1|0` (answers for `hermes gateway install`).

Editor overrides (PowerShell): `$env:EDITOR = "code --wait"` (the `--wait` flag is required), `nvim`, `hx`, Notepad++.

Data layout: `%LOCALAPPDATA%\hermes\hermes-agent\` (source checkout), `tools\` (managed tool store), `installs\` (runtime selection and Python generations), `bin\` (CLI launchers), and the root for config, credentials, sessions, plugins, skills, logs.

## Notes

- The current script does not accept `-NoVenv` or `-Tag`. The installer: locates or stages Git for Windows, clones and optionally pins a commit, bootstraps uv, runs PM to provision Python 3.14, tools, and the `all` extra, mints launchers, prepares config, optionally builds the desktop, and writes the bootstrap-completion marker.
- MSIX / Microsoft Store: both the Microsoft Store package and the sideload `.appinstaller` MSIX bundle (x64 and ARM64) require Windows 11 22H2 or later (`10.0.22621.0`); on Windows 10 or earlier Windows 11 use the source installer (`install.ps1`) or WSL2. Install from the Microsoft Store or open the `.appinstaller` with Windows App Installer. Aliases `hermes`, `hermes-agent`, `hermes-acp`; inspect `Get-Command hermes -All` if shadowed. `hermes update` inside a bundled runtime does not run Git. `Hermes-Setup.exe` is a different bootstrap installer.
- PM owns managed tools (`hermes pm doctor`, `hermes pm install`); missing optional tools are fetched on demand only when `security.allow_lazy_installs` permits.
- Feature matrix: CLI, TUI, messaging gateway, cron, browser tool, MCP servers, local model servers, and web dashboard work natively; dashboard `/chat` embedded terminal uses ConPTY through `pywinpty` (a missing or broken native dependency can make it unavailable). Limits: Matrix native encrypted adapter is Linux-only; native Windows ARM64 excludes the `google-chat` extra, openWakeWord (Sherpa is the default wake word), and local Faster-Whisper STT.
- Shell commands run through Git Bash resolved by `pm.shell()`; MinGit is not a replacement for Git for Windows with Bash; the installer does not set `HERMES_GIT_BASH_PATH`.
- UTF-8 console: `configure_windows_stdio()` switches the console code page to 65001, reconfigures stdio to UTF-8 with `errors='replace'`, and sets `PYTHONIOENCODING` and `PYTHONUTF8`. `Ctrl+Enter` inserts a newline in Windows Terminal; on legacy `cmd.exe` use `Esc` then `Enter`.
- Gateway at login: `hermes gateway install` registers `schtasks /Create /TN Hermes_Gateway /XML <file>`, a logon-triggered task whose XML principal (`InteractiveToken`, `LeastPrivilege`) runs it at your login with standard permissions (registering it asks for UAC once; v1.0.0, earlier docs said `/SC ONLOGON /RL LIMITED` with no UAC; a gateway that finds itself elevated while the desktop runs with the normal token restarts itself under the desktop's token), falling back to a `Hermes_Gateway.vbs` launcher in the Startup folder; the gateway is spawned detached via `pythonw.exe`. Commands: `hermes gateway status|start|stop|restart|uninstall`. A Windows Service is not used; if you create one, name it `Hermes*` or point it inside the Hermes install so `hermes update` can identify it.

```powershell
hermes gateway install
hermes gateway status
```

- `hermes gateway install` on a terminal asks two questions, both defaulting to yes: start now, and start at login. Answer ahead with `--start-now` / `--no-start-now` and `--start-on-login` / `--no-start-on-login`, or the two variables above; without a terminal the defaults apply. `--start-on-login --no-start-now` registers login start without starting now; `--no-start-on-login` registers nothing and only starts the gateway in the background (with `--no-start-now` too, it does nothing and suggests `hermes gateway run`).
- Moving a dashboard backend to the gateway: Hermes never sets up `hermes dashboard` / `hermes serve` to start by itself, and migration is not automatic on Windows. `hermes gateway migrate --backends` exits 6, changes nothing and prints the steps for the backend found, one command per line; exit 3 means something blocks the move and no steps are printed until you fix what it names. Typical steps: `hermes -p default webapp --build-only`, `hermes -p default config set webapp.enabled true`, `... webapp.host 0.0.0.0`, `... webapp.port 9119`, `schtasks /End /TN "Hermes Dashboard"` and `schtasks /Change /TN "Hermes Dashboard" /DISABLE` (for a Startup-folder shortcut: `taskkill /PID <pid> /T /F`, then move the shortcut into `<home>\backend_migration\`), then `hermes -p default gateway restart` (or `install` / `start` when no gateway process runs, chosen by what `hermes gateway status` prints), then `hermes -p default webapp --status` (wait ~5 seconds if the gateway is not up yet). The Webapp builds its sign-in callback on `webapp.public_url` and never reads `HERMES_DASHBOARD_PUBLIC_URL` or `dashboard.public_url`, so copy the old public address across; `dashboard.basic_auth` sign-in settings apply to the Webapp too. Let running chat turns finish first.
- Uninstall: `hermes uninstall` (review `hermes uninstall --dry-run` first; `--full` also removes data, `--data` removes data only). MSIX/Store installs are removed through Windows Settings -> Apps. Do not recursively delete `%LOCALAPPDATA%\hermes`.
- Never use `os.kill(pid, 0)` on Windows (it maps to `CTRL_C_EVENT`); use `psutil.pid_exists()` or `gateway.status._pid_exists()`.
- Common pitfalls: `hermes: command not found` right after install (open a new shell); `WinError 193` (use the `.cmd` variant such as `npx.cmd`); `[scriptblock]::Create(...)` BOM error (official scriptblock form only; the saved-file `-File` / `.\install.ps1` form used on this page does not go through `[scriptblock]::Create`); gateway not staying up (`schtasks /Query /TN Hermes_Gateway /V /FO LIST`); `?` characters in the CLI (check `HERMES_DISABLE_WINDOWS_UTF8`, use Windows Terminal); BOM inside YAML folded scalars breaks parsing.
- No implicit current-folder search (v1.0.2): Windows looks for a bare program name (`git`, `rg`, `node`, `powershell`) in the parent process's current directory before `PATH` (both `CreateProcess` and `cmd.exe`), so a `git.exe` committed to the repo Hermes works in would run as you. Hermes's entry points (CLI, gateway, TUI, desktop backend) import `hermes_bootstrap` first, which defines `NoDefaultCurrentDirectoryInExePath` in the process environment (the standalone update check sets the same variable). That removes only the implicit lookup: an explicit path (`.\tools\foo.exe`) and a relative `PATH` entry you added yourself (`.`) still work. On Python 3.11, in processes started through those entry points, `shutil.which()` skips the implicit entry for a bare executable name, as Python 3.12+ does when the variable is set. Child processes inherit the variable, including MCP stdio servers; inside `cmd.exe` children, including npm/npx lifecycle scripts, a program in the current folder must be called as `.\foo` if its folder is not already on `PATH` (tools in `node_modules\.bin` are on `PATH` and keep working). Git Bash (the terminal tool) never searched the current folder, so nothing changes there.
- Browser tool (`browser_exec`) is part of Hermes's Python environment. The self-contained MSIX ships the driver (`browser-harness`) and the pinned Chromium in its payload, signed with the app's certificate so Smart App Control allows it. Without the MSIX, Hermes launches the pinned Chromium that PM installs (`hermes pm install chromium` if missing); that build is unsigned and Smart App Control can block it. Set `browser.executable_path` to use another Chromium-family binary. Cloud browsers are selected in `hermes tools`. On Windows ARM64 the pinned Chromium is the x64 build and runs under x64 emulation. For timeouts run `hermes doctor` and `hermes pm doctor`; a slow first Chromium start can be given more time with `browser.command_timeout` (the launch timeout floor, in seconds).
- Source note: the WSL2 guide states the dashboard `/chat` embedded terminal pane is WSL2-only, while this page states it works natively through ConPTY. The two pages differ; treat the native availability as dependent on a working `pywinpty`.
- Adapted: the official page shows a plain `irm | iex` form and `& ([scriptblock]::Create((irm https://hermesagent.com/install.ps1))) -NonInteractive -Channel main` for options (v0.22.2: `-Branch main`); this page uses the canonical `hermesagent.com/install.ps1` URL and saves the script with `-OutFile` for review before running instead of piping into `iex`. The BOM pitfall above applies to the official scriptblock form.
- Source: https://hermesagent.com/docs/user-guide/windows-native (v1.0.3, retrieved 2026-12-13; some facts updated to v1.0.8 on 2026-12-23; v1.0.3 -> v1.0.8 differences reviewed 2026-12-24)

### Migration (v0.22 -> v0.23)

- Migration (v0.22 -> v0.23): installer gains `-Channel stable|main` (default `stable`); `-Branch` still works. The `agent-browser` Node-version troubleshooting entry was removed from the v0.23.1 page, which now describes the browser tool as part of Hermes's Python environment.

## Related

- [windows-wsl-quickstart.md](./windows-wsl-quickstart.md)
- [desktop.md](./desktop.md)
