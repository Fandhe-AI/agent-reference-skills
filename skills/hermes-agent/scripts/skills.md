# Skills

スキルのブラウズ・インストール・管理。

## スキルレジストリのブラウズ

```bash
hermes skills browse
hermes skills browse --source official
```

## スキルの検索

```bash
hermes skills search <query>
hermes skills search react
hermes skills search https://mintlify.com/docs --source well-known
```

`--source` は `well-known` / `browse-sh` などを指定する。v1.1.1 から `skills-sh` と `clawhub` は拒否される（GitHub の `owner/repo/skill` を使う）。

## スキルのインストール

```bash
hermes skills install <identifier>
hermes skills install official/mcp/fastmcp
hermes skills install anthropics/skills/pdf --force
hermes skills install https://example.com/SKILL.md --name my-skill
```

`--force` は非 dangerous なポリシーブロックを上書きでき、`dangerous` 判定は上書きできない。インストール先に Hub 管理外のスキルがある場合は `--yes` を付けても失敗する。先にそのディレクトリを移動するか、`--force` で全ファイルごと置き換える。

> **警告**: サードパーティ・コミュニティのスキルは `--force` 指定前に内容を確認する。`--force` はインストール先にある Hub 管理外のスキルも全ファイルごと置き換える。

## インストール前にスキル内容を確認（インストールしない）

```bash
hermes skills inspect <name>
```

## インストール済みスキルの一覧

```bash
hermes skills list
```

## ハブスキルの更新確認

```bash
hermes skills check
```

## 変更されたスキルの再インストール

```bash
hermes skills update
```

## ハブスキルの再スキャン

```bash
hermes skills audit
```

## スキルのアンインストール

```bash
hermes skills uninstall <name>
```

## 同梱スキルの user_modified 解除

```bash
hermes skills diff himalaya               # Show how your copy of a bundled skill differs from stock
hermes skills reset <name>
hermes skills reset <name> --restore
hermes skills reset <name> --restore --yes
```

`reset` は同梱スキルの manifest エントリを消去する。`--restore` は加えてユーザー側のコピーを同梱版に置き換える。編集済みの同梱スキル（`hermes update` が保持するもの）は `hermes skills list-modified` で一覧し、リセットで失われる差分は `hermes skills diff <name>` で事前に確認する。

> **警告**: `--restore` はユーザーによる編集を同梱版で上書きする。

### 公式 optional スキルの修復

```bash
hermes skills repair-official 1password
hermes skills repair-official all
hermes skills repair-official 1password --restore
```

`--restore` なしは、公式ソースと完全に一致するコピーに Hub の由来情報を記録するだけで、スキルのファイルは変更しない。`--restore` は欠落・変更されたコピーを公式ソースで置き換える（既存のコピーは先に `~/.hermes/skills/.restore-backups/` へ移動。`--yes` が無ければ確認する）。

## 同梱スキルの配布を止める（opt-out）

```bash
hermes skills opt-out
hermes skills opt-out --remove
hermes skills opt-out --remove --yes
```

`opt-out` は `.no-bundled-skills` マーカーを書き、インストーラー・`hermes update` による同梱スキルの seed を止める（既存ファイルは触らない）。

> **警告**: `--remove` は未変更の同梱スキルを削除する（編集済み・hub 由来・手書きのスキルは削除されない）。実行前にプレビューと確認が出る。`--yes` で確認を省略する。

## 同梱スキルの配布を再開する（opt-in）

```bash
hermes skills opt-in
hermes skills opt-in --sync
```

マーカーを削除し、次回の `hermes update` で seed を再開する。`--sync` は即時に再 seed する。

## スキルの公開

```bash
hermes skills publish skills/my-skill --to github --repo owner/repo
```

## 設定のエクスポート・インポート

```bash
hermes skills snapshot export setup.json          # Export skill config
```

取り込みは `hermes skills snapshot import <file>`（`--force` 可）。

## スキルのプラットフォーム別有効化設定

```bash
hermes skills config
```

プロジェクト内のスキル（`./.hermes/skills`・`./.agents/skills`）は、`hermes skills trust`（現在のリポジトリ。`hermes skills trust ~/myproject` のようにパス指定も可）でプロジェクトを信頼すると読み込まれ、`hermes skills untrust` で取り消す。

## カスタムソース（tap）の管理

```bash
hermes skills tap list                                # show all configured taps
hermes skills tap add myorg/skills-repo               # add (default path: skills/)
hermes skills tap remove myorg/skills-repo            # remove
```

## 注記

v1.0.0 の変更: スキルカードの Install in Hermes ボタンは Hermes Marketplace に移り、Desktop は `official/...` などソース修飾付きのターゲットを受け付ける（`clawhub/...` は v1.1.1 で廃止）（同じ識別子を `hermes skills install <identifier>` に渡せる）。セッション中のスキル再読み込みは `/reload skills`（v0.23 は `/reload-skills`）。`skill_manage` の write_approval ゲートは、汎用ファイルツールやターミナルによるスキルファイルの直接編集には効かない。

`hermes sync` コマンドの削除は、v0.22.2 の公式ドキュメント内で確認できなかったため記載しない。

v0.23 の変更: インストール例を `official/migration/openclaw-migration`（optional skills カタログから削除済み。OpenClaw 移行は `hermes import-agent openclaw`）から `official/mcp/fastmcp` に変更した。信頼できる（`trusted`）レジストリに `wandb/skills`・`qdrant/skills`・`pinecone-io/skills`・`makenotion/skills`・`Airtable/skills`・`Shopify/Shopify-AI-Toolkit` が追加された。`hermes skills` のサブコマンド自体は変更なし。

- Source: https://hermesagent.com/docs/reference/cli-commands (pinned to v1.0.3, retrieved 2026-12-13; v1.0.3 -> v1.0.8 differences reviewed 2026-12-24; v1.0.8 -> v1.1.1 differences applied 2026-12-26)
- Source: https://hermesagent.com/docs/user-guide/features/skills (pinned to v1.0.3, retrieved 2026-12-13; v1.0.3 -> v1.0.8 differences reviewed 2026-12-24)
