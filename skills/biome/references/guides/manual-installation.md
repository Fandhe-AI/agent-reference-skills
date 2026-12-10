# Manual Installation

Source: https://biomejs.dev/installation/install-biome

Biome は npm パッケージと standalone 実行ファイルで配布される。プロジェクトに package manager があるならそれでインストールし、Node.js を使わない場合（または Biome のためだけに `package.json` が必要になる場合）は standalone（インストールスクリプトを含む）を使う。パッケージマネージャーでインストールした場合は package manager 経由で実行し、インストールスクリプトの場合は `biome` を直接実行する。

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

最新の stable バイナリをダウンロードして `PATH` に追加する。インストール先は macOS / Linux が `${XDG_BIN_HOME:-$HOME/.local/bin}`、Windows が `%LOCALAPPDATA%\Biome\bin`。インストール後に `biome` を実行するにはシェルの再起動が必要な場合がある。

公式のワンライナーは bash 用が `curl -fsSL https://biomejs.dev/install | bash`、PowerShell 用が `irm https://biomejs.dev/install.ps1 | iex`。ここでは download → inspect → run の 3 段に分ける。

Adapted (not in the official docs): パイプ実行を、スクリプトを保存・内容確認してから実行する 3 段に分けた。

```bash
curl -fsSL https://biomejs.dev/install -o biome-install.sh
less biome-install.sh
bash biome-install.sh
```

Adapted (not in the official docs): PowerShell 版も同様に保存・内容確認してから実行する 3 段に分けた。

```powershell
irm https://biomejs.dev/install.ps1 -OutFile biome-install.ps1
Get-Content biome-install.ps1
./biome-install.ps1
```

特定の版を入れる場合、bash は `bash biome-install.sh --version <version>`（公式は `curl ... | bash -s -- --version <version>`）、PowerShell は環境変数 `BIOME_VERSION` を設定してからスクリプトを実行する（公式は `$env:BIOME_VERSION = "<version>"` の後に `irm ... | iex`）。

| 目的 | bash | PowerShell |
| --- | --- | --- |
| インストール先の変更 | 環境変数 `BIOME_INSTALL_DIR` | 環境変数 `BIOME_INSTALL_DIR` |
| シェル設定・`PATH` を変更しない | `--no-modify-path` | `-NoModifyPath` |
| インストール済みの版を再インストール | `--force` | `-Force` |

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

公式イメージは `amd64`（`x64`）/ `arm64`。タグはメジャー・マイナー・パッチごとに存在: `ghcr.io/biomejs/biome:{major}` / `:{major}.{minor}` / `:{major}.{minor}.{patch}`。作業ディレクトリは `/code`。

```bash
docker run -v "$(pwd)":/code ghcr.io/biomejs/biome check
docker run -v "$(pwd)":/code ghcr.io/biomejs/biome check --write
```

### GitHub release

GitHub の [latest release](https://github.com/biomejs/biome/releases) からプラットフォーム用バイナリをダウンロードし、実行権限を付与する（URL 形式: `https://github.com/biomejs/biome/releases/download/@biomejs/biome@<version>/biome-<platform>`、Windows は `.exe`）。

```bash
# macOS (Apple silicon)
curl -L https://github.com/biomejs/biome/releases/download/@biomejs/biome@2.6.10/biome-darwin-arm64 -o biome
chmod +x biome
```

`./biome` として実行するか、`PATH` 上のディレクトリへ移動して `biome` として実行する。

## Upgrade Biome

アップグレード手順（package manager / `biome upgrade` / `biome migrate --write`）、`BIOME_DISTRIBUTION`、メジャーごとのガイド、バージョニング方針は `upgrade-biome.md` を参照（公式は 2.6 で独立ページ `/installation/upgrade-biome` に分離した）。

## Notes

- 公式の `/guides/manual-installation` は `/installation/install-biome` へリダイレクトされる
- Source: https://biomejs.dev/installation/install-biome/ (website commit 7e55b3de, 2.6.10, 取得 2026-12-10)
- 2.6.10 の release URL `https://github.com/biomejs/biome/releases/download/@biomejs/biome@2.6.10/biome-darwin-arm64` は HTTP 200 を確認済み。公式ページのコード例は版を実行時に埋め込む
- パスに空白を含む場合に備えて `$(pwd)` をクォートする（`"$(pwd)"`）
