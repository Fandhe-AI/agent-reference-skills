---
name: google-gemini-cli
description: >
  Google Gemini CLI (gemini コマンド、@google/gemini-cli のターミナル AI エージェント) の
  利用・拡張リファレンス v0.74 (企業向け保守モード)。GEMINI.md, settings.json, headless mode (-p),
  Plan Mode, policy engine, sandbox, Agent Skills (Gemini CLI), hooks, extensions (gemini-extension.json),
  MCP サーバー連携, subagents, カスタムコマンド (TOML), checkpointing / rewind, ACP, telemetry。
  後継 Antigravity CLI (agy)・Gemini API CLI とは別。
user-invocable: false
---

# google-gemini-cli

Google Gemini CLI（コマンド `gemini`、npm パッケージ `@google/gemini-cli`）の利用・設定・拡張リファレンス。
インストール・認証、スラッシュコマンド・`@` / `!` コマンド、settings.json・GEMINI.md・カスタムコマンド、headless mode・ACP・sandbox・telemetry、Agent Skills (Gemini CLI)・hooks・extensions、MCP サーバー連携・モデル選択・Plan Mode・subagents、policy engine・エンタープライズ設定、リリース情報、開発者向けガイドを収録する。

## 対象バージョン

- 対象: `@google/gemini-cli` v0.74.1（タグ `v0.74.1`、commit `b562fd5bb55fe49ecd85f68a8d96c9e14d81f2a0`、取得 2026-12-23。npm `latest` と GitHub Latest release が一致。preview 0.75.0 は対象外）。出典は `google-gemini/gemini-cli` リポジトリの `docs/`（`main` は参照しない）。web search の時間制限のみタグの実装ソースとリリースノートが出典。`source:` は `https://geminicli.com/` 配下の URL
- v0.73.0 → v0.74.1 の `docs/` 差分は 3 ファイル: `cli/sandbox.md`（コンテナサンドボックスで `npm` / `npx` を使う節とトラブルシューティング）、`reference/configuration.md`（同じ注記）、`tools/mcp-server.md`（サンドボックス内の `npx` の注意）。差分の無いページの `Source:` 行は従来の版表記のまま据え置く
- docs の changelog（`references/releases/`）の最新エントリは v0.71.0（stable）。v0.74.0 / v0.74.1 は GitHub のリリースノートから `stable-latest.md` に要約。v0.72 / v0.73 の変更は changelog 側に記録が無い
- 状況の告知: `references/get-started/overview.md` が引用するリポジトリ README の告知によると、Gemini CLI は Gemini Code Assist Standard / Enterprise と Code Assist for GitHub（Google Cloud）向けの位置づけ。無料の個人利用と Google AI Pro / Ultra は 2026-06-18 に Antigravity CLI（`agy`）へ移行済みで、Gemini 4 以降のシリーズ向けには最適化されていない。Antigravity 側は `google-antigravity` スキルが担当する。詳細は overview.md の原文を参照

## 他スキルとの使い分け

- `google-antigravity` — 後継の Antigravity CLI（`agy`）と Antigravity App。無料枠・Google AI Pro / Ultra 利用者の移行先はこちら
- `google-gemini-api` — Gemini Developer API・`gemini-api` CLI（ステートレスな API CLI でコーディングエージェントではない）・Google GenAI SDK。`gemini` コマンドとは別製品
- `anthropic-claude-code` / `anthropic-claude-code-extend` / `anthropic-claude-code-admin` — Claude Code は別製品。Gemini CLI の Agent Skills・hooks・extensions・subagents・MCP 設定は独自仕様で、名前が同じでも形式・置き場所・意味に互換性はない
- `openai-codex` — OpenAI Codex は別製品。承認・サンドボックス・設定は各製品に従う
- `opencode-usage` — OpenCode は別製品。OpenCode の skills / plugins / permissions は Gemini CLI の設定と別物
- `hermes-agent` — Hermes Agent は別製品。設定・ツール連携は互換しない
- `mcp-spec` — MCP プロトコル仕様そのものを担当。本スキルは Gemini CLI から MCP サーバーへ接続する設定・運用のみを扱う

## ディレクトリ構成

```text
skills/google-gemini-cli/
  SKILL.md
  references/
    get-started/                  # 6 ページ: overview, quickstart, installation, authentication, gemini-3, cli-cheatsheet
      README.md
    tutorials/                    # 11 ページ: file-management, memory-management, shell-commands, automation, mcp-setup ほか
      README.md
    features/                     # 16 ページ: headless-mode, sandbox, checkpointing, rewind, ACP, IDE 連携, telemetry ほか
      README.md
    extensions-skills-hooks/      # 34 ページ: extensions-*, agent-skills-*, hooks-*
      README.md
    mcp-models-agents/            # 21 ページ: mcp-*, model-*, plan-mode*, subagents, remote-agents*, gemma-setup
      README.md
    configuration/                # 16 ページ: settings-command, custom-commands*, gemini-md, themes, enterprise-*
      README.md
    configuration-reference/      # 33 ページ: settings-*, environment-variables, command-line-arguments ほか
      README.md
    reference/                    # 24 ページ: slash-commands-*, at-commands, keyboard-*, policy-*, ツール別リファレンス
      README.md
    resources/                    # 6 ページ: faq, quota-and-pricing, tos-privacy, troubleshooting, exit-codes, uninstall
      README.md
    development/                  # 15 ページ: contributing-*, テスト, release-*, npm-packages
      README.md
    releases/                     # 12 ページ: overview, stable-latest, preview-release, announcements-*
      README.md
  samples/                        # 14 ファイル
    README.md
    headless-piping-and-scripts.md
    headless-json-output.md
    smart-commit-shell-function.md
    github-actions-extension-release.md
    mcp-github-server-docker.md
    mcp-transports-and-cli.md
    custom-command-toml.md
    agent-skill-creation.md
    policy-engine-rules.md
    gemini-md-context.md
    sandbox-docker.md
    enterprise-system-settings.md
    hooks-block-secrets.md
    extension-creation.md
  scripts/                        # 13 ファイル
    README.md
    install.md
    authentication.md
    cli-flags.md
    headless.md
    mcp.md
    extensions.md
    skills.md
    hooks.md
    sandbox.md
    telemetry-enterprise.md
    development.md
    uninstall.md
    local-model-routing.md
```

各カテゴリの個別ページ一覧は各 `README.md` の索引表を参照する。

## 探索手順

タスクからカテゴリを引き、カテゴリの README.md で目的のページを特定する:

1. 下記マッピング表でタスクに対応するカテゴリを探す
2. そのカテゴリの `references/{category}/README.md` を参照して目的のページを特定する
3. 該当ページの `.md` を Read して詳細を確認する
4. 動く例は `samples/README.md`、実行コマンドは `scripts/README.md` から引く

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
|--------|---------|------------|
| 保守モードの告知・ドキュメント全体の構成・Gemini 3 の利用を知りたい | get-started | [references/get-started/README.md](references/get-started/README.md) |
| インストール・認証（Google ログイン / API キー / Vertex AI）・CLI チートシートを確認したい | get-started | [references/get-started/README.md](references/get-started/README.md) |
| ファイル操作・メモリ・シェル実行・セッション再開・Web ツール・MCP 設定を手順で学びたい | tutorials | [references/tutorials/README.md](references/tutorials/README.md) |
| タスク計画 (write_todos)・Plan Mode とステアリング・headless 自動化を手順で学びたい | tutorials | [references/tutorials/README.md](references/tutorials/README.md) |
| headless mode・ACP mode・sandbox・checkpointing・`/rewind` を使いたい | features | [references/features/README.md](references/features/README.md) |
| IDE 連携・Git worktrees・通知・トークンキャッシュ・telemetry を設定したい | features | [references/features/README.md](references/features/README.md) |
| extensions（gemini-extension.json・公開・設定）を作る・管理したい | extensions-skills-hooks | [references/extensions-skills-hooks/README.md](references/extensions-skills-hooks/README.md) |
| Agent Skills (Gemini CLI) の作成・管理・`activate_skill` を知りたい | extensions-skills-hooks | [references/extensions-skills-hooks/README.md](references/extensions-skills-hooks/README.md) |
| hooks（イベント・設定・exit code・セキュリティ・デバッグ）を書きたい | extensions-skills-hooks | [references/extensions-skills-hooks/README.md](references/extensions-skills-hooks/README.md) |
| MCP サーバー連携（設定・OAuth・`gemini mcp`・プロンプト・リソース）を設定したい | mcp-models-agents | [references/mcp-models-agents/README.md](references/mcp-models-agents/README.md) |
| モデル選択・ルーティング・Plan Mode・subagents・Remote subagents・ローカル Gemma を使いたい | mcp-models-agents | [references/mcp-models-agents/README.md](references/mcp-models-agents/README.md) |
| `/settings`・カスタムコマンド (TOML)・GEMINI.md・`.geminiignore`・テーマ・trusted folders を設定したい | configuration | [references/configuration/README.md](references/configuration/README.md) |
| エンタープライズ設定（セキュリティ制御・ネットワーク / 認証・管理コンソール）を知りたい | configuration | [references/configuration/README.md](references/configuration/README.md) |
| settings.json のキー・優先順位・環境変数・CLI 引数・設定カテゴリ別の既定値を引きたい | configuration-reference | [references/configuration-reference/README.md](references/configuration-reference/README.md) |
| スラッシュコマンド・`@` / `!` コマンド・キーボードショートカット・keybindings を引きたい | reference | [references/reference/README.md](references/reference/README.md) |
| policy engine（TOML ルール・優先度・approval modes）・組み込みツールの仕様を引きたい | reference | [references/reference/README.md](references/reference/README.md) |
| FAQ・クォータと料金・利用規約とプライバシー・トラブルシュート・終了コード・アンインストールを確認したい | resources | [references/resources/README.md](references/resources/README.md) |
| ソースからのビルド・テスト・リリースプロセス・コントリビュート手順を知りたい | development | [references/development/README.md](references/development/README.md) |
| 版ごとの変更・破壊的変更・非推奨・stable / preview の状況を確認したい | releases | [references/releases/README.md](references/releases/README.md) |
| 典型的な使い方・設定例（headless・MCP・hooks・policy・extension・sandbox）を知りたい | samples | [samples/README.md](samples/README.md) |
| インストール・認証・CLI フラグ・各種管理コマンドを知りたい | scripts | [scripts/README.md](scripts/README.md) |
