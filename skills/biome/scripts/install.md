# install

Biome をプロジェクトまたはシステムにインストールするコマンド集。

## npm でのインストール

```sh
npm install -D -E @biomejs/biome
```

`-E` フラグでバージョンを固定することを推奨。

## pnpm でのインストール

```sh
pnpm add -D -E @biomejs/biome
```

## yarn でのインストール

```sh
yarn add -D -E @biomejs/biome
```

## bun でのインストール

```sh
bun add -D -E @biomejs/biome
```

## deno でのインストール

```sh
deno add -D npm:@biomejs/biome
```

## インストールスクリプトでのインストール（Node.js 不要）

公式のワンライナーは `curl -fsSL https://biomejs.dev/install | bash`（macOS / Linux）と `irm https://biomejs.dev/install.ps1 | iex`（Windows PowerShell）。ここでは download → inspect → run の 3 段に分ける。最新の stable バイナリを入れて `PATH` に追加する（インストール先: `${XDG_BIN_HOME:-$HOME/.local/bin}` / `%LOCALAPPDATA%\Biome\bin`）。

Adapted (not in the official docs): パイプ実行を、スクリプトを保存・内容確認してから実行する 3 段に分けた。

```sh
curl -fsSL https://biomejs.dev/install -o biome-install.sh
less biome-install.sh
bash biome-install.sh
```

Adapted (not in the official docs): PowerShell 版も保存・内容確認してから実行する 3 段に分けた。

```powershell
irm https://biomejs.dev/install.ps1 -OutFile biome-install.ps1
Get-Content biome-install.ps1
./biome-install.ps1
```

版の指定は `bash biome-install.sh --version 2.6.10`（`-v`）、PowerShell は `$env:BIOME_VERSION = "2.6.10"` を設定してから実行する。ほかのオプション: `BIOME_INSTALL_DIR`（インストール先）、`--no-modify-path` / `-NoModifyPath`（`PATH` を変更しない）、`--force` / `-Force`（再インストール）。実行後はシェルの再起動が必要な場合がある。

## Homebrew でのインストール（macOS / Linux）

```sh
brew install biome
```

## winget でのインストール（Windows）

```sh
winget install biomejs.biome
```

## Arch Linux でのインストール

```sh
pacman -S biome
```

## Docker イメージのタグ

```text
ghcr.io/biomejs/biome:{major}
ghcr.io/biomejs/biome:{major}.{minor}
ghcr.io/biomejs/biome:{major}.{minor}.{patch}
```

`amd64` / `arm64` 対応。メジャー・マイナー・パッチ各バージョンのタグが存在する。実行例は docker.md を参照。

## パッケージマネージャーでのアップグレード（詳細は `references/guides/upgrade-biome.md`）

```sh
npm i -D -E @biomejs/biome@latest
```

pnpm / yarn / bun は `add -D -E @biomejs/biome@latest`、deno は `deno add -D npm:@biomejs/biome@latest`。メジャーアップグレード後は `biome migrate` で設定変更を確認し、`--write` で適用する。

## スタンドアロンバイナリのアップグレード

```sh
biome upgrade
```

Homebrew 経由かスタンドアロンかを自動判定する。誤判定時は環境変数 `BIOME_DISTRIBUTION`（`npm` / `homebrew` / `standalone`）で上書きする。Winget・pacman でインストールした場合は各ツールで更新する。

## バイナリを直接ダウンロード（macOS ARM64）

```sh
curl -L https://github.com/biomejs/biome/releases/download/@biomejs/biome@2.6.10/biome-darwin-arm64 -o biome
chmod +x biome
```

## バイナリを直接ダウンロード（Linux x86_64）

```sh
curl -L https://github.com/biomejs/biome/releases/download/@biomejs/biome@2.6.10/biome-linux-x64 -o biome
chmod +x biome
```

## バイナリを直接ダウンロード（Windows x86_64、PowerShell）

```powershell
Invoke-WebRequest -Uri "https://github.com/biomejs/biome/releases/download/@biomejs/biome@2.6.10/biome-win32-x64.exe" -OutFile "biome.exe"
```

URL 中のバージョン（`2.6.10`）は取得日（2026-12-10）時点の最新 stable（macOS ARM64 の URL は HTTP 200 を確認済み）。他プラットフォームは `darwin-x64` / `linux-arm64` / `linux-x64-musl` / `linux-arm64-musl` / `win32-arm64`（Android / Termux は `android-arm64` / `android-x64`）が存在する。
