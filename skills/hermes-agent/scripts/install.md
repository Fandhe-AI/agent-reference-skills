# Install

Hermes Agent のインストールと依存パッケージ（PM 管理）の操作。対象は v1.1.1 の公式ドキュメント（インストーラーの手順そのものは v0.22.2 から変更なし）。

## クイックインストール（Linux / macOS / WSL2）

```bash
curl -fsSLo hermes-install.sh https://hermesagent.com/install.sh
less hermes-install.sh   # review before running
bash hermes-install.sh
```

公式はダウンロード結果をそのままシェルへ渡す形式を案内しているが、ここでは保存・確認してから実行する形に変更した。事前に必要なのは Git、curl、tar、SHA-256 ユーティリティ。Python 3.14、Node.js、npm、ripgrep、FFmpeg は PM（package management）が pin したバージョンを供給する（システムの Node は採用されない）。ソースインストールは Python extra `all` を選択する。

## クイックインストール（Windows ネイティブ）

```powershell
irm https://hermesagent.com/install.ps1 -OutFile install.ps1
notepad install.ps1   # review before running
powershell -ExecutionPolicy Bypass -File .\install.ps1
```

公式は `iex (irm ...)` 形式を案内しているが、ここでは保存・確認してから実行する形に変更した。PowerShell で実行する。Git が無い場合は pin 済みの Git for Windows アーカイブが自動で取得される。オプションは `.\install.ps1 -NonInteractive` のようにファイル名の後ろへ付ける（公式の例示は scriptblock 形式のため、-File 実行時の挙動は要確認）。

## インストーラーのオプション

| 用途 | POSIX | Windows |
| --- | --- | --- |
| ブラウザツールを除外 | `--skip-browser` | `-SkipBrowser` |
| computer-use ドライバーを除外 | `--skip-computer-use` | `-SkipComputerUse` |
| 入力を要するステージを省略 | `--non-interactive` | `-NonInteractive` |
| デスクトップをソースからビルド | `--include-desktop` | `-IncludeDesktop` |
| 詳細ログを出力 | `--verbose` | `-Verbose` |
| main の先頭を導入（既定は最新 stable リリース） | `--channel main` | `-Channel main` |

既定では `chromium`（Hermes が起動するブラウザ）と `cua-driver` も PM がインストールする（v0.22 の `agent-browser` から改称。ブラウザの除外は旧名 `--without agent-browser` も受け付けられ `chromium` として扱われる）。除外した選択は記憶され、以降のインストールや `hermes update` でも再追加されない。オプションの渡し方（引数の与え方）は公式に例示がないため、各スクリプトの `--help` 等で確認する（要確認）。

## 除外したツールの後付けインストール

```bash
hermes pm install chromium
hermes pm install cua-driver
```

名前を指定すると、以前に除外した選択が取り消される。除外した Python extra（`[all]` に含まれないもの。例: `matrix`）は `hermes pm install --extra <EXTRA>` で戻す（`hermes pm install --without <EXTRA>` で外す）。

## インストール後の確認

```bash
hermes doctor
```

設定・依存関係・インストール由来（provenance）を診断する。

## シェルのリロード（hermes コマンドが見つからない場合）

```bash
source ~/.bashrc
# または
source ~/.zshrc
```

## オプション機能（Python extra）の追加

```bash
cd ~/.hermes/hermes-agent && python -c "import pm; pm.sync_venv(['<extra>'], explicit=True)"
```

公式ドキュメントに登場する extra 名: `messaging`（Telegram / Discord / Slack 等の共通依存）、`voice`（ローカル STT の faster-whisper）、`mcp`、`acp`、`anthropic`、`bedrock`、`otlp`、`tts-premium`、`edge-tts`、`azure-identity`。複数指定は `['voice', 'messaging']` のようにリストへ並べる。

> **警告**: 生の `pip` / `uv` コマンドで Hermes の環境を直接変更しない（PM が世代管理するため）。Docker はオンデマンド依存インストールが無効。

## MCP サポートのみ追加

```bash
cd ~/.hermes/hermes-agent && python -c "import pm; pm.sync_venv(['mcp'], explicit=True)"
```

## ACP サポートのみ追加

```bash
cd ~/.hermes/hermes-agent && python -c "import pm; pm.sync_venv(['acp'], explicit=True)"
```

標準の `[all]` に ACP は含まれるため、通常は追加不要。

## ローカル音声処理（faster-whisper）

```bash
cd ~/.hermes/hermes-agent && python -c "import pm; pm.sync_venv(['voice'], explicit=True)"
```

`voice` extra がローカル STT（faster-whisper）に対応する。

## PM の診断・修復

```bash
hermes pm doctor
hermes pm doctor --repair
hermes pm status
hermes pm repair
```

`doctor` は固定済みツールの状態を lock と照合し（PM の uv キャッシュの破損エントリも検出し、`--repair` で除去して再取得させる）、`status` は直近の sync / update レシートを JSON で表示し、`repair` は記録済みの Python 依存セットを新しい世代として再構築する。アプリ内更新後の初回起動では、有効なプラグインの `python_dependencies` が同梱環境で満たせない場合に自動同期が走る。`security.allow_lazy_installs: false` ではこの自動同期が拒否されるため、`hermes pm repair` で明示的に環境を構築する。

開発用チェックアウトでは `hermes pm install --test-environment[=EXTRAS]` で隔離テスト環境も最新化する（`EXTRAS` はカンマ区切り、省略時は `[all]`。`source ./activate` が自動で実行する）。v1.1.1 では lockfile・`pyproject.toml`・extras・Python が一致する同じデータ領域の checkout 同士がこの環境を共有する（Windows などでは checkout ごと）。

PM は npm 製ツール（pnpm・npm）を設定済みの npm registry から取得し、`http://` の registry も許容する（SHA256 で検証）。これも拒否するには `hermes config set security.require_https_downloads true` を実行し、`registry=` を `https://` のミラーに向ける（平文 URL の取得は `refusing non-https url` で失敗する）。

## Android / Termux

```bash
pkg update
pkg install hermes-agent
```

> **警告**: 公式ドキュメント（v1.1.1）は「Termux パッケージは現在確実には動作しない」と明記している（修正作業中）。安定版（stable）の Termux リリースはまだ公開されておらず、手順は `canary` チャンネルを使う（`stable` の URL は 404）。事前に署名付き APT リポジトリの設定（公開鍵の取得とフィンガープリント検証、`hermes-agent.list` の作成）が必要で、手順は公式の Android / Termux ページを参照する。`install.sh` は Termux では使わない。

## アップデート

```bash
hermes update
hermes update --set-channel main      # main の全コミットを追従
hermes update --set-channel stable    # リリースのみに戻す
hermes update --channel main          # 今回のみ main を対象（設定は保存されない）
```

スクリプトや cron では `hermes update --yes`（`-y`）でプロンプトに止まらず実行する。設定の移行は適用されるが API キーの入力は省かれるため、後で `hermes config migrate` を実行する。ローカルのソース変更の扱い（復元か破棄か）は `updates.non_interactive_local_changes` に従う。

Windows で更新を妨げるプロセスは `hermes update --list-venv-holders` で調べる（読み取り専用。`{pid, exe, argv, kind}` の JSON 一覧を出力し、空きなら終了コード `0`、保持プロセスがあれば `3`。Linux / macOS では常に空）。

> **警告**: `--set-channel stable` はチェックアウトを最新リリースのコミットに pin する。現在のチェックアウトが新しくても古いリリースへ戻る場合がある。

## アンインストール

```bash
hermes uninstall --dry-run
hermes uninstall
```

ソースインストールでは `--dry-run` で事前確認する。MSIX / Store は Windows の設定 → アプリ、macOS はアプリを削除、Docker / Nix / Termux はインストール元のマネージャーで削除する。

> **警告**: `--full` は設定・メモリ・セッションを含むデータも削除する。`--data` はコード本体を残してユーザーデータのみ削除する。いずれも破壊的なため、事前に `hermes backup` を取る。`--yes` は確認プロンプトをスキップする。

## 注記

v1.0.0 の変更: Termux の APT は `canary` チャンネル（`hermes-canary` スイート）のみ公開。`hermes update --force`（Linux / macOS）は進行中の作業の待機を省き、各 gateway を即停止して中断したチャット turn・cron ジョブ・バックグラウンド委譲を 1 行ずつ表示する。デスクトップバンドルの動作要件は macOS 13 以降（Apple Silicon）、Windows 11 22H2 以降、Linux AppImage は Ubuntu 22.04 / Debian 12（glibc 2.35 以降、x86_64）または Ubuntu 24.04 / Debian 13（arm64）で、それ以外は `install.sh` / `install.ps1` を使う。Linux AppImage、macOS Squirrel/Zip、Windows `.appinstaller` MSIX は既定でバックグラウンドの事前取得を行い、準備後に **Restart to update** へ切り替わる（無効化は Settings → About の **Prepare updates in the background**）。PM の launch は lease / lock を各世代の外側 `installs/INSTALL_KEY/leases/` と `installs/INSTALL_KEY/locks/` に書く。更新間で PM が参照する `UV_*` のうち保持されるのは index 設定と転送設定（`UV_NATIVE_TLS`・`UV_INSECURE_HOST`・`UV_HTTP_TIMEOUT`・`UV_HTTP_RETRIES`・`UV_CONCURRENT_DOWNLOADS`）のみで、低速回線で更新がタイムアウトするときは `UV_HTTP_TIMEOUT` を上げる前に `UV_CONCURRENT_DOWNLOADS=1` を設定する。

v0.23 の変更: PM のブラウザ用 optional package は `agent-browser` から `chromium` に改称。JavaScript ツールは npm から pnpm に移行（開発者向けコマンドは `pnpm install --frozen-lockfile` など）。`hermes pm doctor --repair`、`hermes pm install --without <EXTRA>` / `--extra <EXTRA>` が追加。インストーラーは新規インストールを最新 stable リリースに置き、main の先頭には `--channel main`（Windows は `-Channel main`）を渡す。Termux の `chromium` はシステムの `pkg install chromium` があれば使われる（無ければブラウザツールは使えない）。

- Source: https://hermesagent.com/docs/reference/package-management (pinned to v1.0.3, retrieved 2026-12-13; v1.0.3 -> v1.0.8 differences reviewed 2026-12-24; v1.0.8 -> v1.1.1 differences applied 2026-12-26)
- Source: https://hermesagent.com/docs/getting-started/updating (pinned to v1.0.3, retrieved 2026-12-13; v1.0.3 -> v1.0.8 differences reviewed 2026-12-24; no upstream difference v1.0.8 -> v1.1.1, checked 2026-12-26)
- Source: https://hermesagent.com/docs/getting-started/termux (pinned to v1.0.3, retrieved 2026-12-13; v1.0.3 -> v1.0.8 differences reviewed 2026-12-24; no upstream difference v1.0.8 -> v1.1.1, checked 2026-12-26)
