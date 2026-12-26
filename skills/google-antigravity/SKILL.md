---
name: google-antigravity
description: >
  Google Antigravity (agy CLI/Antigravity App/SDK/IDE 拡張、Gemini CLI の後継) の
  利用・拡張リファレンス。Agent Skills (Antigravity), MCP サーバー連携,
  Python SDK (google-antigravity), rules (AGENTS.md), Antigravity hook 設定,
  Antigravity Apps, plugin/marketplace, subagent, headless mode, ACP, sandbox/permissions,
  企業 SSO・VPC-SC, themes, Knowledge Work, Gemini CLI/Claude Code/Codex からの移行。
  Gemini CLI (gemini) 自体・Gemini API とは別。
user-invocable: false
---

# google-antigravity

Google Antigravity の利用・設定・拡張・SDK リファレンス。4 つのサーフェス（Antigravity App、CLI `agy`、IDE 拡張、Python SDK）が共通のエージェントハーネスで動く。
インストール・認証・モデル・料金・企業向け設定、App のエージェント機能（artifacts・browser・plan・swarm・remote agents・voice mode 等）、rules / Agent Skills (Antigravity) / subagent / hook / MCP サーバー連携 / plugin / marketplace / permissions / sandbox、CLI のコマンド・headless・ACP、Python SDK（`google-antigravity`）、IDE 拡張（VS Code / JetBrains / Visual Studio / Zed / Xcode / Eclipse ほか）、Antigravity Apps（Remote Agents からの Web アプリ公開）、学習ガイド、Gemini CLI・Claude Code・Codex・Cursor からの移行を収録する。

## 対象バージョン

- 出典: `antigravity.google/docs` の `.md` twin。URL に版が無いため、スキル全体の基準日は 2026-12-23。ページごとの取得日は各ページの `## Notes` が正（2026-12-23 に全ページを公式と照合し、食い違いのあったページだけ取得日を更新した。無かったページは 2026-12-07 のまま。2026-12-26 は公式で表に行の追加・変更が見つかったページと版表記を更新し、未収録だった 10 ページを追加し、続けて公式の現行の英語原文との本文の差を機械で抽出し、候補を読んで事実・条件・手順・対応範囲の差を反映。全ページの通読ではなく、言い回しの差は残る）
- Antigravity Apps（`references/apps/`）は `antigravity.google/docs/apps` の 1 ページを 6 ページに分けて収録（2026-12-26 取得。スクリーンショットは収録外）
- SDK: `google-antigravity`（PyPI）v0.1.24、Python 3.10+、Apache-2.0、Alpha（`0.1.x`）。出典は `references/sdk/overview.md` と `references/sdk/reference-modules.md`
- 最新版は次のとおり（changelog ページと GitHub Releases の記載）
  - Antigravity App: v2.43.1（2026-12-24）
  - Antigravity CLI (`agy`): 配布版 v1.6.4（2026-12-24、GitHub Releases）。changelog ページの最新は v1.5.30（2026-12-12）
  - Antigravity SDK: v0.1.24（2026-11-16）
  - Antigravity IDE: v2.10.0（2026-12-04）
  - IDE 拡張: VS Code v1.14.0（2026-11-30）、Visual Studio v1.0.261130.0（2026-12-01）、JetBrains v1.5.0（2026-11-10）、Eclipse v1.2.1（2026-12-10）。Zed・Xcode は `changelog-ide-extensions.md` を参照
- 後継関係: Gemini CLI からの移行は `references/migration/gemini-cli-migration.md`（`agy plugin import gemini`、skills パスは `.gemini/skills/` → `.agents/skills/`、MCP は `mcp_config.json` に分離）

## 他スキルとの使い分け

- `google-gemini-cli` — 前身の Gemini CLI（`gemini` コマンド、企業向け保守モード）。Antigravity CLI（`agy`）側は本スキルが担当。移行ページの記載: `GEMINI.md` / `AGENTS.md` のルールは両 CLI で共通、Gemini CLI の extensions は Antigravity の plugins に対応、MCP 設定は `settings.json` から `mcp_config.json` へ分離、ワークスペースの skills は `.gemini/skills/` から `.agents/skills/` へ移す
- `google-gemini-api` — Gemini Developer API・`GEMINI_API_KEY`・Google GenAI SDK の API 本体。Antigravity から Gemini API キーを使う設定（`references/get-started/authenticate-cli-gemini-api-key.md` 等）のみ本スキル
- `anthropic-claude-code` / `anthropic-claude-code-extend` / `anthropic-claude-code-admin` / `anthropic-agent-sdk` — Claude Code と Claude Agent SDK は別製品。Antigravity の skills・MCP・hooks・subagents は Antigravity 独自の仕組みで、`SKILL.md` の形式と `.agents/skills/` のパスは重なるが別物として扱われる（`references/get-started/overview.md`、`references/customize/skill-locations.md` の記載）。Claude Code からの取り込みは `references/migration/` を参照
- `openai-codex` / `openai-agents` — OpenAI Codex CLI と OpenAI Agents SDK は別製品。Codex 設定の取り込みは `references/migration/import-from-codex.md`
- `opencode-usage` — OpenCode は別製品
- `hermes-agent` — Hermes Agent は別製品
- `mcp-spec` — MCP プロトコル仕様そのものを担当。本スキルは Antigravity から MCP サーバーへ接続する設定・運用と SDK 側の MCP 設定のみ
- 配布先パスの重なり: Antigravity のワークスペーススキルの置き場所 `<workspace-root>/.agents/skills/` は、`npx skills add -a codex` / `-a opencode` がスキルを導入するパスと同じ（出典 `references/customize/skill-locations.md`）。そこに導入されたスキルは Antigravity からも見える、と同ページに記載がある

## app-agent と apps の読み分け

- `references/app-agent/` — App / Mobile のエージェント機能と実行環境。Remote Agents そのもの（起動、リソース、環境変数、権限、制限）はこちら
- `references/apps/` — Antigravity Apps。Remote Agents で作った Web アプリ・サイト・API の公開と運用（Google Cloud 接続、Starter Tier の上限、`.cloud.run` ドメイン、Firebase / Firestore バックエンド、公開の不具合）
- MCP Apps（`ui://` の対話 UI）は名前が似た別機能で、`references/customize/` の担当

## ディレクトリ構成

```text
skills/google-antigravity/
  SKILL.md
  references/
    get-started/            # 38 ページ: overview, install-*, authenticate-*, models, plans, enterprise-*, cheatsheet-*, changelog-*, troubleshooting, gemini-team-plans, business-options, gemini-admin-console
      README.md
    app-agent/              # 36 ページ: artifacts, browser-*, plan, swarm, remote-agents*, remote-control*, voice-mode*, dynamic-workflows, mobile-* ほか
      README.md
    apps/                   # 6 ページ: overview, getting-started, example-prompts, limits-and-backends, manage-and-domains, troubleshooting
      README.md
    customize/              # 45 ページ: rules*, agent-skills, skill-locations, *subagent*, hook*, mcp*, plugin*, marketplace*, permissions*, workspace-trust, sandbox*, settings-*, themes-*
      README.md
    cli/                    # 48 ページ: hub, headless*, acp, agent-view, shared-local-server, reference-*, command-*, conversations, modes, statusline
      README.md
    sdk/                    # 65 ページ: quickstart, builtin-tools, custom-tools, hook*, policy-*, workflow*, *subagent*, local-models-*, reference-*
      README.md
    ide/                    # 20 ページ: vscode, jetbrains, visual-studio, zed, xcode, eclipse, android-studio, acp*, browser
      README.md
    learn/                  # 17 ページ: overview, prompting, context-and-tokens, how-agents-work, verification-and-guardrails, choosing-*, extending-antigravity, working-remotely, permissions-and-unattended-runs, knowledge-work, draft-a-launch-brief, build-*
      README.md
    migration/              # 10 ページ: jules, import-from-claude-code / codex / cursor, gemini-cli-migration, workflows-to-skills
      README.md
  samples/                  # 16 ファイル
    README.md
    sdk-quickstart-agent.md
    sdk-custom-tools.md
    sdk-structured-output.md
    sdk-policies-human-in-the-loop.md
    sdk-lifecycle-hooks.md
    sdk-static-subagents.md
    sdk-workflows.md
    sdk-mcp-servers.md
    sdk-session-persistence-budgets.md
    rules-file-with-includes.md
    agent-skill-creation.md
    hooks-json-config.md
    mcp-config-json.md
    plugin-manifest-and-validate.md
    cli-headless-agy.md
    gemini-cli-migration.md
  scripts/                  # 13 ファイル
    README.md
    install-update.md
    authentication.md
    cli-launch-and-flags.md
    cli-headless.md
    cli-conversations.md
    cli-remote-and-voice.md
    cli-mcp.md
    cli-plugins.md
    ide-acp.md
    enterprise-network.md
    migration.md
    troubleshooting.md
    sdk-setup-and-run.md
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
| 4 サーフェス（App / CLI / IDE 拡張 / SDK）の全体像・Gemini 4 系モデル・料金プラン・FAQ を知りたい | get-started | [references/get-started/README.md](references/get-started/README.md) |
| インストール・認証（Google ログイン / Gemini API キー / 企業 SSO）・チートシート・changelog を確認したい | get-started | [references/get-started/README.md](references/get-started/README.md) |
| Gemini Team プラン・業務向けの契約形態・Gemini admin console・App の起動 / サインイン不具合を確認したい | get-started | [references/get-started/README.md](references/get-started/README.md) |
| Antigravity Mobile（Android / iOS）の導入・操作を知りたい | app-agent | [references/app-agent/README.md](references/app-agent/README.md) |
| `agy --hub` のブラウザー UI を使いたい | cli | [references/cli/README.md](references/cli/README.md) |
| 企業向けのサインイン・モデル・ネットワーク・管理設定を確認したい | get-started | [references/get-started/README.md](references/get-started/README.md) |
| App の artifacts・implementation plan・walkthrough・review changes・browser 操作を使いたい | app-agent | [references/app-agent/README.md](references/app-agent/README.md) |
| swarm / teamwork・fork・boost・sidecars・projects・dynamic workflows を使いたい | app-agent | [references/app-agent/README.md](references/app-agent/README.md) |
| remote agents・remote control・SSH・voice mode・Jupyter notebooks を設定したい | app-agent | [references/app-agent/README.md](references/app-agent/README.md) |
| Antigravity Apps で Web アプリを公開・運用したい（Cloud Run、`.cloud.run` ドメイン、Starter Tier の上限、Google Sign-In / Firestore、公開の不具合） | apps | [references/apps/README.md](references/apps/README.md) |
| rules・Agent Skills (Antigravity)・Agent Skills (Antigravity) の置き場所 (`.agents/skills/`) を設定したい | customize | [references/customize/README.md](references/customize/README.md) |
| subagent・hook・MCP サーバー連携（設定・認証・OAuth・MCP Apps）を設定したい | customize | [references/customize/README.md](references/customize/README.md) |
| plugin の作成・検証・公開・marketplace を扱いたい | customize | [references/customize/README.md](references/customize/README.md) |
| permissions・workspace trust・sandbox・settings・keybindings・slash commands・customization discovery を調べたい | customize | [references/customize/README.md](references/customize/README.md) |
| App の theme plugin・CLI の color scheme（`/theme`、テーマの取り込み・JSON キー）を設定したい | customize | [references/customize/README.md](references/customize/README.md) |
| `agy` のフラグ・サブコマンド・スラッシュコマンド・keybindings・settings を引きたい | cli | [references/cli/README.md](references/cli/README.md) |
| headless mode・ACP・Agent View・conversations・modes・statusline・vim mode・トラブルシュートを使いたい | cli | [references/cli/README.md](references/cli/README.md) |
| `/goal` `/schedule` `/compact` `/btw` 等の CLI コマンドを知りたい | cli | [references/cli/README.md](references/cli/README.md) |
| Python SDK のクイックスタート・Agent / Conversation・組み込みツール・custom tools を使いたい | sdk | [references/sdk/README.md](references/sdk/README.md) |
| SDK の policy・hook・trigger・workflow・subagent・MCP・skills を設定したい | sdk | [references/sdk/README.md](references/sdk/README.md) |
| SDK のモデル設定・ローカルモデル (LiteRT / NVIDIA TensorRT-RTX / OpenAI 互換)・セッション永続化・観測 (OpenTelemetry)・評価を調べたい | sdk | [references/sdk/README.md](references/sdk/README.md) |
| SDK のモジュール・型・設定クラスの API を引きたい | sdk | [references/sdk/README.md](references/sdk/README.md) |
| VS Code / JetBrains / Visual Studio / Zed / Xcode / Eclipse / Android Studio の拡張を使いたい | ide | [references/ide/README.md](references/ide/README.md) |
| IDE 側の agent side panel・Tab (Supercomplete / Tab-to-Jump)・browser・ACP・allowlist / denylist を設定したい | ide | [references/ide/README.md](references/ide/README.md) |
| プロンプティング・コンテキスト / トークン・エージェントの仕組み・検証とガードレールを学びたい | learn | [references/learn/README.md](references/learn/README.md) |
| サーフェス・拡張方法・エージェントパターン・リモート手段・権限と無人実行の選び方を知りたい | learn | [references/learn/README.md](references/learn/README.md) |
| Knowledge Work レイアウトの使い方（ブリーフ作成・四半期レビュー・Google Workspace 連携）や Build guide（3D ワールド・オッズゲーム・ポスタースタジオ）を試したい | learn | [references/learn/README.md](references/learn/README.md) |
| Gemini CLI・Claude Code・Codex・Cursor・Jules の設定を Antigravity へ移行したい | migration | [references/migration/README.md](references/migration/README.md) |
| 典型的な使い方（SDK エージェント・rules・Agent Skill・hook・MCP・plugin・headless）を知りたい | samples | [samples/README.md](samples/README.md) |
| インストール・認証・CLI 起動・headless・plugin・ACP・企業ネットワークのコマンドを知りたい | scripts | [scripts/README.md](scripts/README.md) |
