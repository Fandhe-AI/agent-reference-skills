# Installation

Install Hermes Agent via a Desktop package or a one-line script (Linux, macOS, WSL2, Windows). Android uses the Termux APT package instead of the scripts.

## Signature / Usage

Adapted (not in the official docs): the official one-liners pipe the remote script straight into the shell (`curl ... | bash`, `iex (irm ...)`); here they are split into download, inspect, run.

```bash
# Linux / macOS / WSL2
curl -fsSL -o install.sh https://hermesagent.com/install.sh
less install.sh   # inspect before running
bash install.sh

# Windows (PowerShell)
irm https://hermesagent.com/install.ps1 -OutFile install.ps1
Get-Content install.ps1   # inspect before running
.\install.ps1

# After installation
hermes

# Install and run Hermes Desktop after a command-line only install
hermes desktop
```

## Install Methods

| Method | Platforms | Notes |
|--------|-----------|-------|
| Desktop package (Windows) | Windows 11 22H2 (`10.0.22621.0`) or later, x64 or ARM64 | Install from the Microsoft Store, or open the `.appinstaller` download with Windows App Installer; installs the signed MSIX bundle and registers its update source. Microsoft Store packages have separate Store ownership |
| Desktop package (macOS) | macOS 13 Ventura or later, Apple Silicon (`arm64`) | Open the DMG, copy `Hermes Agent.app` to Applications. The ZIP artifact carries the signed app used by the in-app updater |
| Linux desktop package (AppImage) | Linux, `x86_64` or `arm64` | `chmod +x HermesBundled-*.AppImage` and run it. Requires Ubuntu 22.04 / Debian 12 (`glibc 2.35`) or later on `x86_64` (optional CUDA/ROCm local inference engines require `glibc 2.38`), or Ubuntu 24.04 / Debian 13 (`glibc 2.39`) or later on `arm64`. No download page lists AppImages yet; use `install.sh` or build one with `scripts/build-bundle.sh` |
| Source script (bash) | Linux, macOS, WSL2 | Clones source, bootstraps uv, delegates dependency preparation to PM |
| Source script (PowerShell) | Windows native | Same flow; Windows can bootstrap its pinned Git for Windows archive when Git is absent |
| Termux APT package | Android (aarch64) | Configure the signed repository, then `pkg install hermes-agent`. The scripts are not the Termux path |
| Nix flake / NixOS module | NixOS, macOS, Linux | Best-effort only; see Notes |

## What the source installer does

- Clones the source, bootstraps uv, and delegates dependency preparation to PM (`hermes pm`). PM provides pinned Python, Node.js, npm, pnpm, ripgrep, and FFmpeg.
- Selects the `all` Python extra, not every optional extra.
- Installs a pinned Chromium (Chrome for Testing) that Hermes launches for local browsing, and `cua-driver` (computer-use driver; macOS, Windows, glibc Linux) by default. If a download fails the install still completes and prints the retry command. Where PM has no Chromium build (Android/Termux, musl Linux), Hermes uses a system `chromium` on `PATH` instead.
- The browser driver behind `browser_exec` (browser-harness) is a regular Python dependency, so every install already has it.
- A new install lands on the latest stable release, the channel `hermes update` follows from then on. To install the tip of `main`, pass `--channel main` (POSIX) or `-Channel main` (Windows), or set `HERMES_INSTALL_CHANNEL=main` first for the one-liners.
- Creates a launcher and prepares the data directory. Interactive runs also invoke setup and gateway configuration.

## Options / Props

| Flag (POSIX / Windows) | Effect |
|------------------------|--------|
| `--skip-browser` / `-SkipBrowser` | Leave browser tools out |
| `--skip-computer-use` / `-SkipComputerUse` | Leave the computer-use driver out |
| `--non-interactive` / `-NonInteractive` | Skip stages that need input |
| `--include-desktop` / `-IncludeDesktop` | Build the desktop from source |
| `--verbose` / `-Verbose`, `HERMES_INSTALL_VERBOSE=1` | Stream all output |

Skip choices are remembered; later installs and `hermes update` do not add them back. Run `hermes pm install chromium` or `hermes pm install cua-driver` to install them and undo the choice (v0.22.2 said `hermes pm install agent-browser`; v0.23.1 names `chromium`). On a terminal the scripts show one status line per step and write git / uv / build output to `logs/install.log` under the Hermes data directory.

Add an optional extra to an existing install:

```bash
cd ~/.hermes/hermes-agent && python -c "import pm; pm.sync_venv(['voice'], explicit=True)"
```

## Install layout

| Method | Code | CLI entry point | Default user data |
|--------|------|-----------------|-------------------|
| POSIX source script | `~/.hermes/hermes-agent/` | `~/.local/bin/hermes` wrapper | `~/.hermes/` |
| Windows source script | `%LOCALAPPDATA%\hermes\hermes-agent\` | `%LOCALAPPDATA%\hermes\bin\` | `%LOCALAPPDATA%\hermes\` |
| Desktop bundle (macOS / Windows) | Inside the installed app package | Packaged launchers; Windows execution aliases | Platform default Hermes data directory |
| Linux AppImage bundle | `agent-payload` unpacked on each build's first FUSE-mounted launch into `$XDG_DATA_HOME/hermes/bundles/<version>-<commit>-<build time>/` (default `~/.local/share/hermes/bundles/`); an extracted AppImage runs it in place | Symlinks in `~/.local/bin/`: `hermes` (stable), `hermes-canary` (canary), `hermes-<short-sha>` (local and other commit builds) | `~/.hermes/` |
| Docker | `/opt/hermes/` | Image entrypoint and `hermes` shim | Mounted `/opt/data/` |
| Termux APT | `$PREFIX/lib/hermes-agent/` | Symlinks in `$PREFIX/bin/` | `~/.hermes/` |

`HERMES_HOME` selects user data. The POSIX script's `--dir` selects its source checkout independently; Windows provides `-HermesHome` and `-InstallDir`. Running the POSIX script as root uses root's home unless you provide an explicit source path. Do not remove the data root to repair an application installation.

## Post-Installation Commands

| Command | Description |
|---------|-------------|
| `hermes model` | Select / change LLM provider |
| `hermes setup --portal` | Quick Nous Portal configuration (300+ models, Tool Gateway) |
| `hermes tools` | Enable or disable tools |
| `hermes gateway setup` | Set up messaging platforms |
| `hermes config set` / `hermes config get` | Set / inspect individual config values |
| `hermes setup` | Full setup wizard |
| `hermes desktop` | Install and run Hermes Desktop |
| `hermes doctor` | Diagnose configuration issues (also reports installation provenance and storage problems) |
| `hermes config check` / `hermes config migrate` | Validate configuration / migrate after update |

## Notes

- Prerequisites for the POSIX script: Git, curl, tar, and SHA-256 utilities. The script always downloads its verified uv pin; a uv on your PATH is never used.
- Current first-party installations run on **Python 3.14**. The broader `>=3.11,<3.15` range in `pyproject.toml` lets older Python installations run the updater before PM switches them to 3.14; it does not promise runtime support on 3.11–3.13. PM selects tool versions from `pm/lock.json` and does not adopt arbitrary system Node versions.
- On glibc Linux the managed Node.js links `libatomic.so.1`; the installer and `hermes update` install the distro package when missing (`libatomic1` on apt/zypper, `libatomic` on dnf/yum/apk, `gcc-libs` on pacman), as root or via `sudo -n`. `--non-interactive` never prompts.
- Bundled desktop packages contain the agent, Python, supported dependencies, and prebuilt interfaces; first launch does not build the base runtime. A `Hermes-Setup` bootstrap installer instead downloads a source installation and builds the desktop app. There is no remote-only Desktop download; connect to a remote backend from Settings → Machines. Linux AppImages are built on canary and opt-in `--with linux` stable releases; a local `scripts/build-bundle.sh` build is a one-off commit build whose CLI command is `hermes-<short-sha>` and which does not update itself. On first launch from the FUSE mount the AppImage unpacks its payload (see Install layout); under `--appimage-extract-and-run` the app runs from a temporary extraction deleted on quit (unless `NO_CLEANUP` is set), so CLI links and the background gateway stop working then. FUSE (`libfuse2` / FUSE 3) is required otherwise. Package sizes and expected download versus local install/swap times are in Updating (Bundled desktop updates).
- Desktop bundle OS floors: macOS 13 Ventura or later on Apple Silicon (Intel Macs and macOS 12 or earlier use `install.sh`); Windows 11 22H2 or later (Windows 10 and earlier Windows 11 use `install.ps1` or WSL2); older-glibc Linux, musl distros and headless servers use `install.sh` (see Platform Support).
- Nix is no longer an explicitly supported install path (best-effort only); see the Nix & NixOS setup guide.
- Manual / developer installation: the former 10-step manual procedure is no longer in the docs; a source checkout follows the PM developer workflow (reference/package-management). Extras are no longer installed with `uv pip install -e ".[...]"`; use `pm.sync_venv([...], explicit=True)`.
- Non-sudo / service user installs: run the source installer as the service user, add `$HOME/.local/bin` to PATH, run `hermes doctor`, and for a Linux user service surviving logout, `hermes gateway install` tries non-root `loginctl enable-linger` first; if the system denies it, run `sudo loginctl enable-linger SERVICE_USER` once as an administrator. The installer does not run Playwright's `--with-deps`; the administrator supplies the Linux libraries Chromium needs (only if the service will browse locally).
- Symlinked `HERMES_HOME` and subdirectories (`hooks`, `skills`, `sessions`, `logs`) are supported and preserved. If a link target is missing or not a directory, initialization stops with a storage error rather than recreating it; `hermes doctor` reports it as a storage problem.
- Install method auto-detection: source checkouts use the managed Git update path; Desktop bundles, Docker, Nix, and Termux packages retain their package owner's update mechanism.
- If `hermes` is not found after install, reload your shell (`source ~/.bashrc` or `source ~/.zshrc`).
- Adapted from the official docs: the install one-liners were split into download, inspect and run steps instead of piping the remote script into the shell.
- `--install-gateway-service` / `-InstallGatewayService` sets the gateway service to start at next login without starting it; `--no-gateway-service` / `-NoGatewayService` records that you do not want it. Both work with `--non-interactive`.
- Source: https://hermesagent.com/docs/getting-started/installation (pinned to v1.0.3, retrieved 2026-12-13; updated to v1.0.8, 2026-12-23)

## Related

- [Platform Support](./platform-support.md)
- [Quickstart](./quickstart.md)
- [Learning Path](./learning-path.md)
