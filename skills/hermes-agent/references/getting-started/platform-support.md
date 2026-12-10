# Platform Support

Hermes Agent classifies supported platforms into tiers by maintenance priority: Tier 1 (highest priority), Tier 2 (best effort), and explicitly unsupported distribution methods.

## Options / Props

| Tier | Platforms | Installation methods | Notes |
|------|-----------|----------------------|-------|
| Tier 1 (highest priority) | macOS (Apple Silicon) | Hermes Desktop, `install.sh` | "We strive to never break installations and updates for these" |
| Tier 1 (highest priority) | Windows 10 / 11 (x86_64, aarch64) | Microsoft Store / MSIX desktop, `install.ps1` | Desktop bundles (Microsoft Store and `.appinstaller` MSIX, x64 or ARM64) require Windows 11 22H2 or later (`10.0.22621.0`); Windows 10 and Windows 11 earlier than 22H2 use `install.ps1` or WSL2. Optional dependencies have architecture limits |
| Tier 1 (highest priority) | Linux / WSL2 (x86_64, aarch64) | `install.sh` | Tested on the latest Ubuntu and WSL2. `install.sh` works broadly if the distro has glibc, systemd, and follows the Filesystem Hierarchy Standard. Desktop AppImages require Ubuntu 22.04 / Debian 12 (`glibc 2.35`) on `x86_64` (CUDA/ROCm local engines require `glibc 2.38`) or Ubuntu 24.04 / Debian 13 (`glibc 2.39`) on `arm64`; no download page lists them yet |
| Tier 1 (highest priority) | Docker Container (x86_64, aarch64) | `docker pull` | Docker installs do not support `hermes update`. Updating is done by running a new image |
| Tier 2 (best effort) | Nix (macOS, Linux, NixOS) | Nix flake and modules | Nix owns runtime installation and updates |
| Tier 2 (best effort) | Android / Termux (aarch64) | Signed APT repository, then `pkg install hermes-agent` | Prerelease package with Python, Node, and TUI. Only releases cut with `--with termux` (and `windows` and `macos-arm64`) update the APT channel. Run the gateway in a Termux session; Android can terminate background processes |

## Build targets and support priority

- Releases build the macOS desktop bundle (`Hermes Agent.app`) for Apple Silicon (`arm64`) on macOS 13 Ventura or later (`LSMinimumSystemVersion` `13.0`, matching Electron 44's OS floor); no release or CI workflow builds or tests an Intel macOS (`x64`) bundle. The macOS update feed is arm64-only, so Intel Macs installed from an older desktop bundle get no update. Intel Macs and macOS 12 Monterey or earlier should use the CLI / source installer (`install.sh`).
- Windows desktop bundles (Microsoft Store package and signed `.appinstaller` MSIX bundle, x64 and ARM64) require Windows 11 22H2 or later (`10.0.22621.0`); Windows 10 and earlier Windows 11 use `install.ps1` or WSL2.
- The Termux APT package is not built by default: a release includes it only when cut with `release.py release --with termux`. A release without Termux leaves the Termux APT channel on its previous release.
- The legacy `Hermes-Setup.dmg` bootstrap installer is Apple Silicon only; on an Intel Mac it reports "not supported on this Mac".
- Linux desktop AppImages (`x86_64` on Ubuntu 22.04 / Debian 12 `glibc 2.35+`, optional CUDA/ROCm engines on `glibc 2.38+`; `arm64` on Ubuntu 24.04 / Debian 13 `glibc 2.39+`) are built and install-smoked on canary tags. A canary updates the in-app updater feeds (`releases/linux/canary/canary-linux{,-arm64}.yml`) only when both architectures build and pass that smoke; otherwise the feeds keep the previous canary. A stable release cut with `release.py release --with linux` updates `releases/linux/stable/stable-linux{,-arm64}.yml` only after the release publishes, and only when the stable sequencer's reconcile finds the receipt recording that both architectures passed; otherwise the stable feeds stay where they were. Until Linux joins default release gating, default stable cuts leave Linux feeds unchanged. No release download page lists Linux AppImages yet, so `install.sh` remains the Linux installer.

## Unsupported Methods

Not supported; PRs to fix them are not accepted and compatibility code may be removed at any point:

- Android / Termux on non-aarch64 devices (aarch64 is supported via the APT package)
- Installs via the AUR
- 32-bit x86 macOS, Intel x86_64 macOS desktop bundles (none are built), and desktop bundles on macOS 12 Monterey or earlier (use `install.sh` instead)
- Windows desktop bundles (Microsoft Store or `.appinstaller` MSIX) on Windows 10 or Windows 11 earlier than 22H2 (use `install.ps1` or WSL2 instead)
- Installs via `pypi` (e.g. `uv tool install hermes-agent`, `pip install hermes-agent`)
- Installs via `brew` (`brew install hermes-agent`)

## Notes

- Tier 1 platforms receive top priority for bug fixes and regressions; Tier 2 platforms "may break, and we can't promise we'll fix them promptly when they break."
- Users on unsupported distribution methods are directed to switch to a supported installation method.
- Updated against Hermes docs v1.0.0 (earlier revisions: v0.22.2, v0.23.1): the earlier "macOS on Intel is unsupported" line became a conditional build (see Build targets above), and the Nix note changed from a stability remark to "Nix owns runtime installation and updates".
- Changed in v0.23.1 and unchanged in v1.0.0: the conditional Intel macOS build (`release.py release --with macos-intel`) is gone; no Intel macOS (`x64`) bundle is built or tested. The Tier 2 Android / Termux row still mentions `--with termux` (and `windows` and `macos-arm64`) from the v0.22.2 table, which this diff did not touch.
- Source: https://hermes-agent.nousresearch.com/docs/getting-started/platform-support (pinned to v1.0.0, retrieved 2026-12-09)

## Related

- [Installation](./installation.md)
- [Quickstart](./quickstart.md)
