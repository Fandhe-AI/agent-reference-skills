# Manual Installation

Source: https://biomejs.dev/installation/install-biome

Biome is distributed as an npm package and as a standalone executable. If the project has a package manager, install with it; if you do not use Node.js (or would need a `package.json` only for Biome), use the standalone executable (including the install script). When installed with a package manager, run it via the package manager; with the install script, run `biome` directly.

## Package manager

`@biomejs/biome` を開発依存としてインストール。`-E` で exact version を固定（全員と CI が同じ版を使うため）。

```bash
npm i -D -E @biomejs/biome
pnpm add -D -E @biomejs/biome
yarn add -D -E @biomejs/biome
bun add -D -E @biomejs/biome
deno add -D npm:@biomejs/biome
```

## Standalone executable

Node.js 不要。インストール後は `biome` として直接実行する。

### サポートプラットフォーム

| Platform     | `arm64`                        | `x64`            |
|--------------|--------------------------------|------------------|
| Windows      | `win32-arm64`                  | `win32-x64`      |
| macOS        | `darwin-arm64` (Apple silicon) | `darwin-x64`     |
| Linux        | `linux-arm64`                  | `linux-x64`      |
| Linux (musl) | `linux-arm64-musl`             | `linux-x64-musl` |
| Android (Termux) | `android-arm64`            | `android-x64`    |

WSL 内では Linux 版を使う。

### Install script

Downloads the latest stable binary and adds it to `PATH`. The install location is `${XDG_BIN_HOME:-$HOME/.local/bin}` on macOS / Linux and `%LOCALAPPDATA%\Biome\bin` on Windows. After installation, you may need to restart your shell to run `biome`.

The official docs pipe the installer straight into the shell (bash and PowerShell); the pipe form is omitted here. Download, inspect, then run in three steps.

Adapted (not in the official docs): the piped execution is split into three steps: save the script, inspect its contents, then run it.

```bash
curl -fsSL https://biomejs.dev/install -o biome-install.sh
less biome-install.sh
bash biome-install.sh
```

Adapted (not in the official docs): the PowerShell version is likewise split into three steps: save, inspect, then run.

```powershell
irm https://biomejs.dev/install.ps1 -OutFile biome-install.ps1
Get-Content biome-install.ps1
./biome-install.ps1
```

To install a specific version, run `bash biome-install.sh --version <version>` for bash, or set the `BIOME_VERSION` environment variable before running the downloaded script for PowerShell.

| Purpose | bash | PowerShell |
| --- | --- | --- |
| Change the install location | Environment variable `BIOME_INSTALL_DIR` | Environment variable `BIOME_INSTALL_DIR` |
| Do not modify shell configuration or `PATH` | `--no-modify-path` | `-NoModifyPath` |
| Reinstall an already installed version | `--force` | `-Force` |

### Homebrew（macOS / Linux）

```bash
brew install biome
```

### Winget（Windows、コミュニティ保守）

```bash
winget install biomejs.biome
```

### Arch Linux（pacman、extra リポジトリ、コミュニティ保守）

```bash
pacman -S biome
```

`extra` は `/etc/pacman.conf` で既定有効。無効なら `[extra]` と `Include = /etc/pacman.d/mirrorlist` のコメントを外す。

### Docker

Official images are `amd64` (`x64`) / `arm64`. Tags exist for each major, minor, and patch: `ghcr.io/biomejs/biome:{major}` / `:{major}.{minor}` / `:{major}.{minor}.{patch}`. The working directory is `/code`.

```bash
docker run -v "$(pwd)":/code ghcr.io/biomejs/biome check
docker run -v "$(pwd)":/code ghcr.io/biomejs/biome check --write
```

### GitHub release

GitHub の [latest release](https://github.com/biomejs/biome/releases) からプラットフォーム用バイナリをダウンロードし、実行権限を付与する（URL 形式: `https://github.com/biomejs/biome/releases/download/@biomejs/biome@<version>/biome-<platform>`、Windows は `.exe`）。

```bash
# macOS (Apple silicon)
curl -L https://github.com/biomejs/biome/releases/download/@biomejs/biome@2.6.12/biome-darwin-arm64 -o biome
chmod +x biome
```

`./biome` として実行するか、`PATH` 上のディレクトリへ移動して `biome` として実行する。

## Upgrade Biome

For the upgrade procedure (package manager / `biome upgrade` / `biome migrate --write`), `BIOME_DISTRIBUTION`, per-major guides, and the versioning policy, see `upgrade-biome.md` (the official docs split these into a separate page `/installation/upgrade-biome` in 2.6).

## Notes

- 公式の `/guides/manual-installation` は `/installation/install-biome` へリダイレクトされる
- Source: https://biomejs.dev/installation/install-biome/ (website commit 7e55b3de, 2.6.10, retrieved 2026-12-10)
- The 2.6.12 release URL `https://github.com/biomejs/biome/releases/download/@biomejs/biome@2.6.12/biome-darwin-arm64` was confirmed to return HTTP 200 (2026-12-23). The code examples on the official page embed the version at runtime
- パスに空白を含む場合に備えて `$(pwd)` をクォートする（`"$(pwd)"`）
