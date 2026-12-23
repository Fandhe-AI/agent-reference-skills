---
name: xai-grok-build
description: >
  xAI Grok Build (grok コマンドのターミナル TUI / Agents Window / Cloud Agents の AI コーディングエージェント) の利用・拡張リファレンス。
  grok CLI, headless (grok -p), ACP, config.toml, sandbox, self-hosted worker, Cloud Agents API,
  Bugbot (code review), Origin (Git ホスティング / origin CLI), Agent SDK (@grok/agent-sdk),
  Grok Build SDK (@cursor/sdk), Admin API, MDM。
  Grok API (モデル推論) は xai-grok-api、Claude Code・Codex・OpenCode とは別。
user-invocable: false
---

# xai-grok-build

xAI の AI コーディングエージェント Grok Build のリファレンス（ドキュメント `docs.grok.com/build`）。
ターミナル TUI（`grok` コマンド・slash commands・modes・`config.toml`・headless・ACP）、ターミナル機能（hooks・MCP・skills・subagents・sandbox・worktrees・sessions・Remote Control）、Agents Window（デスクトップアプリ）、Cloud Agents（API・self-hosted worker・automations）、Bugbot（コードレビュー）、Origin（Git ホスティングと `origin` CLI）、Agent SDK（`@grok/agent-sdk`）、Grok Build SDK（`@cursor/sdk` / `cursor-sdk`）、アカウント管理（Admin API・SCIM・SSO）、エンタープライズ・セキュリティ、ユースケース別ガイドを収録する。

## 対象バージョン

- 出典: `docs.grok.com/build` の `.md` twin。URL に版が無いため取得日 2026-12-07 で pin（2026-12-10 に changelog 2 件と Cloud Agents・Enterprise の 6 ページを追補）。`source:` は `https://docs.grok.com/build/<path>` 形式
- `grok` CLI の版数は `references/terminal-ui/whats-new.md` に記載が無い。版数は推測せず、各ページの原文に従う
- Grok Build SDK（`@cursor/sdk` / `cursor-sdk`）は `references/sdk-api/sdk-changelog.md` に 1.0.20 から 1.5.4（Dec 3, 2026）の記載がある
- Agent SDK（`@grok/agent-sdk`）の変更履歴は `references/agent-sdk/changelog.md`（0.8.7 まで。2026-12-23 追補）
- **未追従**: 2026-12-23 に本文を追補したのは Agent SDK と Origin API の changelog 2 ページのみで、`guide-opentelemetry.md`・`api-endpoints.md`・`api-scopes.md` には未追従・廃止の注記だけを足した。changelog 以外のページの本文は 0.7.7 / 2026-12-07 時点のままで、0.8.0 の破壊的変更（トレース形式の既定が OpenTelemetry GenAI semantic conventions に変更）などは反映していない。Origin API の 2026-12-03〜17 の破壊的変更（inbound IP allowlist の 7 エンドポイント廃止など）も changelog と `api-endpoints.md`・`api-scopes.md` の注記以外には反映していないため、`references/origin/api-changelog.md` を確認する。0.7.8 以降に触れる場合は changelog と公式ページを確認する

## 収録範囲と対象外

- Grok Build Help（`/build/agents-window/help/**`、75 ページのサポート FAQ）は対象外
- Origin API はエンドポイント別の本文と webhook ペイロードを収録しない。`references/origin/api-endpoints.md` に一覧のみを置く
- `references/sdk-api/` は Grok Build SDK（`@cursor/sdk` / `cursor-sdk`、`Agent.create` で動かすコーディングエージェントの SDK）、`references/agent-sdk/` は Agent SDK（`@grok/agent-sdk`、`defineAgent`・channels・deploy・evals）で、別物
- パッケージ名・環境変数・設定パス（`@cursor/sdk`、`CURSOR_API_KEY`、`cursor-agent`、`.cursor/` 等）は公式どおり Cursor の名前のまま収録している。Grok Build と Cursor の関係は本スキルでは扱わない

## 他スキルとの使い分け

- `xai-grok-api` — Grok API（`api.x.ai`）・xAI SDK・REST。モデル推論はこちら。本スキルはコーディングエージェント製品のみ
- `anthropic-claude-code` / `anthropic-claude-code-extend` — Claude Code 本体と拡張（Agent Skills・hooks・subagents・MCP）。Grok Build の同名機能は別製品の別仕様
- `openai-codex` — OpenAI Codex（CLI / IDE / cloud）
- `opencode-usage` — OpenCode v2 の利用
- `anthropic-agent-sdk` / `openai-agents` — 別ベンダーの Agent SDK。`@grok/agent-sdk` とは別物
- `mcp-spec` — MCP プロトコル仕様本体。本スキルは Grok Build 側の MCP 設定のみ
- `github-docs` — GitHub 連携一般。Grok Build の GitHub / GitLab 連携は `references/integrations/`
- Grok Build は skills を `~/.agents/skills/` から読む（`references/terminal-features/skills.md`、`references/agents-window/skills.md`）。Claude Code・Codex・OpenCode の skills とは別機能

## ディレクトリ構成

```text
skills/xai-grok-build/
  SKILL.md
  references/
    account/              # 25 ページ: Admin API・Organization API・Analytics API・members・SSO・SCIM・billing groups・pricing
      README.md
    agent-sdk/            # 49 ページ: Agent SDK (@grok/agent-sdk) の quickstart・deployment・evals・channels・各種 reference と連携ガイド
      README.md
    agents-window/        # 37 ページ: Agents Window のモード・projects・worktrees・hooks・MCP・skills・plugins・モデル
      README.md
    cloud-agents/         # 46 ページ: Cloud Agents の setup・API endpoints・webhooks・automations・self-hosted worker・network
      README.md
    code-review/          # 20 ページ: Bugbot・security review・vulnerability remediation・rollouts・evals
      README.md
    enterprise/           # 20 ページ: 管理・IAM・compliance・network・OpenTelemetry・MDM 配布
      README.md
    guides/               # 19 ページ: 言語別・職種別・タスク別のユースケースガイド
      README.md
    integrations/         # 13 ページ: GitHub・GitLab・Bitbucket・Slack・Linear・Jira・JetBrains・Xcode ほか
      README.md
    learn/                # 14 ページ: AI モデルの仕組み・context・tool calling・エージェントとの協働
      README.md
    origin/               # 33 ページ: Origin (Git ホスティング)・origin CLI・Origin API・MCP・apps
      README.md
    sdk-api/              # 32 ページ: Grok Build SDK (@cursor/sdk / cursor-sdk) の TypeScript / Python API、API 概要・レート制限、Extension API (vscode.cursor)、permissions.json / sandbox.json / plugins / third-party hooks / deeplinks / .cursorignore / keyboard shortcuts の reference
      README.md
    security/             # 9 ページ: API keys・OAuth applications・workload identity・trusted issuers・network controls
      README.md
    terminal-features/    # 19 ページ: hooks・MCP・skills・subagents・sandbox・permissions・worktrees・sessions・Remote Control
      README.md
    terminal-ui/          # 24 ページ: grok CLI・modes・slash commands・config.toml・環境変数・headless・ACP・enterprise 設定
      README.md
  samples/                # 20 ファイル
    README.md
    tui-headless-scripting.md
    acp-client.md
    config-toml-mcp-servers.md
    sandbox-permissions-config.md
    tui-hooks-config.md
    tui-project-rules.md
    tui-worktrees-and-plan-mode.md
    agents-window-custom-subagent.md
    agents-window-skill-folder.md
    agents-window-worktree-setup.md
    cloud-agents-api-create-run.md
    cloud-agents-webhooks.md
    self-hosted-worker-pool.md
    bugbot-repo-config.md
    bugbot-rules-files.md
    agent-sdk-github-channel.md
    agent-sdk-evals.md
    grok-build-sdk-create-agent-stream.md
    origin-cli-pull-requests.md
    admin-api-usage-events.md
  scripts/                # 11 ファイル
    README.md
    install-update.md
    auth-login.md
    headless.md
    sessions-worktrees.md
    mcp.md
    cloud-agents-api.md
    self-hosted-workers.md
    origin-cli.md
    agent-sdk-cli.md
    admin-analytics-api.md
    enterprise-network-checks.md
```

各カテゴリの個別ページ一覧は各 `README.md` の索引表を参照する。ページ数は README を除く。

## 探索手順

タスクからカテゴリを引き、カテゴリの README.md で目的のページを特定する:

1. 下記マッピング表でタスクに対応するカテゴリを探す
2. そのカテゴリの `references/{category}/README.md` を参照して目的のページを特定する
3. 該当ページの `.md` を Read して詳細を確認する
4. 動く例は `samples/README.md`、実行コマンドは `scripts/README.md` から引く
5. 同名機能（hooks・skills・subagents・plan mode 等）は terminal-features（TUI）と agents-window（デスクトップ）に別ページがあるため、使う面に合うカテゴリを選ぶ

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
|--------|---------|------------|
| `grok` のインストール・サインイン・modes・slash commands・キーバインドを知りたい | terminal-ui | [references/terminal-ui/README.md](references/terminal-ui/README.md) |
| `config.toml`・環境変数・headless (`grok -p`)・ACP・CLI サブコマンドを引きたい | terminal-ui | [references/terminal-ui/README.md](references/terminal-ui/README.md) |
| TUI の hooks・MCP・skills・subagents・sandbox・permissions・worktrees・sessions・Remote Control を設定したい | terminal-features | [references/terminal-features/README.md](references/terminal-features/README.md) |
| Agents Window の使い方・モード・projects・worktrees・モデル・hooks・plugins を知りたい | agents-window | [references/agents-window/README.md](references/agents-window/README.md) |
| Cloud Agents の setup・API endpoints・webhooks・automations を使いたい | cloud-agents | [references/cloud-agents/README.md](references/cloud-agents/README.md) |
| self-hosted worker / pool の構築・Kubernetes・network recipes・secrets を知りたい | cloud-agents | [references/cloud-agents/README.md](references/cloud-agents/README.md) |
| Bugbot のコードレビュー設定・rules・autofix・API・料金を知りたい | code-review | [references/code-review/README.md](references/code-review/README.md) |
| security review・vulnerability remediation・approval agents・rollouts・evals を使いたい | code-review | [references/code-review/README.md](references/code-review/README.md) |
| Agent SDK (`@grok/agent-sdk`) でエージェントを定義・deploy・evals したい | agent-sdk | [references/agent-sdk/README.md](references/agent-sdk/README.md) |
| Agent SDK の channels・connections・schedules・Slack / GitHub / PagerDuty 連携を使いたい | agent-sdk | [references/agent-sdk/README.md](references/agent-sdk/README.md) |
| Grok Build SDK (`@cursor/sdk` / `cursor-sdk`) の create agent・runs・stream events・tools を使いたい | sdk-api | [references/sdk-api/README.md](references/sdk-api/README.md) |
| API 概要・レート制限、Extension API (`vscode.cursor`)、`permissions.json`・`sandbox.json`・plugins・third-party hooks・deeplinks・`.cursorignore`・keyboard shortcuts の reference を引きたい | sdk-api | [references/sdk-api/README.md](references/sdk-api/README.md) |
| Organization 管理・Admin API・Analytics API・SSO / SCIM・billing groups・pricing を知りたい | account | [references/account/README.md](references/account/README.md) |
| 企業向けの IAM・network 設定・MDM 配布・OpenTelemetry export・audit log・privacy を設定したい | enterprise | [references/enterprise/README.md](references/enterprise/README.md) |
| API keys・OAuth applications・workload identity・trusted issuers・sessions のセキュリティを知りたい | security | [references/security/README.md](references/security/README.md) |
| Origin (Git ホスティング)・`origin` CLI・Origin API・Origin MCP・access policies を使いたい | origin | [references/origin/README.md](references/origin/README.md) |
| GitHub・GitLab・Bitbucket・Slack・Linear・Jira・JetBrains・Xcode との連携を設定したい | integrations | [references/integrations/README.md](references/integrations/README.md) |
| 言語別・職種別・タスク別の使い方 (test generation・debugging・code review 等) を知りたい | guides | [references/guides/README.md](references/guides/README.md) |
| AI モデル・context・tool calling・エージェントとの協働の基礎を学びたい | learn | [references/learn/README.md](references/learn/README.md) |
| 典型的な使い方 (headless・ACP・config.toml・Cloud Agents API・Bugbot・SDK 等) を知りたい | samples | [samples/README.md](samples/README.md) |
| インストール・認証・headless・MCP・Cloud Agents API・Origin CLI のコマンドを知りたい | scripts | [scripts/README.md](scripts/README.md) |
